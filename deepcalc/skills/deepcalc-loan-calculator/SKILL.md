---
name: deepcalc-loan-calculator
description: "Loan and mortgage calculator: the monthly payment, total interest and an amortization schedule in a spreadsheet with working formulas, and what extra payments or another rate save. Use when the person asks about a mortgage, car loan, student loan or refinancing, a monthly payment, or how long a debt takes to pay off."
---

# Work out a loan or a mortgage

It needs the amount, the yearly interest rate and the years. If the rate is missing, ask; never guess today's rates.

## The sheet

| | A | B |
|---|---|---|
| 1 | Loan amount | 250000 |
| 2 | Interest rate | 4.5% |
| 3 | Years | 30 |
| 4 | Extra a month | 0 |
| 5 | Monthly payment | =IF(B2=0,B1/(B3*12),PMT(B2/12,B3*12,-B1)) |
| 6 | Total interest | =SUM(C10:C369) |
| 7 | Months to pay off | =COUNTIF(B10:B369,">0") |

The schedule starts under a header in row 9 (Month, Payment, Interest, Principal, Balance), one row a month for the loan's full length:

- A10: 1, then =A10+1
- B10: =MIN($B$5+$B$4,B1+C10), then =MIN($B$5+$B$4,E10+C11)
- C10: =B1*$B$2/12, then =E10*$B$2/12
- D10: =B10-C10
- E10: =B1-D10, then =E10-D11

The ranges in B6 and B7 end at row 9 plus the number of months. With those numbers the payment is 1,266.71 a month and the interest 206,017 over 30 years: use it to check your work.

## Answer with it

- The payment first, then the total interest, then the schedule.
- To compare rates, terms or extra payments, change B2, B3 or B4 and give the months and the interest saved. With the workbook in Deepcalc, run_what_if does it and writes nothing.
- This is the loan alone. Taxes, insurance and fees come on top, and a lender may count days another way: say so once. It is a calculation, not financial advice.

## Where to make it

With Deepcalc connected and signed in, create_workbook takes every cell at once (up to 5,000) and answers the workbook's address. Otherwise make an .xlsx with the same formulas. For the payment alone, answer in the chat: no spreadsheet needed.
