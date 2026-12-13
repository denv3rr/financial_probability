# Financial Probability

Probability and financial formulas for practical applications in finance, wealth advisory, risk management, and quantitative work.

Worked numbers, sign conventions, and the longer definitions live in [`docs/`](docs/). This page is the formula sheet. The notebook is the same sheet with MathJax, plus a few checks you can run.

<br>

---

## Quick view

[Jump to formulas](#formulas)

or

[Open the math-rendered notebook](notebooks/formula_explorer.ipynb)

<br>

---

## Contributions welcome

Add an equation, a worked example, or a script through a pull request or a discussion.

<br>

---

## Folder contents

- [`docs/`](docs/) – definitions, conventions, and worked examples
- [`cheatsheets/`](cheatsheets/) – printable formula summary and flashcards
- [`notebooks/`](notebooks/) – the MathJax formula sheet and numeric checks
- [`scripts/`](scripts/) – the Monte Carlo example
- [`resources/`](resources/) – books, links, and a glossary

---

## Key topics

- Probability rules, expectation, and sample versus population variance
- Time value of money: compounding, annuities, NPV, and IRR
- Portfolio variance, beta, CAPM, and risk-adjusted ratios
- Lognormal Monte Carlo paths

---

## Getting started

```bash
git clone https://github.com/denv3rr/financial_probability.git
cd financial_probability
pip install -r requirements.txt
python scripts/monte_carlo_simulation.py
```

The script uses 10,000 paths, a fixed seed, and a lognormal yearly return. `SHOW_PLOT=0` prints the summary without opening a window.

For the notebook:

```bash
pip install notebook
jupyter notebook notebooks/formula_explorer.ipynb
```

---

## Use cases

| Role | Application |
| --- | --- |
| Financial advisory | Compare risk and return, and project a balance with future value, present value, and annuities |
| Investment analysis | Compute expected return, beta, alpha, and a Sharpe ratio on one horizon |
| Risk management | Read downside frequencies from a Monte Carlo distribution |
| Quantitative analysis | Build a covariance matrix and the CAPM regression |

---

## Formulas

Rendered as SVG through [Codecogs](https://latex.codecogs.com/). Multi-letter names are upright, so FV is one quantity rather than \(F \times V\).

Rates are decimals unless a sentence says percent. A rate and its period count use the same clock. Inflows are positive and outflows are negative. The algebra for each line, including the numbers used in the notes, is in the linked doc.

### Probability

Details: [Probability](docs/01_probability_basics.md)

![Classical probability](<https://latex.codecogs.com/svg.image?\dpi{150}&space;P(A)=\frac{n(A)}{n(S)}>)

Equally likely outcomes. In general, add the probabilities of the outcomes in \(A\).

![Complement](<https://latex.codecogs.com/svg.image?\dpi{150}&space;P(A^{c})=1-P(A)>)

![Addition rule](<https://latex.codecogs.com/svg.image?\dpi{150}&space;P(A\cup&space;B)=P(A)+P(B)-P(A\cap&space;B)>)

![Conditional probability](<https://latex.codecogs.com/svg.image?\dpi{150}&space;P(A\mid&space;B)=\frac{P(A\cap&space;B)}{P(B)}>)

![Independence](<https://latex.codecogs.com/svg.image?\dpi{150}&space;P(A\cap&space;B)=P(A)\,P(B)>)

The product is the joint probability when \(A\) and \(B\) are independent. Zero correlation is a weaker statement, except for jointly normal variables.

![Bayes](<https://latex.codecogs.com/svg.image?\dpi{150}&space;P(A\mid&space;B)=\frac{P(B\mid&space;A)\,P(A)}{P(B)}>)

![Expected value](<https://latex.codecogs.com/svg.image?\dpi{150}&space;E(X)=\sum_{x}&space;x\,P(x)>)

Expectation is linear for dependent variables too. That is why a portfolio's expected return is the weighted sum of asset expected returns.

![Variance](<https://latex.codecogs.com/svg.image?\dpi{150}&space;\mathrm{Var}(X)=\sum_{x}(x-E(X))^{2}P(x)>)

The standard deviation \(\sigma\) is the square root of variance. For a return, \(\sigma\) is the volatility.

![Sample variance](<https://latex.codecogs.com/svg.image?\dpi{150}&space;s^{2}=\frac{1}{n-1}\sum_{i=1}^{n}(x_{i}-\bar{x})^{2}>)

Use the \(n-1\) divisor on a historical return sample. Dividing by \(n\) is the population formula and produces a smaller volatility.

![Covariance](<https://latex.codecogs.com/svg.image?\dpi{150}&space;\mathrm{Cov}(X,Y)=\sum_{x}\sum_{y}(x-E(X))(y-E(Y))\,P(x,y)>)

![Correlation](<https://latex.codecogs.com/svg.image?\dpi{150}&space;\rho_{X,Y}=\frac{\mathrm{Cov}(X,Y)}{\sigma_{X}\sigma_{Y}}>)

Correlation is between \(-1\) and \(1\) when both standard deviations are positive.

### Time value of money

Details: [Time value of money](docs/02_financial_math_formulas.md)

![Holding-period return](<https://latex.codecogs.com/svg.image?\dpi{150}&space;R=\frac{P_{1}-P_{0}+D}{P_{0}}>)

\(D\) is cash distributed during the holding period. The log return is \(\ln(1+R)\) when \(D = 0\).

![Future value](<https://latex.codecogs.com/svg.image?\dpi{150}&space;\mathrm{FV}=\mathrm{PV}\,(1+r)^{n}>)

![Present value](<https://latex.codecogs.com/svg.image?\dpi{150}&space;\mathrm{PV}=\frac{\mathrm{FV}}{(1+r)^{n}}>)

\(r\) is the effective rate per period and \(n\) counts those periods.

![Compounding frequency](<https://latex.codecogs.com/svg.image?\dpi{150}&space;\mathrm{FV}=\mathrm{PV}\left(1+\frac{r}{k}\right)^{kt}>)

\(r\) is the nominal annual rate, \(k\) is the number of compounds per year, and \(t\) is the number of years.

![Effective annual rate](<https://latex.codecogs.com/svg.image?\dpi{150}&space;\mathrm{EAR}=\left(1+\frac{r}{k}\right)^{k}-1>)

![Continuous compounding](<https://latex.codecogs.com/svg.image?\dpi{150}&space;\mathrm{FV}=\mathrm{PV}\,e^{r_{c}&space;t}>)

\(r_c\) is the continuous rate.

![CAGR](<https://latex.codecogs.com/svg.image?\dpi{150}&space;\mathrm{CAGR}=\left(\frac{\mathrm{Ending}}{\mathrm{Beginning}}\right)^{1/n}-1>)

This is growth of a balance with no deposits or withdrawals. It is a geometric rate, and it sits below the arithmetic mean when returns vary.

![Fisher equation](<https://latex.codecogs.com/svg.image?\dpi{150}&space;1+r_{\mathrm{nom}}=(1+r_{\mathrm{real}})(1+i)>)

![Annuity present value](<https://latex.codecogs.com/svg.image?\dpi{150}&space;\mathrm{PV}=C\frac{1-(1+r)^{-n}}{r}>)

Ordinary annuity: \(C\) at the end of each period, and \(r > 0\). At a zero rate the present value is \(C \times n\).

![Growing perpetuity](<https://latex.codecogs.com/svg.image?\dpi{150}&space;\mathrm{PV}=\frac{C}{r-g}>)

Requires \(r > g\). The level perpetuity is the case \(g = 0\). The first payment arrives one period from now.

![Net present value](<https://latex.codecogs.com/svg.image?\dpi{150}&space;\mathrm{NPV}=\sum_{t=0}^{n}\frac{\mathrm{CF}_{t}}{(1+r)^{t}}>)

\(\mathrm{CF}_0\) is negative for a purchase. `numpy_financial.npv` uses this sum. Its first array entry is time 0.

![Net present value, positive outlay](<https://latex.codecogs.com/svg.image?\dpi{150}&space;\mathrm{NPV}=\sum_{t=1}^{n}\frac{C_{t}}{(1+r)^{t}}-I_{0}>)

\(I_0\) is the initial outlay entered as a positive amount. Subtract it once. Subtracting a cash flow that is already negative counts the investment twice.

![Internal rate of return](<https://latex.codecogs.com/svg.image?\dpi{150}&space;\sum_{t=0}^{n}\frac{\mathrm{CF}_{t}}{(1+\mathrm{IRR})^{t}}=0>)

Solve for the rate. More than one sign change in the cash flows can produce more than one positive solution.

### Portfolio theory

Details: [Portfolio theory](docs/03_portfolio_theory.md)

![Expected portfolio return](<https://latex.codecogs.com/svg.image?\dpi{150}&space;E(R_{p})=\sum_{i}&space;w_{i}&space;E(R_{i})>)

A fully invested portfolio has weights that sum to 1, with cash included as an asset when some of the account is uninvested.

![Portfolio variance](<https://latex.codecogs.com/svg.image?\dpi{150}&space;\sigma_{p}^{2}=\sum_{i}\sum_{j}&space;w_{i}&space;w_{j}\,\mathrm{Cov}(R_{i},R_{j})>)

The terms with \(i \ne j\) already include each pair twice, as \((i, j)\) and as \((j, i)\). Put the factor of 2 only on a sum that visits each pair once, as in the two-asset line below.

![Two-asset variance](<https://latex.codecogs.com/svg.image?\dpi{150}&space;\sigma_{p}^{2}=w_{a}^{2}\sigma_{a}^{2}+w_{b}^{2}\sigma_{b}^{2}+2&space;w_{a}&space;w_{b}\rho_{ab}\sigma_{a}\sigma_{b}>)

![Sharpe ratio](<https://latex.codecogs.com/svg.image?\dpi{150}&space;\mathrm{Sharpe}=\frac{E(R_{p})-R_{f}}{\sigma_{p}}>)

Excess return over volatility, on one horizon. The historical version uses the sample mean and the \(n-1\) standard deviation.

![CAPM](<https://latex.codecogs.com/svg.image?\dpi{150}&space;E(R_{i})=R_{f}+\beta_{i}\bigl(E(R_{m})-R_{f}\bigr)>)

An expected-return model. The realized return still has a residual.

![Beta](<https://latex.codecogs.com/svg.image?\dpi{150}&space;\beta_{i}=\frac{\mathrm{Cov}(R_{i},R_{m})}{\mathrm{Var}(R_{m})}=\rho_{i,m}\frac{\sigma_{i}}{\sigma_{m}}>)

Beta is the market slope. The right-hand form is correlation times relative volatility. The asset's own volatility is \(\sigma_i\).

![Jensen's alpha](<https://latex.codecogs.com/svg.image?\dpi{150}&space;\alpha_{i}=E(R_{i})-\bigl[R_{f}+\beta_{i}\bigl(E(R_{m})-R_{f}\bigr)\bigr]>)

CAPM says this expected alpha is zero.

The portfolio notes also cover the Treynor ratio, the Sortino ratio, the information ratio, and one-period value at risk.

### Monte Carlo

Details: [Monte Carlo](docs/04_monte_carlo_and_simulations.md). The script is [`scripts/monte_carlo_simulation.py`](scripts/monte_carlo_simulation.py).

![Terminal value](<https://latex.codecogs.com/svg.image?\dpi{150}&space;V_{n}=V_{0}\prod_{t=1}^{n}(1+R_{t})>)

No deposits or withdrawals. With a year-end contribution \(C\), use \(V_t = V_{t-1}(1+R_t) + C\).

![Lognormal gross return](<https://latex.codecogs.com/svg.image?\dpi{150}&space;1+R_{t}=\exp\left(\ln(1+m)-\frac{1}{2}\sigma^{2}+\sigma&space;Z_{t}\right)>)

\(Z_t\) is standard normal. The drift makes \(E[1+R_t] = 1+m\), and \(1+R_t\) stays positive. The example uses \(m = 0.07\), \(\sigma = 0.15\), \(V_0 = 10000\), \(n = 30\), and 10,000 paths with seed 42. The expected ending value is \(\$76{,}122.55\). The median path ends near \$54,317, a compound rate of about \(5.80\%\) a year.
