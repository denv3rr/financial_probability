# Probability

These are the probability facts used later for returns, portfolios, and simulation. A rate and the horizon it applies to have to match: an annual probability uses an annual outcome.

Python implementations usually use `numpy` and `scipy.stats`. Historical averages of returns are sample statistics, covered in section 6. They are not the same object as an expectation taken under a known probability.

---

## 1. Probability of an event

When every outcome in the sample space \(S\) is equally likely,

$$
P(A) = \frac{n(A)}{n(S)}
$$

\(n(A)\) is the number of outcomes in \(A\). A fair six-sided die has \(P(\text{roll a 4}) = 1/6\).

If outcomes are not equally likely, add the probabilities of the outcomes in \(A\). A stock return is not a count of favorable cases over a finite list of equally likely cases.

Three facts hold for any probability:

- \(P(A) \ge 0\)
- \(P(S) = 1\)
- For disjoint events, the probability of their union is the sum of their probabilities

The complement follows at once:

$$
P(A^{c}) = 1 - P(A)
$$

The addition rule keeps the overlap from being counted twice:

$$
P(A \cup B) = P(A) + P(B) - P(A \cap B)
$$

---

## 2. Joint, conditional, and independent events

The general multiplication rule is

$$
P(A \cap B) = P(A \mid B)\,P(B) = P(B \mid A)\,P(A)
$$

Conditional probability is

$$
P(A \mid B) = \frac{P(A \cap B)}{P(B)}, \quad P(B) > 0
$$

Independence means conditioning does not change the probability, \(P(A \mid B) = P(A)\). Only then does the product simplify to

$$
P(A \cap B) = P(A)\,P(B)
$$

Zero correlation does not mean independence. Independence implies zero correlation when the variances exist. The reverse is true for jointly normal random variables, and it is not true in general. Asset returns can be uncorrelated in the center and still move together in a crash.

---

## 3. Bayes' theorem

Bayes' theorem rewrites a conditional probability after observing \(B\):

$$
P(A \mid B) = \frac{P(B \mid A)\,P(A)}{P(B)}
$$

When \(A\) is one piece of a partition \(A_1, \ldots, A_k\), the denominator is the law of total probability:

$$
P(B) = \sum_{i=1}^{k} P(B \mid A_i)\,P(A_i)
$$

\(P(A)\) is the probability before \(B\) is observed. \(P(A \mid B)\) is the probability after.

---

## 4. Expected value

For a discrete random variable,

$$
E(X) = \sum_{x} x\,P(x)
$$

For a continuous random variable with density \(f\),

$$
E(X) = \int_{-\infty}^{\infty} x\,f(x)\,dx
$$

Expectation is linear even when the variables are dependent:

$$
E(aX + bY) = a\,E(X) + b\,E(Y)
$$

Portfolio expected return is this statement applied to weighted asset returns. Variance does not work the same way. Variances add only after the covariance terms are included.

A useful second-moment identity is

$$
E(X^{2}) - [E(X)]^{2} = \mathrm{Var}(X)
$$

---

## 5. Variance, standard deviation, covariance, correlation

Population variance and standard deviation:

$$
\mathrm{Var}(X) = \sum_{x} \bigl(x - E(X)\bigr)^{2} P(x), \quad \sigma_X = \sqrt{\mathrm{Var}(X)}
$$

Scaling:

$$
\mathrm{Var}(aX + b) = a^{2}\,\mathrm{Var}(X)
$$

Covariance and correlation for a discrete joint distribution:

$$
\mathrm{Cov}(X, Y) = \sum_{x}\sum_{y} \bigl(x - E(X)\bigr)\bigl(y - E(Y)\bigr) P(x, y)
$$

$$
\mathrm{Cov}(X, Y) = E(XY) - E(X)\,E(Y)
$$

$$
\rho_{X,Y} = \frac{\mathrm{Cov}(X, Y)}{\sigma_X \sigma_Y}
$$

Correlation is defined when both standard deviations are positive. It lies between \(-1\) and \(1\). The variance of a sum is

$$
\mathrm{Var}(X + Y) = \mathrm{Var}(X) + \mathrm{Var}(Y) + 2\,\mathrm{Cov}(X, Y)
$$

When \(X\) is a return, \(\sigma_X\) is that return's volatility. Volatility is the spread of the asset's own returns. It is a different quantity from beta, which is defined in the portfolio notes.

---

## 6. Sample statistics for historical returns

An expectation uses the true probabilities. A sample of \(n\) historical observations estimates that expectation. The sample mean, sample variance, and sample covariance are

$$
\bar{x} = \frac{1}{n}\sum_{i=1}^{n} x_i
$$

$$
s^{2} = \frac{1}{n-1}\sum_{i=1}^{n} (x_i - \bar{x})^{2}, \quad s = \sqrt{s^{2}}
$$

$$
s_{X,Y} = \frac{1}{n-1}\sum_{i=1}^{n} (x_i - \bar{x})(y_i - \bar{y})
$$

The \(n-1\) divisor is Bessel's correction. The matching population formulas divide by \(n\). Using \(1/n\) on a historical return series understates volatility and overstates a Sharpe ratio. Spreadsheet `STDEV.S` divides by \(n-1\). `STDEV.P` divides by \(n\).

Example. Three returns, \(0.10\), \(0.02\), and \(-0.04\):

- Sample mean: \(0.0267\)
- Dividing the squared deviations by \(n = 3\) gives variance \(0.003289\) and standard deviation \(5.73\%\)
- Dividing by \(n-1 = 2\) gives variance \(0.004933\) and standard deviation \(7.02\%\)

Ex-post Sharpe ratios in this reference use the \(n-1\) standard deviation.

---

## 7. Binomial counts

If \(X\) is the number of successes in \(n\) independent trials with success probability \(p\) on every trial,

$$
P(X = k) = \binom{n}{k} p^{k} (1-p)^{n-k}
$$

$$
E(X) = np, \quad \mathrm{Var}(X) = np(1-p)
$$

The independence assumption is the whole model. Loan defaults, defaults inside one industry, and policy lapses often move together. A binomial probability then understates the chance of many failures at once.

---

## 8. Normal and lognormal variables

For \(X \sim N(\mu, \sigma^{2})\), the standardized value is

$$
z = \frac{x - \mu}{\sigma}, \quad P(X \le x) = \Phi(z)
$$

\(\Phi\) is the standard normal cumulative distribution function. \(\Phi^{-1}(0.05) \approx -1.64485\).

A normal random variable has no lower bound. A simple return drawn from a normal distribution can be below \(-100\%\), which makes a long-only price negative. A price that stays positive is modeled as lognormal: \(\ln S\) is normal, so \(S > 0\). The Monte Carlo note uses that model.
