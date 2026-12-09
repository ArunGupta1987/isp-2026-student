"""Generate the Sabarmati Agro Traders demo case (fictional) in the kit's data formats.

Students normally ask Claude to generate data from a contract. This script exists so
the instructor's Detective Agent demo is reproducible: same seed, same files.

    python data/sabarmati/generate.py
    python -m kit.validate data/sabarmati

The story (matches Demo Data/sabarmati-agro-traders):
  * GST turnover falls ~40% from Sep 2026, but bank credits barely fall.
  * A new payer, Narmada Foods LLP (GST-registered Jul 2026), rises to ~40% of credits.
  * Cash-credit utilisation climbs from 71% to 96% of a INR 150 lakh limit.
  * The promoter's personal bureau report shows a burst of recent credit enquiries.
"""
import json
import random
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from kit.formats import make_gstin  # noqa: E402

OUT = Path(__file__).resolve().parent
rng = random.Random(2026)
LAKH = 100_000
META = {"synthetic": True, "scenario": "sabarmati-agro-traders", "generated_by": "data/sabarmati/generate.py"}

BORROWER_PAN = "AAKCS4821M"        # fictional company PAN (4th char C = company)
PROMOTER_PAN = "ADZPD7314K"        # fictional individual PAN (4th char P = individual)
NARMADA_PAN = "AAQFN2290R"         # fictional LLP PAN (4th char F = firm/LLP)
GSTIN = make_gstin("24", BORROWER_PAN)          # 24 = Gujarat
NARMADA_GSTIN = make_gstin("24", NARMADA_PAN)
CC_LIMIT = 150 * LAKH

# month -> (GST turnover lakh, bank credits lakh, credit txn count, Narmada share %, month-end CC utilisation %)
MONTHS = {
    (2026, 6): (50.2, 49.5, 219, 0, 71),
    (2026, 7): (48.1, 47.2, 210, 0, 74),
    (2026, 8): (46.0, 45.3, 201, 0, 78),
    (2026, 9): (30.4, 44.1, 118, 35, 88),
    (2026, 10): (29.1, 45.0, 104, 38, 93),
    (2026, 11): (28.3, 43.2, 97, 41, 96),
}
RETAILERS = ["Shreeji Kirana Stores", "Ambika Provision Mart", "Jalaram Traders", "Om Sai General Store",
             "Krishna Super Market", "Bhagyoday Stores", "Navkar Provisions", "Gayatri Trading Co"]
SUPPLIERS = ["Saurashtra Oil Mills", "Kutch Edible Oils Ltd", "Deesa Pulses Co"]
IST = "+05:30"


def write(name, payload):
    payload["_meta"] = META
    (OUT / name).write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")


def ts(d: date, hour=None):
    h = hour if hour is not None else rng.randint(9, 19)
    return f"{d.isoformat()}T{h:02d}:{rng.randint(0, 59):02d}:{rng.randint(0, 59):02d}{IST}"


def month_days(y, m):
    d = date(y, m, 1)
    while d.month == m:
        yield d
        d += timedelta(days=1)


def split_amount(total, n):
    """Split total into n positive random parts."""
    w = [rng.uniform(0.5, 1.5) for _ in range(n)]
    s = sum(w)
    return [round(total * x / s, 2) for x in w]


# ---------- 1. Account Aggregator: cash-credit current account ----------
txns, seq = [], 0
balance = -0.70 * CC_LIMIT                     # overdrawn (cash credit), opening Jun 2026
for (y, m), (_, credits_l, n_cr, narmada_pct, util) in MONTHS.items():
    days = [d for d in month_days(y, m) if d.weekday() != 6]
    credits_total = credits_l * LAKH
    narmada_total = credits_total * narmada_pct / 100
    events = []
    if narmada_total:
        for amt in split_amount(narmada_total, 4):
            events.append(("CREDIT", "FT", amt, rng.choice(days), f"NEFT/N{rng.randint(10**9, 10**10)}/NARMADA FOODS LLP"))
    for amt in split_amount(credits_total - narmada_total, n_cr - (4 if narmada_total else 0)):
        mode = rng.choice(["UPI", "UPI", "FT", "CASH"])
        name = rng.choice(RETAILERS).upper()
        narr = {"UPI": f"UPI/{rng.randint(10**11, 10**12)}/{name}", "FT": f"NEFT/{rng.randint(10**9, 10**10)}/{name}",
                "CASH": "CASH DEPOSIT/BRANCH"}[mode]
        events.append(("CREDIT", mode, amt, rng.choice(days), narr))
    # debits: month-end utilisation target fixes total debits
    target_balance = -util / 100 * CC_LIMIT
    debit_total = credits_total + (balance - target_balance)
    fixed = [(2.1 * LAKH, date(y, m, 5), "LOAN EMI/TERM LOAN A/C XXXX4417"),
             (1.85 * LAKH, date(y, m, 1), "RENT/WAREHOUSE NAROL"),
             (3.40 * LAKH, date(y, m, 7), "SALARY/STAFF")]
    for amt, d, narr in fixed:
        events.append(("DEBIT", "FT", amt, d, narr))
    rest = debit_total - sum(f[0] for f in fixed)
    for amt in split_amount(rest, 14):
        events.append(("DEBIT", "FT", amt, rng.choice(days), f"RTGS/{rng.randint(10**9, 10**10)}/{rng.choice(SUPPLIERS).upper()}"))
    events.sort(key=lambda e: e[3])
    for typ, mode, amt, d, narr in events:
        balance += amt if typ == "CREDIT" else -amt
        seq += 1
        ref = f"{rng.randint(10**11, 10**12)}"
        txns.append({"type": typ, "mode": mode, "amount": round(amt, 2), "currentBalance": f"{balance:.2f}",
                     "transactionTimestamp": ts(d), "valueDate": d.isoformat(), "txnId": f"S{seq:08d}",
                     "narration": narr, "reference": ref})

write("aa_deposit__cash-credit-account.json", {"account": {
    "linkedAccRef": "c3f1a9e2-5b7d-4e1a-9c2f-0d8b6a4e7f21", "maskedAccNumber": "XXXXXXXX7731",
    "type": "deposit", "version": "1.1",
    "profile": {"holders": {"type": "SINGLE", "holder": [{
        "name": "SABARMATI AGRO TRADERS PVT LTD", "dob": "2017-04-18", "mobile": "9800012345",
        "nominee": "NOT-REGISTERED", "landline": "", "address": "Plot 14, Narol Industrial Estate, Ahmedabad 382405",
        "email": "accounts@sabarmati-agro.example", "pan": BORROWER_PAN, "ckycCompliance": True}]}},
    "summary": {"currentBalance": f"{balance:.2f}", "currency": "INR", "exchgeRate": "",
                "balanceDateTime": f"2026-11-30T23:59:00{IST}", "type": "CURRENT", "branch": "Narol, Ahmedabad",
                "facility": "CC", "ifscCode": "EXMP0004120", "micrCode": "380999041", "openingDate": "2017-05-02",
                "currentODLimit": f"{CC_LIMIT:.2f}", "drawingLimit": f"{CC_LIMIT:.2f}", "status": "ACTIVE"},
    "transactions": {"startDate": "2026-06-01", "endDate": "2026-11-30", "transaction": txns}}})

# ---------- 2. GSTR-3B returns ----------
for (y, m), (turnover_l, *_rest) in MONTHS.items():
    tx = round(turnover_l * LAKH, 2)
    intra, inter = round(tx * 0.88, 2), round(tx * 0.12, 2)      # 5% GST on edible oil / pulses
    out = {"txval": tx, "iamt": round(inter * 0.05, 2), "camt": round(intra * 0.025, 2),
           "samt": round(intra * 0.025, 2), "csamt": 0}
    itc_i, itc_c = round(out["iamt"] * 0.93, 2), round(out["camt"] * 0.93, 2)
    write(f"gst_gstr3b__{y}-{m:02d}.json", {
        "gstin": GSTIN, "ret_period": f"{m:02d}{y}",
        "sup_details": {"osup_det": out, "osup_zero": {"txval": 0, "iamt": 0, "csamt": 0}, "osup_nil_exmp": {"txval": 0},
                        "isup_rev": {"txval": 0, "iamt": 0, "camt": 0, "samt": 0, "csamt": 0}, "osup_nongst": {"txval": 0}},
        "inter_sup": {"unreg_details": [{"pos": "27", "txval": inter, "iamt": round(inter * 0.05, 2)}],
                      "comp_details": [], "uin_details": []},
        "itc_elg": {"itc_avl": [{"ty": "OTH", "iamt": itc_i, "camt": itc_c, "samt": itc_c, "csamt": 0}],
                    "itc_rev": [{"ty": "OTH", "iamt": 0, "camt": 0, "samt": 0, "csamt": 0}],
                    "itc_net": {"iamt": itc_i, "camt": itc_c, "samt": itc_c, "csamt": 0},
                    "itc_inelg": [{"ty": "OTH", "iamt": 0, "camt": 0, "samt": 0, "csamt": 0}]},
        "intr_ltfee": {"intr_details": {"iamt": 0, "camt": 0, "samt": 0, "csamt": 0}}})

# ---------- 3. GSTIN verifications ----------
def gstin_record(ref, gstin, legal, trade, reg_date, constitution, addr, pin, activities):
    split = {"building_name": "", "street": addr, "location": "Narol", "building_number": "", "district": "Ahmedabad",
             "state": "Gujarat", "city": "Ahmedabad", "flat_number": "", "latitude": "", "longitude": "", "pincode": pin}
    return {"reference_id": ref, "GSTIN": gstin, "legal_name_of_business": legal, "trade_name_of_business": trade,
            "center_jurisdiction": "Range-II, Division-V, Ahmedabad South", "state_jurisdiction": "Ghatak 52 (Ahmedabad)",
            "date_of_registration": reg_date, "constitution_of_business": constitution, "taxpayer_type": "Regular",
            "gst_in_status": "Active", "last_update_date": "2026-11-02", "nature_of_business_activities": activities,
            "principal_place_address": f"{addr}, Ahmedabad, Gujarat, {pin}", "principal_place_split_address": split,
            "additional_address_array": [], "valid": True, "message": "GSTIN Exists"}


write("gstin_verification__sabarmati.json", gstin_record(
    90412337, GSTIN, "SABARMATI AGRO TRADERS PRIVATE LIMITED", "SABARMATI AGRO TRADERS", "2017-07-01",
    "Private Limited Company", "Plot 14, Narol Industrial Estate", "382405", ["Wholesale Business", "Warehouse / Depot"]))
write("gstin_verification__narmada-foods.json", gstin_record(
    90412338, NARMADA_GSTIN, "NARMADA FOODS LLP", "NARMADA FOODS", "2026-07-15",
    "Limited Liability Partnership", "Shed 3, Narol Industrial Estate", "382405", ["Wholesale Business"]))

# ---------- 4. PAN verification of the promoter ----------
write("pan_verification__promoter.json", {
    "data": {"aadhaar_seeding_status": "LINKED", "category": "Individual", "full_name": "HITESH RAMESHBHAI DESAI",
             "first_name": "HITESH", "middle_name": "RAMESHBHAI", "last_name": "DESAI"},
    "message": "PAN is valid", "verification": "success", "traceId": "1-6f2a91c0-5e3b7a8d9c1f2e4b6a8d0c13"})

# ---------- 5. Promoter's personal credit report (approximate format) ----------
write("credit_report__promoter.json", {"consumerCreditData": [{
    "tuefHeader": {"enquiryMemberUserId": "DEMO0001", "memberRefNo": "SAT-2026-11", "dateProcessed": "14112026"},
    "names": [{"name": "HITESH RAMESHBHAI DESAI", "birthDate": "09031978", "gender": "2"}],
    "ids": [{"idType": "01", "idNumber": PROMOTER_PAN}],
    "scores": [{"scoreName": "CIBILTUSC3", "score": "00718", "scoreDate": "14112026",
                "reasonCodes": [{"reasonCodeName": "reasonCode1", "reasonCodeValue": "Too many recent enquiries"},
                                {"reasonCodeName": "reasonCode2", "reasonCodeValue": "High credit card utilisation"}]}],
    "accounts": [
        {"index": "T001", "memberShortName": "NOT DISCLOSED", "accountType": "02", "ownershipIndicator": 1,
         "dateOpened": "12082019", "lastPaymentDate": "05112026", "dateReported": "10112026", "dateClosed": None,
         "highCreditAmount": 4500000, "currentBalance": 3120400, "amountOverdue": 0, "creditLimit": None,
         "interestRate": 8.9, "paymentTenure": 240, "emiAmount": 40200, "collateralType": "01",
         "suitFiled": None, "writtenOffAndSettled": None, "writtenOffAmountTotal": 0, "settlementAmount": 0,
         "paymentHistory": "000000000000000000000000000000000000", "paymentStartDate": "01112026", "paymentEndDate": "01122023"},
        {"index": "T002", "memberShortName": "NOT DISCLOSED", "accountType": "10", "ownershipIndicator": 1,
         "dateOpened": "03012021", "lastPaymentDate": "28102026", "dateReported": "10112026", "dateClosed": None,
         "highCreditAmount": 600000, "currentBalance": 571800, "amountOverdue": 0, "creditLimit": 600000,
         "interestRate": None, "paymentTenure": None, "emiAmount": None, "collateralType": "00",
         "suitFiled": None, "writtenOffAndSettled": None, "writtenOffAmountTotal": 0, "settlementAmount": 0,
         "paymentHistory": "000000000000000000000000000000000000", "paymentStartDate": "01112026", "paymentEndDate": "01122023"},
        {"index": "T003", "memberShortName": "NOT DISCLOSED", "accountType": "05", "ownershipIndicator": 1,
         "dateOpened": "22102026", "lastPaymentDate": "22102026", "dateReported": "10112026", "dateClosed": None,
         "highCreditAmount": 1500000, "currentBalance": 1500000, "amountOverdue": 0, "creditLimit": None,
         "interestRate": 15.5, "paymentTenure": 36, "emiAmount": 52360, "collateralType": "00",
         "suitFiled": None, "writtenOffAndSettled": None, "writtenOffAmountTotal": 0, "settlementAmount": 0,
         "paymentHistory": "000", "paymentStartDate": "01112026", "paymentEndDate": "01112026"}],
    "enquiries": [
        {"index": "I001", "enquiryDate": "18092026", "memberShortName": "NOT DISCLOSED", "enquiryPurpose": "05", "enquiryAmount": 1000000},
        {"index": "I002", "enquiryDate": "04102026", "memberShortName": "NOT DISCLOSED", "enquiryPurpose": "05", "enquiryAmount": 1500000},
        {"index": "I003", "enquiryDate": "15102026", "memberShortName": "NOT DISCLOSED", "enquiryPurpose": "05", "enquiryAmount": 1500000},
        {"index": "I004", "enquiryDate": "02112026", "memberShortName": "NOT DISCLOSED", "enquiryPurpose": "10", "enquiryAmount": 300000}]}]})

# ---------- 6. A term-loan EMI collected through a payment gateway ----------
write("payment_razorpay__emi-nov-2026.json", {
    "id": "pay_SAT26NovEmi01x", "entity": "payment", "amount": 210000 * 100, "currency": "INR", "status": "captured",
    "order_id": "order_SAT26NovOrd01", "invoice_id": None, "international": False, "method": "netbanking",
    "amount_refunded": 0, "refund_status": None, "captured": True, "description": "Term loan EMI Nov 2026",
    "card_id": None, "bank": "EXMP", "wallet": None, "vpa": None, "email": "accounts@sabarmati-agro.example",
    "contact": "+919800012345", "customer_id": None, "token_id": None, "notes": {"loan_account": "XXXX4417"},
    "fee": 0, "tax": 0, "error_code": None, "error_description": None, "error_source": None, "error_step": None,
    "error_reason": None, "acquirer_data": {"bank_transaction_id": "5017342"}, "upi": {}, "card": None,
    "created_at": int(datetime(2026, 11, 5, 10, 12).timestamp())})

print(f"Wrote Sabarmati case to {OUT}  (borrower GSTIN {GSTIN}, Narmada GSTIN {NARMADA_GSTIN})")
