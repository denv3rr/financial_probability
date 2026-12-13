# Financial Probability

A reference for the probability, discounting, and portfolio formulas used in valuation, risk, and simulation. Each formula below names its symbols and the condition required to use it. The linked notes contain the algebra and the worked figures.

The same formulas are set in MathJax in [`notebooks/formula_explorer.ipynb`](notebooks/formula_explorer.ipynb), which also runs the numeric checks. Printable copies are in [`cheatsheets/`](cheatsheets/).

## Contents

- [Conventions](#conventions)
- [Repository](#repository)
- [Getting started](#getting-started)
- [Probability](#probability)
- [Time value of money](#time-value-of-money)
- [Portfolio theory](#portfolio-theory)
- [Monte Carlo simulation](#monte-carlo-simulation)
- [Further material](#further-material)

## Conventions

Rates are decimals unless a sentence says percent. A rate and the number of periods beside it use the same clock: an annual effective rate with a count of years, or a monthly rate with a count of months.

Cash inflows are positive and cash outflows are negative. In the present-value formulas that subtract a positive outlay, that outlay is entered once, as a positive number.

Images are rendered as SVG by [Codecogs](https://latex.codecogs.com/). Multi-letter names such as FV, NPV, and Cov are set in roman type so each name is one symbol.

## Repository

| Path | Contents |
| --- | --- |
| [`docs/`](docs/) | Definitions, conditions, and worked examples |
| [`cheatsheets/`](cheatsheets/) | Printable summary and flashcards |
| [`notebooks/`](notebooks/) | MathJax reference and numeric checks |
| [`scripts/`](scripts/) | The Monte Carlo example |
| [`resources/`](resources/) | Glossary, books, and links |

## Getting started

```bash
git clone https://github.com/denv3rr/financial_probability.git
cd financial_probability
pip install -r requirements.txt
python scripts/monte_carlo_simulation.py
```

The script simulates 10,000 paths of 30 years from a \$10,000 starting value, with a 7% expected simple return, 15% log volatility, and seed 42. Set `SHOW_PLOT=0` to print the summary without opening a chart.

The notebook needs Jupyter as well:

```bash
pip install notebook
jupyter notebook notebooks/formula_explorer.ipynb
```

## Probability

Full notes: [`docs/01_probability_basics.md`](docs/01_probability_basics.md).

### Probability of an event

![Classical probability](<https://latex.codecogs.com/svg.image?\dpi{150}&space;P(A)=\frac{n(A)}{n(S)}>)

\(n(A)\) is the number of outcomes in \(A\), and \(n(S)\) is the number of outcomes in the sample space. The ratio is the probability only when every outcome is equally likely, as with one face of a fair six-sided die, where the probability is \(1/6\).

When outcomes are not equally likely, add the probabilities of the outcomes that make up \(A\). A return threshold is that second case. Any probability also satisfies \(P(A) \ge 0\), \(P(S) = 1\), and additivity over events that cannot happen together.

### Complement and addition

![Complement](<https://latex.codecogs.com/svg.image?\dpi{150}&space;P(A^{c})=1-P(A)>)

\(A^{c}\) is the event that \(A\) does not occur.

![Addition rule](<https://latex.codecogs.com/svg.image?\dpi{150}&space;P(A\cup&space;B)=P(A)+P(B)-P(A\cap&space;B)>)

The intersection is removed so an outcome that sits in both events is counted once. If the two events cannot occur together, the intersection is zero and the probabilities add.

### Conditional probability, independence, and Bayes' theorem

![Conditional probability](<https://latex.codecogs.com/svg.image?\dpi{150}&space;P(A\mid&space;B)=\frac{P(A\cap&space;B)}{P(B)}>)

\(P(A \mid B)\) is the probability of \(A\) given that \(B\) has occurred. The denominator has to be positive.

![Independence](<https://latex.codecogs.com/svg.image?\dpi{150}&space;P(A\cap&space;B)=P(A)\,P(B)>)

The product is the joint probability when \(A\) and \(B\) are independent, which means \(P(A \mid B) = P(A)\). In every other case use \(P(A \cap B) = P(A \mid B)\,P(B)\).

Independence implies zero correlation when the variances exist. Zero correlation implies independence for jointly normal variables, and it does not imply independence in general. Returns can be weakly related near their averages and still fall together in a crash.

![Bayes' theorem](<https://latex.codecogs.com/svg.image?\dpi{150}&space;P(A\mid&space;B)=\frac{P(B\mid&space;A)\,P(A)}{P(B)}>)

\(P(A)\) is the probability before \(B\) is observed. \(P(A \mid B)\) is the probability after. When \(A\) is one piece of a partition, \(P(B)\) is the sum of \(P(B \mid A_i)P(A_i)\) across that partition.

### Expectation, variance, and correlation

![Expected value](<https://latex.codecogs.com/svg.image?\dpi{150}&space;E(X)=\sum_{x}&space;x\,P(x)>)

The sum runs over every value \(x\) that \(X\) can take. For a continuous variable the sum becomes an integral against the density. Expectation is linear whether or not the variables move together:

\[
E(aX + bY) = a\,E(X) + b\,E(Y)
\]

A portfolio's expected return is this statement applied to weighted asset returns. Variance does not add in the same way.

![Variance](<https://latex.codecogs.com/svg.image?\dpi{150}&space;\mathrm{Var}(X)=\sum_{x}(x-E(X))^{2}P(x)>)

The standard deviation \(\sigma\) is the square root of variance, in the same units as \(X\). When \(X\) is a return, \(\sigma\) is the volatility of that return. Scaling a variable by \(a\) multiplies its variance by \(a^{2}\). The variance of a sum is

\[
\mathrm{Var}(X+Y) = \mathrm{Var}(X) + \mathrm{Var}(Y) + 2\,\mathrm{Cov}(X,Y)
\]

![Sample variance](<https://latex.codecogs.com/svg.image?\dpi{150}&space;s^{2}=\frac{1}{n-1}\sum_{i=1}^{n}(x_{i}-\bar{x})^{2}>)

This is the variance estimator for a historical sample of \(n\) observations. The population formula divides by \(n\) instead of \(n-1\). On a return history, dividing by \(n\) understates volatility and overstates a Sharpe ratio. Spreadsheet `STDEV.S` uses \(n-1\). `STDEV.P` uses \(n\).

On the three returns \(0.10\), \(0.02\), and \(-0.04\), the sample mean is \(0.0267\). Dividing by \(n\) gives a standard deviation of \(5.73\%\). Dividing by \(n-1\) gives \(7.02\%\).

![Covariance](<https://latex.codecogs.com/svg.image?\dpi{150}&space;\mathrm{Cov}(X,Y)=\sum_{x}\sum_{y}(x-E(X))(y-E(Y))\,P(x,y)>)

The same quantity is \(E(XY) - E(X)E(Y)\). For a historical sample, use the \(n-1\) divisor, matching the sample variance. Covariance keeps the units of \(X\) times the units of \(Y\), so its size is hard to compare across pairs. Correlation removes the scale.

![Correlation](<https://latex.codecogs.com/svg.image?\dpi{150}&space;\rho_{X,Y}=\frac{\mathrm{Cov}(X,Y)}{\sigma_{X}\sigma_{Y}}>)

Correlation lies between \(-1\) and \(1\) when both standard deviations are positive. It is undefined if either standard deviation is zero. A value of \(1\) means perfect linear co-movement. A value of \(0\) means no linear co-movement, which is the weaker condition described under independence.

## Time value of money

Full notes: [`docs/02_financial_math_formulas.md`](docs/02_financial_math_formulas.md).

### Holding-period return

![Holding-period return](<https://latex.codecogs.com/svg.image?\dpi{150}&space;R=\frac{P_{1}-P_{0}+D}{P_{0}}>)

\(P_0\) is the starting price, \(P_1\) is the ending price, and \(D\) is cash distributed during the holding period. With no distribution, the log return over the same period is \(\ln(1+R) = \ln(P_1/P_0)\). Log returns add across time. Simple returns compound by multiplying the gross returns \(1+R\).

### Lump-sum future and present value

![Future value](<https://latex.codecogs.com/svg.image?\dpi{150}&space;\mathrm{FV}=\mathrm{PV}\,(1+r)^{n}>)

![Present value](<https://latex.codecogs.com/svg.image?\dpi{150}&space;\mathrm{PV}=\frac{\mathrm{FV}}{(1+r)^{n}}>)

\(r\) is the effective rate per period and \(n\) is the number of those periods. A monthly rate has to be paired with a count of months. Using an annual rate with a monthly count compounds the wrong number of times.

If a quoted annual rate \(r\) compounds \(k\) times a year for \(t\) years, the periodic rate is \(r/k\) and the number of periods is \(kt\):

![Compounding frequency](<https://latex.codecogs.com/svg.image?\dpi{150}&space;\mathrm{FV}=\mathrm{PV}\left(1+\frac{r}{k}\right)^{kt}>)

The effective annual rate is the growth of one unit over one year under that schedule:

![Effective annual rate](<https://latex.codecogs.com/svg.image?\dpi{150}&space;\mathrm{EAR}=\left(1+\frac{r}{k}\right)^{k}-1>)

Continuous compounding at continuous rate \(r_c\) replaces the power with an exponential:

![Continuous compounding](<https://latex.codecogs.com/svg.image?\dpi{150}&space;\mathrm{FV}=\mathrm{PV}\,e^{r_{c}&space;t}>)

Annual, monthly, and continuous compounding are different quotes for a stated 6%. One thousand dollars for five years at 6% grows to \$1,338.23 with annual compounding, \$1,348.85 with monthly compounding, and \$1,349.86 when 6% is the continuous rate. The monthly quote has an effective annual rate of 6.17%.

### Compound growth and the average return

![CAGR](<https://latex.codecogs.com/svg.image?\dpi{150}&space;\mathrm{CAGR}=\left(\frac{\mathrm{Ending}}{\mathrm{Beginning}}\right)^{1/n}-1>)

CAGR is the constant annual rate that carries a beginning value to an ending value over \(n\) years when nothing is added or removed. Ten thousand dollars growing to \$25,000 in eight years has a CAGR of 12.14%.

It is a geometric rate. The arithmetic mean of the yearly simple returns is a different number, and it is larger when the returns vary. Deposits break the formula: money added to the account raises the ending balance without being investment return, so the ratio of ending value to beginning value is then an account growth rate.

### Fisher equation

![Fisher equation](<https://latex.codecogs.com/svg.image?\dpi{150}&space;1+r_{\mathrm{nom}}=(1+r_{\mathrm{real}})(1+i)>)

\(r_{\text{nom}}\) is the nominal rate, \(r_{\text{real}}\) is the real rate, and \(i\) is the inflation rate, all over the same period. A nominal rate of 8% and inflation of 3% imply a real rate of \(1.08/1.03 - 1 = 4.85\%\). Adding 3% to 4.85% produces 7.85%. The remaining 0.15 percentage point is the cross term \(0.0485 \times 0.03\).

### Annuities and perpetuities

![Annuity present value](<https://latex.codecogs.com/svg.image?\dpi{150}&space;\mathrm{PV}=C\frac{1-(1+r)^{-n}}{r}>)

This is an ordinary annuity: a payment \(C\) at the end of each of \(n\) periods, with periodic rate \(r > 0\). At a zero rate the present value is \(C \times n\), because the displayed formula divides by \(r\). An annuity due pays at the beginning of each period, and its present value and future value are the ordinary values multiplied by \(1+r\).

One thousand dollars a year for ten years at 5% has an ordinary present value of \$7,721.73 and an ordinary future value of \$12,577.89. The future-value formula, the growing annuity, and the loan payment are in the time-value notes.

![Growing perpetuity](<https://latex.codecogs.com/svg.image?\dpi{150}&space;\mathrm{PV}=\frac{C}{r-g}>)

\(C\) is the first payment, received one period from now, and \(g\) is the constant growth rate of each later payment. The infinite sum settles when \(r > g\). Setting \(g = 0\) gives the level perpetuity \(C/r\). One thousand dollars a year forever at 5% is worth \$20,000 today.

### Net present value

![Net present value](<https://latex.codecogs.com/svg.image?\dpi{150}&space;\mathrm{NPV}=\sum_{t=0}^{n}\frac{\mathrm{CF}_{t}}{(1+r)^{t}}>)

Every signed cash flow is discounted, including time 0. \(\mathrm{CF}_0\) is the initial outlay and is negative for a purchase. `numpy_financial.npv(rate, values)` implements this sum. `values[0]` is the time-0 cash flow.

The same result can be written by moving the outlay outside the sum, provided the outlay \(I_0\) is entered as a positive amount and subtracted once:

![Net present value, positive outlay](<https://latex.codecogs.com/svg.image?\dpi{150}&space;\mathrm{NPV}=\sum_{t=1}^{n}\frac{C_{t}}{(1+r)^{t}}-I_{0}>)

Use one of the two forms. Pay \$1,000 today, receive \$600 in one year and \$600 in two years, and discount at 10%:

\[
\mathrm{NPV} = -1000 + \frac{600}{1.10} + \frac{600}{1.10^{2}} = \$41.32
\]

The project covers a 10% cost of capital, because the net value is positive. Storing the outlay as \(-1000\) and then subtracting that stored value again produces \$2,041.32, which adds the investment to the discounted receipts.

### Internal rate of return

![Internal rate of return](<https://latex.codecogs.com/svg.image?\dpi{150}&space;\sum_{t=0}^{n}\frac{\mathrm{CF}_{t}}{(1+\mathrm{IRR})^{t}}=0>)

The IRR is a rate that sets the net present value to zero. There is no general closed form, so a solver searches for the root. The cash flows in the example have an IRR of 13.07%, which sits above the 10% discount rate at which NPV was positive.

More than one change of sign in the cash-flow series can produce more than one positive rate that solves the equation. The IRR also treats interim receipts as if they were reinvested at the IRR itself. A modified IRR states the reinvestment rate separately. On this example, financing and reinvesting at 10% gives a modified IRR of 12.25%. The construction is in the time-value notes.

## Portfolio theory

Full notes: [`docs/03_portfolio_theory.md`](docs/03_portfolio_theory.md).

Every return in one calculation has to share a horizon. A daily mean belongs with a daily standard deviation, and an annual mean belongs with an annual standard deviation.

### Expected return and variance

![Expected portfolio return](<https://latex.codecogs.com/svg.image?\dpi{150}&space;E(R_{p})=\sum_{i}&space;w_{i}&space;E(R_{i})>)

\(w_i\) is the weight of asset \(i\). A fully invested portfolio has weights that sum to 1. Cash is one of the assets when part of the account is uninvested and the weights are still required to sum to 1. A negative weight is a short position. The sum is linear even when the asset returns are correlated. Weights of 0.60 and 0.40 on expected returns of 8% and 12% give an expected portfolio return of 9.6%.

![Portfolio variance](<https://latex.codecogs.com/svg.image?\dpi{150}&space;\sigma_{p}^{2}=\sum_{i}\sum_{j}&space;w_{i}&space;w_{j}\,\mathrm{Cov}(R_{i},R_{j})>)

\(\mathrm{Cov}(R_i, R_j)\) is \(\sigma_i^{2}\) on the diagonal. The double sum visits each off-diagonal pair twice, once as \((i,j)\) and once as \((j,i)\), so that form has no extra factor of 2. The factor of 2 appears only when each unordered pair is visited once:

\[
\sigma_p^{2} = \sum_i w_i^{2}\sigma_i^{2} + 2\sum_{i<j} w_i w_j\,\mathrm{Cov}(R_i, R_j)
\]

For two assets the covariance can be written as correlation times the two volatilities:

![Two-asset variance](<https://latex.codecogs.com/svg.image?\dpi{150}&space;\sigma_{p}^{2}=w_{a}^{2}\sigma_{a}^{2}+w_{b}^{2}\sigma_{b}^{2}+2&space;w_{a}&space;w_{b}\rho_{ab}\sigma_{a}\sigma_{b}>)

Weights 0.60 and 0.40, volatilities 15% and 20%, and correlation 0.25 give covariance \(0.0075\), variance \(0.0181\), and portfolio volatility \(13.45\%\). Both the double sum and the two-asset expression produce \(0.0181\). Putting a second factor of 2 on the double sum would overstate it.

Portfolio volatility is the square root of that variance. With equal weights, a common volatility \(\sigma\), and a common correlation \(\rho\), volatility falls toward \(\sigma\sqrt{\rho}\) as the number of positions grows, and the shared part remains. The minimum-variance weight and that limit are derived in the portfolio notes.

### Risk-adjusted return

![Sharpe ratio](<https://latex.codecogs.com/svg.image?\dpi{150}&space;\mathrm{Sharpe}=\frac{E(R_{p})-R_{f}}{\sigma_{p}}>)

The numerator is expected return minus the risk-free rate over the same horizon as \(\sigma_p\). An expected return of 9%, a risk-free rate of 2%, and volatility of 15% give a ratio of 0.47.

The historical ratio uses the sample mean of excess return and the sample standard deviation with divisor \(n-1\). When the risk-free rate changes inside the sample, subtract it in each period and take the standard deviation of those excess returns. A constant risk-free rate makes the two standard deviations equal.

From \(k\) periods in a year, if excess returns are independent and identically distributed across periods, the annual ratio is approximately the period ratio times \(\sqrt{k}\). The standard deviation scales with \(\sqrt{k}\). Multiplying it by \(k\) makes the ratio too small.

The Treynor ratio uses beta in the denominator. The Sortino ratio uses downside deviation relative to a chosen hurdle. The information ratio uses active return against a benchmark, divided by tracking error. Those three definitions are in the portfolio notes.

### CAPM, beta, and alpha

![CAPM](<https://latex.codecogs.com/svg.image?\dpi{150}&space;E(R_{i})=R_{f}+\beta_{i}\bigl(E(R_{m})-R_{f}\bigr)>)

The capital asset pricing model assigns the expected excess return in proportion to beta. \(R_f\) and \(E(R_m)\) use the same horizon as the asset return. A risk-free rate of 2%, a beta of 1.2, and an expected market return of 8% give an expected asset return of 9.2%. The model is a statement about the expected return. A realized return still has a residual.

![Beta](<https://latex.codecogs.com/svg.image?\dpi{150}&space;\beta_{i}=\frac{\mathrm{Cov}(R_{i},R_{m})}{\mathrm{Var}(R_{m})}=\rho_{i,m}\frac{\sigma_{i}}{\sigma_{m}}>)

Beta is the slope of the asset on the market. The second expression is correlation times the asset's volatility relative to market volatility. An asset with volatility 20%, market volatility 16%, and correlation 0.50 has beta \(0.50 \times 0.20/0.16 = 0.625\). Its volatility remains 20%. A portfolio beta is the weighted average of the asset betas.

In the excess-return regression, that slope is the coefficient on the market excess return when the risk-free rate is constant over the sample, because subtracting a constant does not change covariance or variance. The split of variance into \(\beta_i^{2}\sigma_m^{2}\) and a residual variance is in the portfolio notes.

![Jensen's alpha](<https://latex.codecogs.com/svg.image?\dpi{150}&space;\alpha_{i}=E(R_{i})-\bigl[R_{f}+\beta_{i}\bigl(E(R_{m})-R_{f}\bigr)\bigr]>)

Alpha is the average, or expected, return minus the return from the CAPM line. The model says the expected alpha is zero. If the asset in the example averages 11%, its alpha is \(11\% - 9.2\% = 1.8\%\).

## Monte Carlo simulation

Full notes: [`docs/04_monte_carlo_and_simulations.md`](docs/04_monte_carlo_and_simulations.md). Implementation: [`scripts/monte_carlo_simulation.py`](scripts/monte_carlo_simulation.py).

The simulation repeats a random draw and summarizes the distribution of terminal wealth. A single path is one draw from that distribution, not a forecast of the path that will occur.

![Terminal value](<https://latex.codecogs.com/svg.image?\dpi{150}&space;V_{n}=V_{0}\prod_{t=1}^{n}(1+R_{t})>)

With no cash added or withdrawn, terminal value is the starting value times the product of gross returns. Cash \(C\) added at the end of each year, after that year's return, follows \(V_t = V_{t-1}(1+R_t) + C\). The documented example uses \(C = 0\). A nonzero contribution is the savings case, and the ratio of ending value to starting value is then account growth, not the investment's compound return.

![Lognormal gross return](<https://latex.codecogs.com/svg.image?\dpi{150}&space;1+R_{t}=\exp\left(\ln(1+m)-\frac{1}{2}\sigma^{2}+\sigma&space;Z_{t}\right)>)

\(Z_t\) is a standard normal draw, \(m\) is the expected simple return, and \(\sigma\) is the volatility of the log gross return. The term \(-\sigma^{2}/2\) makes \(E[1+R_t] = 1+m\). Every gross return is positive, so a long-only balance cannot pass through zero.

Drawing the simple return from a normal distribution does not have that floor. At the example inputs the probability of a return at or below \(-100\%\) is about \(5 \times 10^{-13}\). At 40% volatility and the same 7% mean, that probability is about 0.37% each year, and those paths then compound through a negative balance.

The example uses \(m = 0.07\), \(\sigma = 0.15\), a starting value of \$10,000, a horizon of 30 years, 10,000 paths, and seed 42. Independence of the yearly gross returns gives an expected terminal value of

\[
10000 \times (1.07)^{30} = \$76{,}122.55
\]

The median path compounds at the median gross return and ends at \$54,317, which is a compound rate of 5.80% a year. The expected simple return is still 7%. The gap is volatility drag: a minority of very large outcomes pulls the mean above the median. For a planning question, the median and the lower percentiles describe the center and the bad tail. The mean describes the probability-weighted average, including those large outcomes.

One run at seed 42 printed a simulated mean of \$76,113, a simulated median of \$54,200, a 10th percentile of \$19,282, and a 1.9% share of paths ending below the starting value. None ended at or below zero. A different seed moves the sample figures and leaves the model figures in place. At 1,000 paths, the standard error of a true 5% tail frequency is about 0.7 percentage points. At 10,000 paths it is about 0.2 percentage points. The counting argument is in the simulation note.

## Further material

The glossary, the book list, and the external references are in [`resources/`](resources/).

Corrections and additional worked examples are welcome as a pull request or a discussion. A new formula should state its symbols, the horizon, and the sign convention for cash flows.
