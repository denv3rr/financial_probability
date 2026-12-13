# Time Value of Money

Rates and the count of periods use the same clock. A monthly rate is paired with a count of months. An annual effective rate is paired with a count of years. Cash inflows are positive. Cash outflows are negative.

`numpy` implements the powers and sums directly. `numpy_financial` implements NPV and IRR for a cash-flow array whose first entry is time 0. The sign convention for that array is in the NPV section below.

Portfolio expected return, beta, CAPM, and the Sharpe ratio are defined in `docs/03_portfolio_theory.md`. Beta there is the slope on the market.

---

## 1. Holding-period return

$$
R = \frac{P_1 - P_0 + D}{P_0}
$$

\(P_0\) is the starting price, \(P_1\) is the ending price, and \(D\) is cash distributed during the holding period. The log return over the same period is \(\ln(1+R) = \ln(P_1 / P_0)\) when \(D = 0\). Log returns add across time. Simple returns compound by multiplying \(1+R\).

---

## 2. Lump-sum future value and present value

For a periodic effective rate \(r\) and \(n\) periods,

$$
\mathrm{FV} = \mathrm{PV}\,(1+r)^{n}, \quad \mathrm{PV} = \frac{\mathrm{FV}}{(1+r)^{n}}
$$

If the quoted annual rate \(r\) is compounded \(k\) times a year for \(t\) years,

$$
\mathrm{FV} = \mathrm{PV}\left(1 + \frac{r}{k}\right)^{kt}
$$

The effective annual rate is the one-year growth of one unit:

$$
\mathrm{EAR} = \left(1 + \frac{r}{k}\right)^{k} - 1
$$

Continuous compounding at continuous rate \(r_c\) is

$$
\mathrm{FV} = \mathrm{PV}\,e^{r_c t}
$$

Example. \( \$1{,}000 \) for 5 years at \(6\%\):

| Compounding | Future value |
| --- | ---: |
| Annual, effective \(6\%\) | \$1,338.23 |
| Monthly, nominal \(6\%\) | \$1,348.85 |
| Continuous, continuous rate \(6\%\) | \$1,349.86 |

The monthly nominal rate is \(0.06/12\). The EAR of that monthly quote is \((1 + 0.06/12)^{12} - 1 = 6.17\%\).

---

## 3. CAGR and the average return

Compound annual growth from a starting value to an ending value, with no external cash added or removed, is

$$
\mathrm{CAGR} = \left(\frac{\text{Ending}}{\text{Beginning}}\right)^{1/n} - 1
$$

Example. \$10,000 growing to \$25,000 in 8 years has CAGR \(12.14\%\).

CAGR is a geometric rate. The arithmetic mean of a series of simple returns is larger. For the lognormal model in the Monte Carlo note, a \(7\%\) expected simple return and \(15\%\) log volatility has a median compound rate of about \(5.80\%\) a year. CAGR is the wrong growth rate for an account that received deposits. Deposits change the ending balance without being investment return.

---

## 4. Fisher equation

The exact link between a nominal rate, a real rate, and an inflation rate \(i\) over the same period is

$$
1 + r_{\text{nom}} = (1 + r_{\text{real}})(1 + i)
$$

Example. A nominal rate of \(8\%\) and inflation of \(3\%\) give

$$
r_{\text{real}} = \frac{1.08}{1.03} - 1 = 4.85\%
$$

The sum of that real rate and \(3\%\) inflation is \(7.85\%\). The remaining \(0.15\) percentage point is the cross term \(0.0485 \times 0.03\).

---

## 5. Annuities, perpetuities, and loan payments

An ordinary annuity pays \(C\) at the end of each of \(n\) periods. With periodic rate \(r > 0\),

$$
\mathrm{PV} = C\,\frac{1 - (1+r)^{-n}}{r}, \quad \mathrm{FV} = C\,\frac{(1+r)^{n} - 1}{r}
$$

At \(r = 0\), both values equal \(C \times n\). The formulas above divide by \(r\), so use that limit directly when the rate is zero.

An annuity due pays at the beginning of each period. Multiply the ordinary PV and the ordinary FV by \(1+r\).

Example. \$1,000 a year for 10 years at \(5\%\):

- Ordinary present value: \$7,721.73
- Ordinary future value: \$12,577.89
- Annuity-due present value: \$8,107.82

A growing ordinary annuity, with the first payment \(C\) one period from now and payment growth \(g\), has

$$
\mathrm{PV} = C\,\frac{1 - \left(\frac{1+g}{1+r}\right)^{n}}{r - g}, \quad r \ne g
$$

Example. \(C = \$1{,}000\), \(r = 5\%\), \(g = 2\%\), \(n = 10\): present value \$8,388.11.

A level perpetuity, first payment one period from now, is the \(n \to \infty\) annuity when \(r > 0\):

$$
\mathrm{PV} = \frac{C}{r}
$$

A growing perpetuity needs \(r > g\), or the infinite sum does not settle:

$$
\mathrm{PV} = \frac{C}{r - g}
$$

Example. \$1,000 a year forever at \(5\%\) is worth \$20,000 today. The same \$1,000 growing at \(2\%\), discounted at \(7\%\), is worth \$1,000 / (0.07 - 0.02) = \$20,000 as well.

The fully amortizing end-of-period payment on a loan of principal \(L\) is

$$
\mathrm{PMT} = L\,\frac{r(1+r)^{n}}{(1+r)^{n} - 1}
$$

Example. \$10,000 at \(5\%\) for 10 years requires an annual payment of \$1,295.05.

---

## 6. Net present value

Discount every signed cash flow, including time 0:

$$
\mathrm{NPV} = \sum_{t=0}^{n} \frac{\mathrm{CF}_t}{(1+r)^{t}}
$$

\(\mathrm{CF}_0\) is the initial outlay and is negative for a purchase. An equivalent form writes the outlay as a positive amount \(I_0 = -\mathrm{CF}_0\) and subtracts it once:

$$
\mathrm{NPV} = \sum_{t=1}^{n} \frac{C_t}{(1+r)^{t}} - I_0, \quad I_0 > 0
$$

Use one form. Subtracting an outlay that is already negative counts the investment twice and flips the decision.

Example. Pay \$1,000 today and receive \$600 in one year and \$600 in two years. The discount rate is \(10\%\).

$$
\mathrm{NPV} = -1000 + \frac{600}{1.10} + \frac{600}{1.10^{2}} = \$41.32
$$

The project is acceptable at \(10\%\) because NPV is positive. Treating the stored cash flow \(-1000\) as something to subtract again produces \$2,041.32, which is the same inflows discounted and then added to the investment instead of netted against it.

`numpy_financial.npv(rate, cashflows)` uses the sum from time 0. `cashflows[0]` is \(\mathrm{CF}_0\). Pass \(-1000, 600, 600\). Do not subtract 1000 again.

---

## 7. Internal rate of return

The IRR is a discount rate that sets NPV to zero:

$$
\sum_{t=0}^{n} \frac{\mathrm{CF}_t}{(1+\mathrm{IRR})^{t}} = 0
$$

There is no general closed form. Solvers such as Newton-Raphson, or `numpy_financial.irr`, search for a root. More than one sign change in the cash-flow series can produce more than one positive rate that sets NPV to zero. A solver can also fail to converge.

IRR is a compound rate on the unrecovered balance, which means interim cash flows are assumed to earn the IRR itself. CAGR is the special case of one outflow followed later by one inflow.

For the example above, the IRR is \(13.07\%\). NPV at \(10\%\) is positive, and the rate that drives NPV to zero is higher than \(10\%\), which agrees with that result.

A modified IRR states the reinvestment rate explicitly. Compound positive cash flows forward to time \(n\) at reinvestment rate \(r_{\text{re}}\). Discount the absolute value of negative cash flows back to time 0 at finance rate \(r_{\text{fin}}\).

$$
\mathrm{MIRR} = \left(\frac{\mathrm{FV}_{\text{in}}}{\mathrm{PV}_{\text{out}}}\right)^{1/n} - 1
$$

Here \(n\) is the number of periods from the first cash flow to the last. Spreadsheet `MIRR` uses that same period count, which is one less than the number of cells in the cash-flow array.

Using \(10\%\) for both the finance rate and the reinvestment rate on \(-1000, 600, 600\):

- \(\mathrm{PV}_{\text{out}} = 1000\)
- \(\mathrm{FV}_{\text{in}} = 600(1.10) + 600 = 1260\)
- \(\mathrm{MIRR} = (1.26)^{1/2} - 1 = 12.25\%\)

The MIRR is below the IRR because interim receipts are reinvested at \(10\%\), not at \(13.07\%\).
