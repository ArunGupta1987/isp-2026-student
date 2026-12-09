"""Format rules for Indian financial identifiers.

These are deterministic checks: the LLM may generate an identifier,
but code decides whether it is well-formed.
"""
import re

_GSTIN_CHARS = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

PAN_RE = re.compile(r"^[A-Z]{5}[0-9]{4}[A-Z]$")
IFSC_RE = re.compile(r"^[A-Z]{4}0[A-Z0-9]{6}$")
MICR_RE = re.compile(r"^[0-9]{9}$")
GSTIN_RE = re.compile(r"^[0-9]{2}[A-Z]{5}[0-9]{4}[A-Z][1-9A-Z]Z[0-9A-Z]$")

# 4th character of a PAN = holder type
PAN_HOLDER_TYPES = {
    "P": "Individual", "C": "Company", "H": "Hindu Undivided Family",
    "F": "Firm / LLP", "A": "Association of Persons", "T": "Trust",
    "B": "Body of Individuals", "L": "Local Authority",
    "J": "Artificial Juridical Person", "G": "Government",
}


def gstin_checksum(first14: str) -> str:
    """Return the 15th (check) character for the first 14 GSTIN characters."""
    total = 0
    for i, ch in enumerate(first14):
        product = _GSTIN_CHARS.index(ch) * (2 if i % 2 else 1)
        total += product // 36 + product % 36
    return _GSTIN_CHARS[(36 - total % 36) % 36]


def make_gstin(state_code: str, pan: str, entity_no: str = "1") -> str:
    """Build a correctly check-summed GSTIN, e.g. make_gstin("24", "AAKCS1234F")."""
    body = f"{state_code}{pan}{entity_no}Z"
    return body + gstin_checksum(body)


def is_valid_gstin(gstin: str) -> bool:
    return bool(GSTIN_RE.match(gstin)) and gstin_checksum(gstin[:14]) == gstin[14]


def is_valid_pan(pan: str) -> bool:
    return bool(PAN_RE.match(pan)) and pan[3] in PAN_HOLDER_TYPES


def is_valid_ifsc(ifsc: str) -> bool:
    return bool(IFSC_RE.match(ifsc))


def is_valid_micr(micr: str) -> bool:
    return bool(MICR_RE.match(micr))
