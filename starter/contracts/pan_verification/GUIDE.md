# Contract: `pan_verification`: PAN check

**What it is:** confirms that a PAN exists and returns the holder's name, category and whether the PAN is linked to Aadhaar.

**Source format:** Setu's PAN API response.

**Confidence:** high for structure. Two values were not published by Setu:
- the full list of `aadhaar_seeding_status` values (only `LINKED` is documented)
- the `verification` value for an invalid PAN (`failed` is assumed)

## Key fields and what a lender reads from them
| Field | Meaning | What a credit analyst looks for |
|---|---|---|
| `verification` | `success` / `failed` | Does the PAN exist? |
| `data.full_name` | Name on the PAN | Does it match the KYC documents and bank account holder name? |
| `data.category` | Individual, Company, Firm, … | Must match the borrower type |
| `data.aadhaar_seeding_status` | PAN–Aadhaar link | An unlinked PAN can become inoperative |

## Realism rules when generating
- PAN format: 5 letters, 4 digits, 1 letter.
  - The 4th letter is the holder type: P = individual, C = company, F = firm/LLP, H = HUF, T = trust.
  - For individuals, the 5th letter is the first letter of the surname.
- **The last letter is a check character whose algorithm is not public.** Don't claim generated PANs are "valid". They are well-formed only.
- Any fictional PAN could belong to a real person. Always keep the `_meta.synthetic` marker, and never use a real person's PAN.

## Swapping to the live format later
- **Request:** `POST /api/verify/pan` with `pan`, `consent: "Y"` and a `reason` of at least 20 characters. Recording the consent and reason is itself a compliance requirement: store them in your audit log.
- **Setu sandbox behaviour:**
  - `ABCDE1234A` → valid
  - `ABCDE1234B` → invalid
  - any other PAN → 404
