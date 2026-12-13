"""Monte Carlo paths for a lump-sum portfolio.

Documented example
------------------
- Starting value: $10,000
- Horizon: 30 years
- Expected simple return: 7% a year
- Volatility of the annual log gross return: 15%
- Paths: 10,000
- Seed: 42
- Extra cash added at each year-end: $0

Wealth stays positive. Each year's gross return is lognormal:

    1 + R_t = exp(ln(1 + m) - 0.5 * sigma^2 + sigma * Z_t)
    Z_t ~ N(0, 1)

The drift is chosen so E[1 + R_t] = 1 + m. Drawing R_t itself from a
normal distribution can produce a return below -100%, which is not used.

Set SHOW_PLOT=0 to print the summary without opening a window.
"""

from __future__ import annotations

import os

import matplotlib.pyplot as plt
import numpy as np

INITIAL_INVESTMENT = 10_000.0
YEARS = 30
MEAN_SIMPLE_RETURN = 0.07
VOLATILITY = 0.15
SIMULATIONS = 10_000
ANNUAL_CONTRIBUTION = 0.0
SEED = 42


def simulate_terminal_values(
    initial_investment: float = INITIAL_INVESTMENT,
    years: int = YEARS,
    mean_simple_return: float = MEAN_SIMPLE_RETURN,
    volatility: float = VOLATILITY,
    simulations: int = SIMULATIONS,
    annual_contribution: float = ANNUAL_CONTRIBUTION,
    seed: int = SEED,
) -> np.ndarray:
    """Return one terminal value for each simulated path."""
    if mean_simple_return <= -1.0:
        raise ValueError("mean_simple_return must be greater than -100%")
    if volatility < 0:
        raise ValueError("volatility must be non-negative")
    if years < 1 or simulations < 1:
        raise ValueError("years and simulations must be positive")

    rng = np.random.default_rng(seed)
    log_drift = np.log1p(mean_simple_return) - 0.5 * volatility**2
    shocks = rng.normal(0.0, 1.0, size=(simulations, years))
    gross_returns = np.exp(log_drift + volatility * shocks)

    if annual_contribution == 0.0:
        return initial_investment * np.prod(gross_returns, axis=1)

    values = np.full(simulations, initial_investment, dtype=float)
    for year in range(years):
        values = values * gross_returns[:, year] + annual_contribution
    return values


def summarize(terminal_values: np.ndarray, initial_investment: float) -> dict[str, float]:
    """Percentiles and shortfall rates for a set of terminal values."""
    percentiles = np.percentile(terminal_values, [5, 10, 50, 90, 95])
    return {
        "paths": float(terminal_values.size),
        "mean": float(np.mean(terminal_values)),
        "median": float(np.median(terminal_values)),
        "p5": float(percentiles[0]),
        "p10": float(percentiles[1]),
        "p90": float(percentiles[3]),
        "p95": float(percentiles[4]),
        "prob_below_start": float(np.mean(terminal_values < initial_investment)),
        "prob_nonpositive": float(np.mean(terminal_values <= 0.0)),
    }


def plot_histogram(terminal_values: np.ndarray, stats: dict[str, float]) -> None:
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.hist(terminal_values, bins=50, color="skyblue", edgecolor="black")
    ax.axvline(stats["p10"], color="red", linestyle="dashed", label="10th percentile")
    ax.axvline(stats["median"], color="black", linestyle="solid", label="Median")
    ax.axvline(stats["mean"], color="green", linestyle="dotted", label="Mean")
    ax.set_title("Monte Carlo simulation: 30-year portfolio value")
    ax.set_xlabel("Final portfolio value ($)")
    ax.set_ylabel("Frequency")
    ax.legend()
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    if os.environ.get("SHOW_PLOT", "1") != "0":
        plt.show()
    else:
        plt.close(fig)


def _money(value: float) -> str:
    return f"${value:,.0f}"


def main() -> None:
    terminal = simulate_terminal_values()
    stats = summarize(terminal, INITIAL_INVESTMENT)
    expected = INITIAL_INVESTMENT * (1.0 + MEAN_SIMPLE_RETURN) ** YEARS
    print(f"paths: {int(stats['paths'])}")
    print(f"model expected value: {_money(expected)}")
    print(f"simulated mean: {_money(stats['mean'])}")
    print(f"simulated median: {_money(stats['median'])}")
    print(f"5th percentile: {_money(stats['p5'])}")
    print(f"10th percentile: {_money(stats['p10'])}")
    print(f"90th percentile: {_money(stats['p90'])}")
    print(f"95th percentile: {_money(stats['p95'])}")
    print(f"share below the starting value: {stats['prob_below_start']:.1%}")
    print(f"share at or below zero: {stats['prob_nonpositive']:.1%}")
    plot_histogram(terminal, stats)


if __name__ == "__main__":
    main()
