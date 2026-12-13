# Portfolio Theory

These formulas turn asset returns into a portfolio return, a portfolio risk, and a comparison with a risk-free alternative. `numpy` handles the weighted sums and the covariance matrix. Optimizers such as `PyPortfolioOpt` and `cvxpy` search for weights. The definitions below are the ones those libraries are implementing.

Returns in a single calculation share one horizon. A daily mean paired with an annual standard deviation is not a Sharpe ratio.

---

## 1. Expected portfolio return

$$
E(R_p) = \sum_{i} w_i\,E(R_i)
$$

\(w_i\) is the portfolio weight of asset \(i\). A fully invested portfolio has \(\sum_i w_i = 1\). Cash is included as an asset when that constraint is imposed and part of the account is uninvested. A negative weight is a short position. Expected return stays linear when the asset returns are correlated. That is linearity of expectation, not a diversification result.

Example. Weights \(0.60\) and \(0.40\), expected returns \(8\%\) and \(12\%\):

$$
E(R_p) = 0.60(0.08) + 0.40(0.12) = 9.6\%
$$

---

## 2. Portfolio variance

Let \(\Sigma\) be the covariance matrix of the asset returns, with \(\Sigma_{ij} = \mathrm{Cov}(R_i, R_j)\) and \(\Sigma_{ii} = \sigma_i^{2}\). In matrix form,

$$
\sigma_p^{2} = \mathbf{w}^{\top} \Sigma \mathbf{w} = \sum_{i}\sum_{j} w_i w_j\,\mathrm{Cov}(R_i, R_j)
$$

Splitting the diagonal from the off-diagonal pairs gives

$$
\sigma_p^{2} = \sum_{i} w_i^{2}\sigma_i^{2} + \sum_{i}\sum_{j \ne i} w_i w_j\,\mathrm{Cov}(R_i, R_j)
$$

The double sum over \(j \ne i\) visits each unordered pair twice, once as \((i, j)\) and once as \((j, i)\). There is no extra factor of \(2\) in that form. The factor of \(2\) appears when each pair is visited once:

$$
\sigma_p^{2} = \sum_{i} w_i^{2}\sigma_i^{2} + 2\sum_{i < j} w_i w_j\,\mathrm{Cov}(R_i, R_j)
$$

For two assets, with \(\mathrm{Cov}(R_a, R_b) = \rho_{ab}\sigma_a\sigma_b\),

$$
\sigma_p^{2} = w_a^{2}\sigma_a^{2} + w_b^{2}\sigma_b^{2} + 2 w_a w_b \rho_{ab}\sigma_a\sigma_b
$$

$$
\sigma_p = \sqrt{\sigma_p^{2}}
$$

Example. \(w_a = 0.60\), \(w_b = 0.40\), \(\sigma_a = 15\%\), \(\sigma_b = 20\%\), \(\rho_{ab} = 0.25\).

$$
\mathrm{Cov}(R_a, R_b) = 0.25 \times 0.15 \times 0.20 = 0.0075
$$

$$
\sigma_p^{2} = 0.60^{2}(0.15)^{2} + 0.40^{2}(0.20)^{2} + 2(0.60)(0.40)(0.0075) = 0.0181
$$

$$
\sigma_p = \sqrt{0.0181} = 13.45\%
$$

The ordered-pair sum produces the same \(0.0181\). Adding another factor of \(2\) on top of the \(j \ne i\) sum would overstate the variance.

The weight in asset \(A\) that minimizes variance for these two assets, allowing a short sale and requiring weights to sum to 1, is

$$
w_a^{\*} = \frac{\sigma_b^{2} - \mathrm{Cov}(R_a, R_b)}{\sigma_a^{2} + \sigma_b^{2} - 2\,\mathrm{Cov}(R_a, R_b)} = \frac{0.0400 - 0.0075}{0.0225 + 0.0400 - 0.0150} = 68.4\%
$$

The rest, \(31.6\%\), is in asset \(B\).

---

## 3. Diversification

For \(n\) equally weighted assets, each with variance \(\sigma^{2}\) and every pair correlated at the same \(\rho\),

$$
\sigma_p^{2} = \sigma^{2}\left(\rho + \frac{1-\rho}{n}\right)
$$

As \(n\) grows, \(\sigma_p\) approaches \(\sigma\sqrt{\rho}\) when \(\rho > 0\). That floor is the risk the assets share. It is not removed by adding more of the same kind of exposure.

Example. Thirty assets, each with volatility \(20\%\), pairwise correlation \(0.30\): portfolio volatility is \(11.4\%\). The floor at infinite \(n\) is \(20\% \times \sqrt{0.30} = 11.0\%\). Most of the diversifiable piece is already gone at \(n = 30\).

The efficient frontier is the set of risky portfolios with the highest expected return at each level of \(\sigma_p\). The capital allocation line is the set of combinations of the risk-free asset and the risky portfolio with the highest Sharpe ratio. CAPM is the equilibrium statement that this tangency portfolio is the market portfolio.

---

## 4. Beta

Beta is the slope of the asset on the market, not the asset's volatility.

$$
\beta_i = \frac{\mathrm{Cov}(R_i, R_m)}{\mathrm{Var}(R_m)} = \rho_{i,m}\,\frac{\sigma_i}{\sigma_m}
$$

The second form is correlation times relative volatility. An asset can have a large \(\sigma_i\) and a small beta when \(\rho_{i,m}\) is small.

Example. \(\sigma_i = 20\%\), \(\sigma_m = 16\%\), \(\rho_{i,m} = 0.50\):

$$
\beta_i = 0.50 \times \frac{0.20}{0.16} = 0.625
$$

Volatility is \(20\%\). Beta is \(0.625\). The covariance is \(0.625 \times (0.16)^{2} = 0.016\).

In the excess-return regression

$$
R_i - R_f = \alpha_i + \beta_i (R_m - R_f) + \varepsilon_i
$$

the slope equals the covariance formula when \(R_f\) is constant over the sample, because subtracting a constant does not change covariances or variances. Portfolio beta is the weighted average of asset betas:

$$
\beta_p = \sum_i w_i \beta_i
$$

When the residual is uncorrelated with the market, total variance splits into systematic and idiosyncratic parts:

$$
\sigma_i^{2} = \beta_i^{2}\sigma_m^{2} + \sigma_{\varepsilon}^{2}
$$

The share of variance associated with the market is \(R^{2} = \beta_i^{2}\sigma_m^{2} / \sigma_i^{2}\).

---

## 5. CAPM and Jensen's alpha

The CAPM says that the expected excess return is proportional to beta:

$$
E(R_i) = R_f + \beta_i \bigl(E(R_m) - R_f\bigr)
$$

\(R_f\) is the risk-free rate for the same horizon. \(E(R_m) - R_f\) is the expected market excess return. The model is a statement about expected returns. A realized return still has a residual.

Example. \(R_f = 2\%\), \(\beta_i = 1.2\), \(E(R_m) = 8\%\):

$$
E(R_i) = 0.02 + 1.2(0.08 - 0.02) = 9.2\%
$$

Jensen's alpha is the difference between the asset's expected, or average, return and the CAPM return:

$$
\alpha_i = E(R_i) - \Bigl[R_f + \beta_i\bigl(E(R_m) - R_f\bigr)\Bigr]
$$

If that asset's average return is \(11\%\), then \(\alpha_i = 11\% - 9.2\% = 1.8\%\). CAPM says the expected alpha is zero. A measured alpha is the average residual from the regression above.

---

## 6. Risk-adjusted ratios

The ex-ante Sharpe ratio uses expected excess return and the standard deviation of portfolio return:

$$
\mathrm{Sharpe} = \frac{E(R_p) - R_f}{\sigma_p}
$$

Example. \(E(R_p) = 9\%\), \(R_f = 2\%\), \(\sigma_p = 15\%\):

$$
\mathrm{Sharpe} = \frac{0.09 - 0.02}{0.15} = 0.47
$$

The ex-post ratio replaces the expectation with the sample mean and replaces \(\sigma_p\) with the sample standard deviation of section 6 in the probability notes, the divisor \(n-1\). When the risk-free rate varies inside the sample, subtract it period by period and take the standard deviation of those excess returns. A constant \(R_f\) makes the two standard deviations equal.

With \(k\) periods in a year, and excess returns treated as independent and identically distributed across periods,

$$
\mathrm{Sharpe}_{\text{annual}} \approx \mathrm{Sharpe}_{\text{period}} \times \sqrt{k}
$$

The standard deviation scales with \(\sqrt{k}\). Multiplying it by \(k\) instead produces a ratio that is too small by a factor of \(\sqrt{k}\).

The Treynor ratio uses beta in the denominator, so it prices only market risk:

$$
\mathrm{Treynor} = \frac{E(R_p) - R_f}{\beta_p}
$$

The Sortino ratio replaces total volatility with downside deviation relative to a minimum acceptable return \(\mathrm{MAR}\). Using the full sample of \(n\) periods, and zero for every period at or above the hurdle,

$$
\mathrm{DD} = \sqrt{\frac{1}{n}\sum_{t=1}^{n}\min(R_t - \mathrm{MAR},\, 0)^{2}}, \quad \mathrm{Sortino} = \frac{E(R_p) - \mathrm{MAR}}{\mathrm{DD}}
$$

Dividing only by the count of disappointing periods, rather than by \(n\), is a different statistic and produces a larger ratio.

The information ratio uses the active return against a benchmark \(b\), not the risk-free rate. Tracking error is the standard deviation of that active return:

$$
\mathrm{IR} = \frac{E(R_p - R_b)}{\sigma(R_p - R_b)}
$$

---

## 7. One-period value at risk

For a single period, if the portfolio return is modeled as normal with mean \(\mu\) and standard deviation \(\sigma\), the \(5\%\) return quantile is

$$
q_{0.05} = \mu + z_{0.05}\,\sigma, \quad z_{0.05} = \Phi^{-1}(0.05) \approx -1.64485
$$

The matching loss on current value \(V\), reported as a positive amount when the quantile is a loss, is

$$
\mathrm{VaR}_{0.05} = -V\,q_{0.05}
$$

Example. \(V = \$10{,}000\), \(\mu = 7\%\), \(\sigma = 15\%\):

$$
q_{0.05} = 0.07 + (-1.64485)(0.15) = -17.67\%
$$

$$
\mathrm{VaR}_{0.05} = \$1{,}767
$$

About \(5\%\) of one-period outcomes are a loss of roughly \$1,767 or worse under this normal model. At a \(15\%\) volatility the chance of a simple return below \(-100\%\) is negligible, so the one-period normal calculation is usable. It is a poor multi-year model of compounded wealth. The simulation note uses a lognormal gross return so the account cannot become negative, and it reads VaR from the simulated percentiles instead of from \(z_{0.05}\).

Expected shortfall, or conditional VaR, is the expected loss in the tail beyond that quantile:

$$
\mathrm{CVaR}_{\alpha} = -V\,E[R \mid R \le q_{\alpha}]
$$
