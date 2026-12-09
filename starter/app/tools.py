"""Tools the agent may call. Each tool does its maths in code and returns a small summary,
so the LLM reasons over facts instead of reading thousands of raw transactions.

Data comes from kit.providers.get_provider(): synthetic files today, a real sandbox later.
Add your own tools here: write the function, add its spec to TOOL_SPECS, register it in TOOLS.
"""
from __future__ import annotations

import json
from collections import defaultdict

from kit.providers import get_provider

provider = get_provider()


def gst_turnover(gstin: str, periods: list[str]) -> dict:
    """Declared taxable turnover (GSTR-3B) per return period, in rupees."""
    out = {}
    for p in periods:
        try:
            out[p] = provider.get_gstr3b(gstin, p)["sup_details"]["osup_det"]["txval"]
        except Exception as e:  # missing month is itself a signal
            out[p] = f"unavailable: {type(e).__name__}"
    return {"gstin": gstin, "turnover_by_period": out}


def bank_credit_summary(customer_ref: str) -> dict:
    """Monthly bank credits and the largest payer's share, after Account Aggregator consent."""
    consent = provider.request_bank_consent(customer_ref, "2026-06-01", "2026-11-30")
    status = provider.bank_consent_status(consent["id"])
    if status != "ACTIVE":
        return {"consent_status": status, "note": "No data: customer has not approved consent."}
    monthly = defaultdict(float)
    payers = defaultdict(lambda: defaultdict(float))
    for acc in provider.fetch_bank_accounts(consent["id"]):
        for t in acc["account"]["transactions"]["transaction"]:
            if t["type"] != "CREDIT":
                continue
            month = t["valueDate"][:7]
            monthly[month] += t["amount"]
            payer = "CASH DEPOSITS" if t["mode"] == "CASH" else t["narration"].split("/")[-1]
            payers[month][payer] += t["amount"]
    summary = {}
    for m in sorted(monthly):
        top, amt = max(payers[m].items(), key=lambda kv: kv[1])
        summary[m] = {"credits_inr": round(monthly[m], 2), "largest_payer": top,
                      "largest_payer_share_pct": round(100 * amt / monthly[m], 1)}
    return {"consent_status": status, "monthly": summary}


def verify_gstin(gstin: str) -> dict:
    """Registration details for a GSTIN: name, constitution, registration date, status."""
    r = provider.verify_gstin(gstin)
    keep = ["GSTIN", "legal_name_of_business", "constitution_of_business", "date_of_registration",
            "gst_in_status", "principal_place_address", "message"]
    return {k: r.get(k) for k in keep if k in r}


# Registry: the ONLY functions the agent can run. Anything else the LLM asks for is refused.
TOOLS = {"gst_turnover": gst_turnover, "bank_credit_summary": bank_credit_summary, "verify_gstin": verify_gstin}

TOOL_SPECS = [
    {"type": "function", "function": {
        "name": "gst_turnover", "description": gst_turnover.__doc__,
        "parameters": {"type": "object", "properties": {
            "gstin": {"type": "string"},
            "periods": {"type": "array", "items": {"type": "string", "description": "MMYYYY"}}},
            "required": ["gstin", "periods"]}}},
    {"type": "function", "function": {
        "name": "bank_credit_summary", "description": bank_credit_summary.__doc__,
        "parameters": {"type": "object", "properties": {"customer_ref": {"type": "string"}},
                       "required": ["customer_ref"]}}},
    {"type": "function", "function": {
        "name": "verify_gstin", "description": verify_gstin.__doc__,
        "parameters": {"type": "object", "properties": {"gstin": {"type": "string"}}, "required": ["gstin"]}}},
]

# Arguments the offline mock LLM uses (matches the Sabarmati demo case).
MOCK_ARGS = {
    "gst_turnover": {"gstin": "24AAKCS4821M1Z2", "periods": ["062026", "072026", "082026", "092026", "102026", "112026"]},
    "bank_credit_summary": {"customer_ref": "sabarmati"},
    "verify_gstin": {"gstin": "24AAQFN2290R1ZI"},
}


def run_tool(name: str, arguments: dict) -> str:
    """Run a tool by name with validated arguments; return JSON text for the LLM."""
    if name not in TOOLS:
        return json.dumps({"error": f"Unknown tool '{name}' refused."})
    try:
        return json.dumps(TOOLS[name](**arguments), default=str)
    except TypeError as e:
        return json.dumps({"error": f"Bad arguments for {name}: {e}"})
