# Monte Carlo Simulation

Monte Carlo repeats a random draw and summarizes the resulting distribution. It estimates frequencies, percentiles, and averages. A single run is not a forecast of the outcome that will occur.

The worked example is `scripts/monte_carlo_simulation.py`.

| Input | Value |
| --- | --- |
| Starting value | \$10,000 |
| Horizon | 30 years |
| Expected simple return | 7% a year |
| Volatility of the annual log gross return | 15% |
| Paths | 10,000 |
| Seed | 42 |
| Cash added at each year-end | \$0 |

Install the libraries used by the script with `pip install -r requirements.txt`, from the repository root. `numpy` draws the random numbers. `matplotlib` draws the histogram. The script stores results in a NumPy array.

Set `SHOW_PLOT=0` to print the table without opening a chart window.

---

## 1. Compounding a path

With no cash added or withdrawn, terminal value is the starting value times the product of gross returns:

$$
V_n = V_0 \prod_{t=1}^{n} (1 + R_t)
$$

Cash \(C\) added at the end of each year, after that year's return, follows

$$
V_t = V_{t-1}(1 + R_t) + C
$$

\(C = 0\) is the documented example. A nonzero \(C\) is the retirement-contribution case. CAGR from \(V_0\) to \(V_n\) is then an account growth rate, not the investment return, because the deposits are included in \(V_n\).

---

## 2. The return draw

The script draws a standard normal \(Z_t\) and sets

$$
1 + R_t = \exp\!\left(\ln(1+m) - \tfrac{1}{2}\sigma^{2} + \sigma Z_t\right)
$$

\(m = 0.07\) and \(\sigma = 0.15\). The \(-\sigma^{2}/2\) term is there so that

$$
E[1 + R_t] = 1 + m
$$

Every gross return is positive, so a long-only balance cannot cross through zero. The median gross return is \(\exp(\ln(1+m) - \sigma^{2}/2)\), which is below \(1+m\).

Drawing the simple return itself from \(N(m, \sigma^{2})\) does not have that floor. At these inputs, \(P(R_t \le -1)\) is about \(5 \times 10^{-13}\). At a \(40\%\) volatility and the same \(7\%\) mean, that probability is about \(0.37\%\) each year. Those paths go negative and then compound with the wrong sign. The lognormal draw avoids that for any volatility.

---

## 3. What the example reports

Because the yearly gross returns are independent and each has mean \(1.07\),

$$
E[V_{30}] = 10000 \times (1.07)^{30} = \$76{,}122.55
$$

The script prints that expectation rounded to the nearest dollar. The median path compounds at the median gross return:

$$
10000 \times \exp\!\left(30\left[\ln(1.07) - \tfrac{1}{2}(0.15)^{2}\right]\right) = \$54{,}317
$$

That median path is a compound rate of \(5.80\%\) a year. The expected simple return is still \(7\%\). The gap is volatility drag. The mean terminal value sits above the median because a minority of very large outcomes pulls the average up. For planning, the median and the lower percentiles describe the center and the bad tail. The mean describes the probability-weighted average, including paths that ended far above the rest.

One run with seed 42 printed:

```text
paths: 10000
model expected value: $76,123
simulated mean: $76,113
simulated median: $54,200
5th percentile: $14,263
10th percentile: $19,282
90th percentile: $156,449
95th percentile: $213,943
share below the starting value: 1.9%
share at or below zero: 0.0%
```

The simulated mean is the sample estimate of \$76,122.55. The simulated median is the sample estimate of \$54,317. A different seed moves the sample figures and leaves the model figures in place. The histogram marks the 10th percentile, the median, and the mean.

The 5th percentile of terminal wealth is the simulation counterpart of a one-period parametric VaR. Read it from the paths. The one-year normal formula applies to one year.

---

## 4. How many paths

The standard error of a sample mean falls like \(1/\sqrt{N}\). A tail frequency is noisier than the mean. The share of paths below the starting value is a sample proportion. At \(N = 1000\), a true \(5\%\) tail is typically estimated with a standard error near \(\sqrt{0.05 \times 0.95 / 1000} \approx 0.7\) percentage points. At \(N = 10{,}000\) that standard error is near \(0.2\) percentage points. The script uses 10,000 paths for that reason.
