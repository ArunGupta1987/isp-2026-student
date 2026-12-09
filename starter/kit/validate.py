"""Validate synthetic data files against the data contracts.

Usage:
    python -m kit.validate data/sabarmati

File naming rule: <contract-name>__<anything>.json
    e.g. aa_deposit__savings-001.json  ->  checked against contracts/aa_deposit/schema.json

Checks, all done by code (never by the LLM):
  1. The file matches the contract's JSON Schema.
  2. Identifiers are well-formed (GSTIN checksum, PAN, IFSC, MICR).
  3. The file carries the marker  "_meta": {"synthetic": true}
"""
import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

from kit import formats

KIT_ROOT = Path(__file__).resolve().parent.parent
CONTRACTS = KIT_ROOT / "contracts"

ID_CHECKS = {
    "gstin": formats.is_valid_gstin,
    "pan": formats.is_valid_pan,
    "ifsc": formats.is_valid_ifsc,
    "ifsccode": formats.is_valid_ifsc,
    "micr": formats.is_valid_micr,
    "micrcode": formats.is_valid_micr,
}


def load_schema(contract: str) -> dict:
    path = CONTRACTS / contract / "schema.json"
    if not path.exists():
        raise FileNotFoundError(f"No contract named '{contract}' (expected {path})")
    return json.loads(path.read_text(encoding="utf-8"))


def _walk_ids(node, path="$"):
    """Yield (path, key, value) for every identifier-like string field."""
    if isinstance(node, dict):
        for k, v in node.items():
            p = f"{path}.{k}"
            if isinstance(v, str) and k.lower() in ID_CHECKS:
                yield p, k.lower(), v
            else:
                yield from _walk_ids(v, p)
    elif isinstance(node, list):
        for i, v in enumerate(node):
            yield from _walk_ids(v, f"{path}[{i}]")


def validate_payload(contract: str, payload, require_synthetic_marker=True) -> list[str]:
    """Return a list of problems (empty list = valid)."""
    errors = []
    validator = Draft202012Validator(load_schema(contract), format_checker=FormatChecker())
    for e in sorted(validator.iter_errors(payload), key=lambda e: list(e.path)):
        loc = "$" + "".join(f"[{p}]" if isinstance(p, int) else f".{p}" for p in e.path)
        errors.append(f"schema  {loc}: {e.message}")
    for p, key, value in _walk_ids(payload):
        if not ID_CHECKS[key](value):
            errors.append(f"format  {p}: '{value}' is not a valid {key.upper()}")
    if require_synthetic_marker:
        meta = payload.get("_meta", {}) if isinstance(payload, dict) else {}
        if meta.get("synthetic") is not True:
            errors.append('marker  $._meta.synthetic must be true for synthetic data')
    return errors


def validate_file(path: Path) -> list[str]:
    contract = path.name.split("__", 1)[0]
    payload = json.loads(path.read_text(encoding="utf-8"))
    return validate_payload(contract, payload)


def main(folder: str) -> int:
    files = sorted(Path(folder).rglob("*__*.json"))
    if not files:
        print(f"No files named <contract>__<name>.json found in {folder}")
        return 1
    bad = 0
    for f in files:
        try:
            problems = validate_file(f)
        except Exception as exc:  # unreadable JSON, unknown contract, ...
            problems = [f"error   {exc}"]
        status = "OK  " if not problems else "FAIL"
        print(f"{status} {f}")
        for prob in problems:
            print(f"       {prob}")
        bad += bool(problems)
    print(f"\n{len(files) - bad}/{len(files)} files valid")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "data"))
