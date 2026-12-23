# The operating business and the equity residual

**Decision.** A fictional bootstrapped component maker is deciding whether to commission a sale appraisal. The founder wants to understand which assumptions matter before approaching a buyer. Continuing operations as of 30 June 2030, information available that day, nominal USD thousands. This is an illustrative management scenario for all operations, followed by a bridge to all equity. The security ledger is unavailable.

## From operations to cash

Sheet A (fictional planning extract, rows 5–12) assumes annual end-June cash flows, 16% EBIT margin and cash operating tax at 25% of EBIT. Volume and price support for the sales ramp still needs corroboration. Balance sheet B (30 June 2030, treasury schedule) identifies 50 of **surplus** cash and 200 of funded debt. It asserts no other adjustments for this illustration. The R&D, lease and pension perimeter would need verification in a real sale.

| USD thousands | June 2031 | June 2032 |
| --- | ---: | ---: |
| Revenue | 1,000 | 1,100 |
| EBIT | 160 | 176 |
| Operating cash tax | 40 | 44 |
| NOPAT | 120 | 132 |
| Depreciation | 40 | 44 |
| Capital expenditure | 65 | 70 |
| Increase in operating working capital | 15 | 18 |
| FCFF | 80 | 88 |

The assumed steady state begins in year 3. Sheet A uses nominal WACC 10%, growth 2% and incremental ROIC 10%. Year 3 NOPAT = 132 × 1.02 = 134.64. Reinvest 20% to sustain growth, leaving 107.712 of FCFF. The 30 June 2032 terminal value is 107.712 / (0.10 − 0.02) = 1,346.40. Discounting 80 one year, 88 two years and the terminal two years gives 72.73 + 72.73 + 1,112.73 = **1,258.18 operating EV** using unrounded components. Add 50 and deduct 200 to get **1,108.18 aggregate equity**. Cross-check by rolling the time-zero EV to year 2 and removing both explicit cash flows: 1,258.181818 × 1.10² − 80 × 1.10 − 88 = 1,346.40.

About 88.4% of EV comes from the terminal period. The jump from 88 to 107.712 depends on a move from 44 of year-2 net reinvestment to about 26.93 in year 3. A machinery replacement cycle could prevent that reduction. A contrary scenario holds year-3 net reinvestment at 44 and grows it 2% thereafter. This implies about 6.12% incremental ROIC (2% × 134.64 / 44), year-3 FCFF of 90.64, operating EV of 1,081.82 and aggregate equity of 931.82. That uses the same discount rate and growth while challenging the capital assumption directly. Request the maintenance plan and actual capital returns. If the transition is unsupported, extend the forecast or withhold the perpetual case.

## What changes the decision?

Each row resets from the base. The joint stress changes all three drivers. The tax assumption stays at 25%, explicit depreciation, capex and working capital stay fixed, and the same margin applies through the terminal year. Changing growth resets both year-3 NOPAT and reinvestment.

| Scenario | WACC | Growth | EBIT margin | Operating EV | All-equity residual |
| --- | ---: | ---: | ---: | ---: | ---: |
| Base | 10% | 2% | 16% | 1,258.18 | 1,108.18 |
| Higher funding risk | 12% | 2% | 16% | 1,000.26 | 850.26 |
| Slower stable growth | 10% | 1% | 16% | 1,247.27 | 1,097.27 |
| Lower margin | 10% | 2% | 14% | 1,091.82 | 941.82 |
| Joint stress | 12% | 1% | 14% | 875.92 | 725.92 |

**Interpretation.** Raising growth while fixing terminal cash mechanically hides its reinvestment cost. Here the chosen incremental ROIC equals the base WACC. A lower growth rate releases capital and largely offsets slower NOPAT growth. The forecast depends more on sustainable margin, capital needs and risk within these scenarios. The stress values have no assigned probability.

## Dated market cross-check

Peer tape C, 30 June 2030, independently fictional observations. All retained peers sell components with comparable end markets and use trailing 12-month consolidated EBIT ending that June. Assume a common currency, perimeter, lease convention and no exceptional items for this exercise. Subject trailing EBIT is 150. The two forecast EBIT values above belong to later periods.

| Candidate | Observation | Screen decision |
| --- | --- | --- |
| A | EV 1,440 / LTM EBIT 160 = 9× | Retain conditionally; smaller and more concentrated |
| B | EV 2,160 / LTM EBIT 216 = 10× | Retain conditionally; larger and more diversified |
| C | Quote from June 2028, preceding a tariff shift | Exclude until pricing and cost exposure are refreshed |
| D | Forward EBIT only, historical bridge unavailable | Exclude until a comparable trailing metric is reconstructed |

The observations imply **1,350–1,500 operating EV** on 150 of LTM EBIT. Dropping B leaves 1,350; dropping A leaves 1,500. On the same bridge the equity indications would be 1,200–1,350. This span is what two observations imply under these assumptions. It has no statistical confidence level.

**Founder decision.** Continue the sale appraisal only if the maintenance plan and normalized margin support a transferable cash stream. The base DCF sits below both trading indications. Buyers may expect greater durability, or the peer differences may warrant exclusion. Both techniques depend on sustainable margins; the price evidence is a cross-check, not a second independent verification of the margin forecast. Do not average the methods or convert a conditional enterprise estimate into the founder's sale proceeds. At the next review, the controller owns the capex evidence and the founder owns the executed rights ledger.

[Editable calculation input](operating-input.json) · [Manual method](../handbook/operating.md) · [Decision workpapers](../templates/decision-record.md)

### Reperform the calculation offline

Run `python tools/operating_case.py < examples/operating-input.json` from the root. The optional Python utility reads one JSON object from standard input and prints unrounded period cash flows and values. Work on a private copy of the input. Annual rates are decimal fractions, flows and balances share one nominal currency/scale, and `increase_in_wc` is a signed change. The rate, date, margin and eligibility judgments still belong to the analyst. The utility implements only full end-of-year periods, constant WACC, a positive mature NOPAT that grows at g, nonnegative steady growth funded from retained operating profit and an optional two-item bridge containing only surplus cash and funded debt. Omit either balance or use JSON null when unknown: operating EV is still returned and aggregate equity stays null. A reported zero is a distinct input. Add a nonnegative offered_operating_ev on the same scope and date for a single-driver reverse DCF. See the [bid check](offer-review.md#what-earnings-does-the-buyers-bid-assume). Use the manual workpaper for anything else. The label in `units` is user supplied; the utility cannot verify currency consistency.
