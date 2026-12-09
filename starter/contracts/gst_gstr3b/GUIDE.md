# Contract: `gst_gstr3b`, a monthly GST summary return

**What it is:** GSTR-3B is the monthly (or quarterly) summary return in which a business declares its sales and the tax on them, claims input tax credit (ITC), and pays the net tax. Lenders use it as **hard, government-filed evidence of turnover**.

**Source format:** the GSTN / GST offline-tool JSON. The field set matches a GST Suvidha Provider's published sample and the ReBIT `GSTR1_3B` schema.

**Confidence:** medium-high. GSTN's own developer schema could not be reached. A GSP's sample was used instead.

## Key fields and what a lender reads from them
| Field | Meaning | What a credit analyst looks for |
|---|---|---|
| `ret_period` | Return month, as `MMYYYY` | Gaps or late filing are themselves a signal |
| `sup_details.osup_det.txval` | Taxable value of outward supplies, i.e. **declared sales** | Compare with bank credits for the same month |
| `.iamt` / `.camt` / `.samt` / `.csamt` | Integrated GST, Central GST, State/UT GST and cess | Inter-state vs intra-state mix (IGST only applies across states) |
| `sup_details.osup_zero` / `osup_nil_exmp` | Zero-rated (exports) and nil-rated/exempt sales | A sudden shift can mean reclassification |
| `inter_sup.unreg_details[].pos` | Place of supply (2-digit state code) for sales to unregistered buyers | Geographic spread of customers |
| `itc_elg.itc_net` | Net input tax credit claimed | ITC that is high relative to output tax can indicate fake invoices |
| `intr_ltfee` | Interest and late fees paid | Late payment means cash stress |

## Realism rules when generating
- **Tax must be consistent with the rate.** For example, edible oil is taxed at 5%:
  - Sales within the state: CGST = SGST = 2.5% of `txval`.
  - Sales to other states: IGST = 5%.
- **`gstin`** must pass the checksum. Build it with `kit.formats.make_gstin(state_code, pan)` (24 = Gujarat, 27 = Maharashtra).
- **ITC** is usually somewhat below output tax for a trader (they buy before they sell).
- **Seasonality:** use realistic month-to-month variation (±5–10%), not identical numbers.
- **Plant signals deliberately:**
  - GST turnover diverging from bank credits
  - declining sales with steady ITC
  - late fees appearing
  - a missing month

## Swapping to the live format later
- **Via Account Aggregator,** the data arrives as the `GSTR1_3B` data type, a wrapper holding the last 18 months of GSTR-1 and GSTR-3B. The figures are the same, but the field names differ slightly. Your adapter maps these:
  - `ret_prd` → `ret_period`
  - `sup_inter` → `inter_sup`
  - `*_list` wrappers
  - `type` → `ty` inside the ITC items
- **Via a GSP or ASP integration,** the taxpayer grants OTP-based consent for each GSTIN.
