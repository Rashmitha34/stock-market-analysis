# Stock Market Analysis

Intermediate Python project using synthetic data for 2025.

How did two fictional stocks compare on return and risk? Prices follow random paths on weekdays in 2025, without exchange holidays, dividends or fees. Total return compares the last close with the first. Volatility scales the standard deviation of daily returns by the square root of 252. Drawdown measures the decline from the highest close so far.

## Results from the simulation

Aster returned 8.2% with 28.5% annualized volatility and a worst drawdown of -22.9%.
Birch returned 0.5% with 13.5% annualized volatility and a worst drawdown of -9.4%.

![Stock Market Analysis](chart.png)

[Input data](prices.csv) | [Summary table](summary.csv) | [Analysis](analyze.py)

## Run locally

From this folder with Python 3.11 or newer, run

```sh
python -m pip install -r requirements.txt
python analyze.py
```

The analysis checks the data and writes chart.png and summary.csv. Run python generate.py to regenerate the example input with seed 42.

This AI-assisted learning project uses fictional data throughout.
