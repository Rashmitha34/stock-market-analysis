import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False,
                     "axes.titleweight": "bold", "axes.titlepad": 14})
fig, ax = plt.subplots(figsize=(9, 5))

prices = pd.read_csv("prices.csv", index_col="date", parse_dates=True)
assert prices.index.is_unique and prices.index.is_monotonic_increasing
assert (prices > 0).all().all()
indexed = prices / prices.iloc[0] * 100
returns = prices.pct_change().dropna()
summary = pd.DataFrame({
    "total_return_pct": indexed.iloc[-1] - 100,
    "annual_volatility_pct": returns.std() * np.sqrt(252) * 100,
    "max_drawdown_pct": (prices / prices.cummax() - 1).min() * 100
})
assert (summary.max_drawdown_pct <= 0).all()
for stock, row in summary.iterrows():
    print(f"{stock} returned {row.total_return_pct:.1f}% with {row.annual_volatility_pct:.1f}% annualized volatility and a worst drawdown of {row.max_drawdown_pct:.1f}%.")
indexed.plot(ax=ax, color=["#167b75", "#b85429"], lw=2)
ax.axhline(100, color="gray", ls="--")
ax.set(title="Relative performance in 2025", ylabel="First close = 100", xlabel="")

summary.round(2).to_csv("summary.csv")
fig.tight_layout()
fig.savefig("chart.png", dpi=160)
