"""Contract tests: the SAME checks run against whichever provider is selected.

    pytest                          # mock provider + synthetic data
    DATA_PROVIDER=setu pytest       # later: real sandbox (after implementing it)
"""
import os

import pytest

from kit import formats
from kit.providers import ConsentNotActive, MockProvider, NotFound, get_provider
from kit.validate import validate_payload

IS_MOCK = os.environ.get("DATA_PROVIDER", "mock") == "mock"
# Values present in the Sabarmati synthetic case; replace with sandbox test values when swapping.
GSTIN = os.environ.get("TEST_GSTIN", "24AAKCS4821M1Z2")
PAN = os.environ.get("TEST_PAN", "ADZPD7314K")
PAYMENT_ID = os.environ.get("TEST_PAYMENT_ID", "pay_SAT26NovEmi01x")


@pytest.fixture
def provider():
    return get_provider()


def assert_contract(contract, payload):
    problems = validate_payload(contract, payload, require_synthetic_marker=IS_MOCK)
    assert not problems, "\n".join(problems)


# ---- every provider must honour the contracts ----------------------------------
def test_bank_consent_flow_and_data(provider):
    consent = provider.request_bank_consent("sabarmati", "2026-06-01", "2026-11-30")
    assert consent["status"] == "PENDING"
    status = provider.bank_consent_status(consent["id"])
    assert status in {"PENDING", "ACTIVE", "REJECTED", "REVOKED", "PAUSED", "EXPIRED"}
    if status == "ACTIVE":
        accounts = provider.fetch_bank_accounts(consent["id"])
        assert accounts
        for acc in accounts:
            assert_contract("aa_deposit", acc)


def test_gstin_verification(provider):
    assert_contract("gstin_verification", provider.verify_gstin(GSTIN))


def test_gstr3b(provider):
    assert_contract("gst_gstr3b", provider.get_gstr3b(GSTIN, "092026"))


def test_pan_verification(provider):
    result = provider.verify_pan(PAN)
    assert_contract("pan_verification", result)
    assert result["verification"] == "success"


def test_credit_report(provider):
    assert_contract("credit_report", provider.get_credit_report(PAN))


def test_payment(provider):
    assert_contract("payment_razorpay", provider.get_payment(PAYMENT_ID))


# ---- mock-only behaviour (consent states and injected failures) ----------------
mock_only = pytest.mark.skipif(not IS_MOCK, reason="mock behaviour only")


@mock_only
def test_no_data_before_consent_is_active(provider):
    slow = MockProvider(provider.data_dir, approve_after=3)
    consent = slow.request_bank_consent("x", "2026-06-01", "2026-11-30")
    with pytest.raises(ConsentNotActive):
        slow.fetch_bank_accounts(consent["id"])


@mock_only
@pytest.mark.parametrize("outcome", ["REJECTED", "EXPIRED"])
def test_rejected_or_expired_consent_blocks_data(provider, outcome):
    p = MockProvider(provider.data_dir, consent_outcome=outcome)
    consent = p.request_bank_consent("x", "2026-06-01", "2026-11-30")
    assert p.bank_consent_status(consent["id"]) == outcome
    with pytest.raises(ConsentNotActive):
        p.fetch_bank_accounts(consent["id"])


@mock_only
def test_injected_failures(provider):
    p = MockProvider(provider.data_dir, failures={"verify_gstin": "timeout", "get_gstr3b": "missing"})
    with pytest.raises(TimeoutError):
        p.verify_gstin(GSTIN)
    with pytest.raises(NotFound):
        p.get_gstr3b(GSTIN, "092026")


# ---- the validator itself must catch bad synthetic data ------------------------
def test_validator_rejects_bad_gstin_missing_marker_and_bad_enum():
    bad = {"gstin": "24AAKCS4821M1Z9", "ret_period": "092026",
           "sup_details": {"osup_det": {"txval": 1}}, "itc_elg": {"itc_net": {"iamt": 0}, "itc_avl": [{"ty": "XYZ"}]}}
    problems = "\n".join(validate_payload("gst_gstr3b", bad))
    assert "not a valid GSTIN" in problems
    assert "_meta.synthetic" in problems
    assert "'XYZ' is not one of" in problems


def test_identifier_rules():
    assert formats.is_valid_gstin("27AAPFU0939F1ZV")          # real public sample GSTIN
    assert not formats.is_valid_gstin("27AAPFU0939F1ZW")      # wrong check character
    assert formats.is_valid_pan("ADZPD7314K")
    assert not formats.is_valid_pan("ADZXD7314K")             # X is not a holder-type code
    assert formats.is_valid_ifsc("EXMP0004120") and not formats.is_valid_ifsc("EXMP1004120")
