import numpy as np
import pandas as pd

rng = np.random.default_rng(42)

dates = pd.bdate_range("2025-01-01", "2025-12-31")
moves = rng.normal([0.0004, 0.0002], [0.018, 0.009], (len(dates), 2))
prices = pd.DataFrame([80, 120] * np.exp(moves.cumsum(axis=0)), index=dates, columns=["Aster", "Birch"])
prices.round(2).to_csv("prices.csv", index_label="date")
