# Glossary

Rates in a definition share one time unit. Cash inflows are positive and outflows are negative.

**Alpha (Jensen's)** – Average or expected return minus the CAPM return \(R_f + \beta(E(R_m) - R_f)\). CAPM says the expected alpha is zero.

**Annuity** – A fixed number of equal payments. An ordinary annuity pays at the end of each period. An annuity due pays at the beginning. Multiply the ordinary present value and future value by \(1+r\) to move from ordinary to due.

**Arithmetic mean** – The sum of observations divided by the count. For simple returns it is the input \(m\) in \(E[1+R] = 1+m\). It is larger than the compound growth rate of the median path when returns vary.

**Bayes' theorem** – \(P(A \mid B) = P(B \mid A)P(A) / P(B)\). It updates the probability of \(A\) after \(B\) is observed.

**Beta** – Slope of an asset's return on the market return: \(\mathrm{Cov}(R_i, R_m) / \mathrm{Var}(R_m)\), also \(\rho_{i,m}\sigma_i / \sigma_m\). A portfolio beta is the weighted average of the asset betas. Volatility is \(\sigma_i\), the asset's own standard deviation.

**CAGR** – Compound annual growth rate from a beginning value to an ending value with no external cash added or removed: \((\text{Ending}/\text{Beginning})^{1/n} - 1\).

**CAPM** – Expected-return model \(E(R_i) = R_f + \beta_i(E(R_m) - R_f)\). It prices market risk. Idiosyncratic risk has a zero premium in the model.

**Correlation** – Covariance divided by the product of the two standard deviations. It lies between \(-1\) and \(1\) when both standard deviations are positive. Zero correlation is weaker than independence, except for jointly normal variables, where the two coincide.

**Covariance** – \(E[(X - E X)(Y - E Y)]\), the unscaled measure of how two variables move together. Portfolio variance is the weighted sum of every pairwise covariance.

**Discount rate** – The periodic rate \(r\) used to turn a future cash flow into a present value. In a CAPM valuation it is the expected return from the CAPM.

**Diversification** – Combining exposures whose returns are not perfectly correlated, which lowers portfolio variance below the weighted average of the standalone variances. Shared risk remains. With identical pairwise correlation \(\rho > 0\), volatility approaches \(\sigma\sqrt{\rho}\) as the number of equal positions grows.

**Effective annual rate** – One-year growth implied by a quoted rate \(r\) compounded \(k\) times a year: \((1 + r/k)^{k} - 1\).

**Expected value** – Probability-weighted average of a random variable. For a portfolio it is the weighted sum of the asset expected returns, whether or not those returns are correlated.

**Future value** – Value of a present amount, or of a series of payments, after compounding for a stated number of periods.

**Geometric mean** – The compound rate across periods. For a price path with no external cash, it is the CAGR. For the lognormal model used in the simulation, the median year's gross return is \(\exp(\ln(1+m) - \sigma^{2}/2)\).

**Idiosyncratic risk** – The residual variance \(\sigma_{\varepsilon}^{2}\) in \(R_i - R_f = \alpha + \beta(R_m - R_f) + \varepsilon\) after the market term is removed. It is the piece a diversified portfolio can shrink.

**Information ratio** – Mean active return versus a benchmark, divided by the standard deviation of that active return. The denominator is tracking error.

**Internal rate of return** – A discount rate that sets the NPV of a signed cash-flow series to zero. More than one sign change can produce more than one positive solution. Interim cash flows are assumed to earn the IRR.

**Lognormal** – A positive random variable whose logarithm is normal. The simulation uses a lognormal gross return \(1+R\), so wealth on a long-only path stays positive.

**Modified IRR** – A compound rate that discounts outflows at a finance rate and compounds inflows to the horizon at a stated reinvestment rate, then solves \((\mathrm{FV}_{\text{in}} / \mathrm{PV}_{\text{out}})^{1/n} - 1\).

**Monte Carlo** – Repeated random sampling used to estimate a distribution of results, including means, percentiles, and shortfall frequencies.

**Net present value** – Sum of signed cash flows discounted to time 0, \(\sum_t \mathrm{CF}_t / (1+r)^t\), with the initial outlay negative. Subtracting a positive outlay \(I_0\) from the present value of the later inflows is the same calculation. Doing both counts the outlay twice.

**Perpetuity** – A payment that continues forever. The present value of a level payment \(C\) starting in one period is \(C/r\). If the payment grows at \(g\) and \(r > g\), the present value is \(C/(r-g)\).

**Present value** – Today's value of a future cash flow or payment stream at a stated discount rate.

**Risk-free rate** – The certain return \(R_f\) over the horizon of the model. It is the benchmark inside the Sharpe ratio, the Treynor ratio, and the CAPM.

**Sample standard deviation** – Square root of \(\sum (x_i - \bar{x})^{2} / (n-1)\) for a historical sample. Ex-post Sharpe ratios in these notes use this divisor. Dividing by \(n\) is the population formula and produces a smaller number.

**Sharpe ratio** – Excess return over the risk-free rate, divided by the standard deviation of portfolio return over the same horizon. The ex-post version uses the sample mean and the sample standard deviation.

**Sortino ratio** – Excess return over a minimum acceptable return, divided by downside deviation. Downside deviation here is the square root of the average squared shortfall, with a zero entered for every period that met the hurdle, and the average taken over all \(n\) periods.

**Standard deviation** – Square root of variance, in the same units as the random variable. For a return, this number is the volatility.

**Systematic risk** – The part of return variance associated with the market, \(\beta^{2}\sigma_m^{2}\), in the single-factor regression. CAPM assigns the expected premium to this part.

**Tracking error** – Standard deviation of \(R_p - R_b\), the gap between portfolio and benchmark returns.

**Treynor ratio** – Excess return over the risk-free rate, divided by portfolio beta.

**Value at Risk** – A loss threshold at a chosen probability. For a one-period normal return the \(5\%\) loss on value \(V\) is \(-V(\mu + z_{0.05}\sigma)\), with \(z_{0.05} \approx -1.645\). In the simulation, the same idea is a low percentile of terminal wealth.

**Variance** – Expected squared distance from the mean. Portfolio variance is \(\mathbf{w}^{\top}\Sigma\mathbf{w}\).

**Volatility** – Standard deviation of return. In the simulation it is \(\sigma\) in the log gross return \(\ln(1+m) - \sigma^{2}/2 + \sigma Z\).
