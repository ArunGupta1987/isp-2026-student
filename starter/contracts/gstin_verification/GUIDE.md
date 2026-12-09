# Contract: `gstin_verification`: GST registration lookup

**What it is:** the GST registry entry for a GSTIN: legal and trade name, constitution (e.g. LLP), registration date, status and address.

**Source format:** Cashfree's Verify GSTIN v2 response. Field names were confirmed from Cashfree's API reference.

**Confidence:** high.

## Key fields and what a lender reads from them
| Field | Meaning | What a credit analyst looks for |
|---|---|---|
| `legal_name_of_business` / `trade_name_of_business` | Registered names | Do they match the loan file and bank narrations? |
| `date_of_registration` | When GST registration began | **A very recent registration for a big counterparty is a red flag** (e.g. a shell entity) |
| `constitution_of_business` | Proprietorship, Partnership, LLP, Private Limited Company, … | Ownership structure; check against related parties |
| `gst_in_status` | Active / Cancelled / Suspended | Cancelled = not trading legitimately |
| `principal_place_address` | Registered address | The same address or street as the borrower can indicate a related party |
| `valid`, `message` | Whether the GSTIN exists | `"GSTIN Doesn't Exist"` → fabricated invoices or counterparties |

When a GSTIN is not found, the real API returns only `reference_id`, `GSTIN` and `message`. The contract allows this.

## Realism rules when generating
- Build GSTINs with `kit.formats.make_gstin`. The first 2 digits are the state, the next 10 characters are the entity's PAN, then the entity number, then `Z`, then a checksum.
- The PAN's 4th character must match `constitution_of_business`:
  - C = Company
  - F = Firm or LLP
  - P = Individual or proprietor
- Use real Indian GST jurisdiction naming styles, but fictional names.

## Swapping to the live format later
- **Cashfree:** this contract is Cashfree's own response shape.
- **Setu GST:** response field names differ. Map them in the adapter.
- **Sandbox test GSTINs:** Setu's (e.g. `27AAICB3918J1CT`) **fail the real checksum**. Validate live responses with `require_synthetic_marker=False` and expect format warnings on these sandbox values.
