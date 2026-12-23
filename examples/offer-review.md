# Four questions to ask before accepting a price

All amounts are fictional USD thousands unless a share count or rate is shown. Each exhibit has its own date, decision owner and assumptions. The exhibits can also be used independently.

## What earnings does the buyer's bid assume?

The component maker in the [operating case](operating.md) receives a 1,500 offer for the same operations on 30 June 2030. To interrogate the bid, hold forecast FCFF at 80 and 88, annual end-year WACC at 10%, steady growth at 2% and incremental ROIC at 10%. This time treasury cannot substantiate the debt balance. The operating work can proceed. The seller's equity proceeds cannot.

| Line | Reconstruction | Result |
| --- | --- | ---: |
| PV of years 1 and 2 | 80/1.10 + 88/1.10² | 145.45 |
| Bid-implied terminal value at year 2 | 1,500 × 1.10² − 80 × 1.10 − 88 | 1,639.00 |
| Required first terminal-year FCFF | 1,639 × (10% − 2%) | 131.12 |
| Required first terminal-year NOPAT | 131.12 / (1 − 2%/10%) | 163.90 |
| Plan to price | 163.90 / 134.64 − 1 | +21.73% |

Forward check: (80 × 1.10 + 88 + 131.12/0.08)/1.10² = 1,500. The quoted price would require about 29.26 more mature-year NOPAT than the plan if those other inputs hold. A different discount rate, reinvestment return or buyer-only saving could also explain it. The founder asks for capacity and contribution-margin evidence and a breakdown of buyer-specific synergies before describing the bid as a stand-alone value. In the optional [calculator input](operating-input.json), set `offered_operating_ev` to 1500 and `funded_debt` to null to reproduce the diagnostic.

## Can a financing arrive in time?

A fixture maker must prepay production expenses. Schedule R dated 4 January 2031 states opening available cash of 92 and a minimum of 28. Receipts and uses below are forecasts. An unsigned lender indication for 40 cannot draw before week 3.

| End of week | Customer receipts | Uses | Unfunded balance | Balance if 96 primary arrives before week-2 uses |
| --- | ---: | ---: | ---: | ---: |
| 1 | 6 | 52 | 46 | 46 |
| 2 | 4 | 54 | −4 | 92 |
| 3 | 88 | 20 | 64 | 160 |

Week 2 is the first observed breach. At least 32 must be available by the low point to maintain the floor under the weekly ordering. If the 54 outflow precedes the 4 receipt, the balance reaches −8 and the need is 36. If week 3 then opens at −4 and its 20 of uses also precede collections, the balance touches −24 and the peak need is 52. The exact day and actual peak require the payment calendar. Forecast a known receipt at its collection date. The founder compares delaying the prepayment with obtaining a signed and drawable bridge; the positive week-3 balance does not resolve the earlier shortfall.

A second unsigned term sheet offers 96 primary at 384 pre-money. The sole founder owns 680 shares, the company has no existing pool, and the pre-pricing pool top-up must equal 12% of fully diluted post-round shares. Investor fraction = 96/480 = 20%. Founder fraction = 1 − 0.20 − 0.12 = 68%. The denominator is 680/0.68 = 1,000.

| Fully diluted line | Shares or reserve | Share of post-round denominator |
| --- | ---: | ---: |
| Founder issued | 680 | 68% |
| Unissued pool | 120 | 12% |
| Primary investor issued | 200 | 20% |

Price = 384/(680+120) = 0.48 per share in the case's thousand-dollar unit, or $480/share. Issuing 200 shares delivers 96 before fees. The founder would retain 80% on the same simple issuance with no pool top-up. Only 880 shares are issued after this closing. Voting and distribution rights need the executed documents. Do not treat the conditional 96 as committed runway.

## What clears at closing?

A sole common shareholder is evaluating two contemporaneous offers with the same tax convention. The signed-example definition for S states a 970 operating price before additional earnout. T pays 850 net seller cash now. All amounts below are before owner tax.

| Settlement of S | Effect | Running amount |
| --- | ---: | ---: |
| Operating price | 970 | 970 |
| Eligible closing cash | +35 | 1,005 |
| Debt paid off | −140 | 865 |
| Delivered working capital 74 less agreed peg 90 | −16 | 849 |
| Seller expenses | −9 | 840 |
| Escrow withheld for one year | −70 | **770 now** |

At one year S may release 0–70 of escrow and pay a separate 0–150 earnout. For a purely illustrative 10% annual opportunity rate, immediate-equivalent seller proceeds span 770 to 770 + 220/1.10 = 970. Matching T requires **88 at year one** in total. Full escrow release leaves 18 to earn; zero release requires an 88 earnout. Neither a probability-weighted expected value nor net-after-tax proceeds can be inferred. Ask who controls the earnout measure, what indemnities can consume the escrow, and whether the two payouts are correlated. A holdback reduces closing cash but only the lost portion permanently reduces nominal receipts.

## Does the old price still apply?

Fictional 31 March review. Prior operating consideration 1,800 and like-scope trailing gross profit 450 implied 4.0×. If a comparable index contraction of 15% is a valid proxy, the updated multiple is 3.4×. At trailing gross profit of 500 that implies operating value of 1,700. Show the movements: higher gross profit at 4× adds 200; repricing that 500 at 3.4× removes 300. At 150 eligible cash and 390 debt, no other bridge items in this scenario, aggregate equity is 1,460. Different peer economics or rights could invalidate this indication. No common-share value follows without class terms.

An unexpected cancellation first becomes known on 10 April. Log it as a subsequent event, request a revised forecast and open a new measurement. If evidence instead shows that the customer gave notice before 31 March, trace when that information was reasonably available, flag the discrepancy and reassess the March basis. Preserve both records.
