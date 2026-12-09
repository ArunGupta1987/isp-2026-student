"""Swappable data sources: the agent talks to ONE interface; the data can come from
synthetic files today and a real sandbox tomorrow.

    from kit.providers import get_provider
    data = get_provider()                      # reads DATA_PROVIDER / DATA_DIR env vars
    consent = data.request_bank_consent("sabarmati", "2026-06-01", "2026-11-30")
    ...

Every method returns payloads in the shapes defined in contracts/. The contract tests in
tests/ run the same checks against whichever provider is selected, which is how you prove
a swap to a real sandbox didn't break anything.
"""
from __future__ import annotations

import json
import os
import uuid
from abc import ABC, abstractmethod
from pathlib import Path


class ConsentNotActive(Exception):
    """Raised when bank data is requested before the customer approved consent."""


class NotFound(Exception):
    """The requested record does not exist at this source."""


class DataProvider(ABC):
    """The one interface your agent's tools should call."""

    # --- Account Aggregator (bank statements) ---------------------------------
    @abstractmethod
    def request_bank_consent(self, customer_ref: str, date_from: str, date_to: str) -> dict:
        """Start a consent request. Returns {"id", "status", "url"}; status starts as PENDING."""

    @abstractmethod
    def bank_consent_status(self, consent_id: str) -> str:
        """One of PENDING, ACTIVE, REJECTED, REVOKED, PAUSED, EXPIRED."""

    @abstractmethod
    def fetch_bank_accounts(self, consent_id: str) -> list[dict]:
        """Accounts in the aa_deposit contract shape. Raises ConsentNotActive unless ACTIVE."""

    # --- GST -------------------------------------------------------------------
    @abstractmethod
    def verify_gstin(self, gstin: str) -> dict:
        """gstin_verification contract."""

    @abstractmethod
    def get_gstr3b(self, gstin: str, ret_period: str) -> dict:
        """gst_gstr3b contract. ret_period is MMYYYY, e.g. '092026'."""

    # --- Identity, bureau, payments ---------------------------------------------
    @abstractmethod
    def verify_pan(self, pan: str) -> dict:
        """pan_verification contract."""

    @abstractmethod
    def get_credit_report(self, pan: str) -> dict:
        """credit_report contract (approximate format)."""

    @abstractmethod
    def get_payment(self, payment_id: str) -> dict:
        """payment_razorpay contract."""


class MockProvider(DataProvider):
    """Serves synthetic files from a data folder (files named <contract>__<name>.json).

    Simulates the parts of real APIs that matter for agent design:
      * AA consent lifecycle: PENDING -> ACTIVE after `approve_after` status checks,
        or REJECTED / EXPIRED if `consent_outcome` says so.
      * Failures for reliability work (Session 8):
        failures={"verify_gstin": "timeout", "get_gstr3b": "missing"}
    """

    def __init__(self, data_dir: str | Path, approve_after: int = 1,
                 consent_outcome: str = "ACTIVE", failures: dict | None = None):
        self.data_dir = Path(data_dir)
        self.approve_after = approve_after
        self.consent_outcome = consent_outcome
        self.failures = failures or {}
        self._consents: dict[str, dict] = {}
        self._files = {}
        for f in sorted(self.data_dir.glob("*__*.json")):
            contract = f.name.split("__", 1)[0]
            self._files.setdefault(contract, []).append(json.loads(f.read_text(encoding="utf-8")))

    # helpers ----------------------------------------------------------------
    def _maybe_fail(self, method: str):
        mode = self.failures.get(method)
        if mode == "timeout":
            raise TimeoutError(f"{method}: simulated timeout")
        if mode == "missing":
            raise NotFound(f"{method}: simulated missing data")

    def _find(self, contract: str, match) -> dict:
        for rec in self._files.get(contract, []):
            if match(rec):
                return rec
        raise NotFound(f"No {contract} record matched")

    # AA -----------------------------------------------------------------------
    def request_bank_consent(self, customer_ref, date_from, date_to):
        self._maybe_fail("request_bank_consent")
        cid = str(uuid.uuid4())
        self._consents[cid] = {"status": "PENDING", "checks": 0, "range": (date_from, date_to)}
        return {"id": cid, "status": "PENDING", "url": f"https://mock-aa.local/consent/{cid}"}

    def bank_consent_status(self, consent_id):
        c = self._consents[consent_id]
        if c["status"] == "PENDING":
            c["checks"] += 1
            if c["checks"] >= self.approve_after:
                c["status"] = self.consent_outcome
        return c["status"]

    def fetch_bank_accounts(self, consent_id):
        self._maybe_fail("fetch_bank_accounts")
        if self._consents.get(consent_id, {}).get("status") != "ACTIVE":
            raise ConsentNotActive(f"Consent {consent_id} is not ACTIVE")
        return [rec for rec in self._files.get("aa_deposit", [])]

    # GST ----------------------------------------------------------------------
    def verify_gstin(self, gstin):
        self._maybe_fail("verify_gstin")
        try:
            return self._find("gstin_verification", lambda r: r["GSTIN"] == gstin)
        except NotFound:
            return {"reference_id": 0, "GSTIN": gstin, "message": "GSTIN Doesn't Exist", "_meta": {"synthetic": True}}

    def get_gstr3b(self, gstin, ret_period):
        self._maybe_fail("get_gstr3b")
        return self._find("gst_gstr3b", lambda r: r["gstin"] == gstin and r["ret_period"] == ret_period)

    # Identity / bureau / payments -----------------------------------------------
    def verify_pan(self, pan):
        self._maybe_fail("verify_pan")
        # Mock rule: any PAN that appears in our synthetic files verifies; others fail.
        known = json.dumps(self._files)
        rec = self._find("pan_verification", lambda r: True)
        if pan in known:
            return rec
        return {"message": "PAN not found", "verification": "failed", "_meta": {"synthetic": True}}

    def get_credit_report(self, pan):
        self._maybe_fail("get_credit_report")
        return self._find("credit_report", lambda r: any(
            i.get("idNumber") == pan for c in r["consumerCreditData"] for i in c.get("ids", [])))

    def get_payment(self, payment_id):
        self._maybe_fail("get_payment")
        return self._find("payment_razorpay", lambda r: r["id"] == payment_id)


class SetuSandboxProvider(DataProvider):
    """Placeholder for the real Setu sandbox. Implement once you have sandbox keys.

    Ask Claude Code: "Implement SetuSandboxProvider using requests and the Setu docs,
    returning payloads that pass the contract tests." Then run:
        DATA_PROVIDER=setu pytest

    Notes from Setu's docs (checked Nov 2026; verify again):
      * Data APIs base URL: https://dg-sandbox.setu.co
        headers: x-client-id, x-client-secret, x-product-instance-id
      * PAN:   POST /api/verify/pan  {"pan", "consent": "Y", "reason": (>= 20 chars)}
               sandbox test PAN ABCDE1234A -> valid
      * GST:   GSTIN verification (see docs.setu.co/data/gst); sandbox test GSTIN 27AAICB3918J1CT.
               Note: Setu's sandbox test GSTINs do NOT pass the real GSTIN checksum.
      * AA:    consent -> session -> data via Setu Bridge (docs.setu.co/data/account-aggregator).
               Data arrives per account; map it into the aa_deposit contract shape.
      * Bureau and payments are not offered here: keep MockProvider (or a Razorpay
        test-mode provider) for those methods.
    """

    def __init__(self):
        self.client_id = os.environ.get("SETU_CLIENT_ID")
        self.client_secret = os.environ.get("SETU_CLIENT_SECRET")
        self.product_instance_id = os.environ.get("SETU_PRODUCT_INSTANCE_ID")

    def _todo(self, *_, **__):
        raise NotImplementedError("Implement this method against the Setu sandbox (see class docstring).")

    request_bank_consent = bank_consent_status = fetch_bank_accounts = _todo
    verify_gstin = get_gstr3b = verify_pan = get_credit_report = get_payment = _todo


def get_provider() -> DataProvider:
    """Pick the data source from environment variables (no code changes needed).

    DATA_PROVIDER=mock (default) | setu
    DATA_DIR=path to synthetic files (default: data/sabarmati)
    """
    kind = os.environ.get("DATA_PROVIDER", "mock").lower()
    if kind == "mock":
        default = Path(__file__).resolve().parent.parent / "data" / "sabarmati"
        return MockProvider(os.environ.get("DATA_DIR", default))
    if kind == "setu":
        return SetuSandboxProvider()
    raise ValueError(f"Unknown DATA_PROVIDER '{kind}'")
