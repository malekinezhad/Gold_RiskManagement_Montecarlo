# Gold Risk Management Monte Carlo Simulator

A Python project for simulating monthly trading outcomes for gold strategies using Monte Carlo simulation.

> Educational and analytical software only. It does not constitute investment advice and does not guarantee trading performance.

## Included tools

- `gold_strategy_simulator.py` — command-line simulator that reports average, median, best, worst, and losing-month outcomes.
- `advanced_gold_strategy_simulator.py` — Tkinter desktop interface with result summaries, a profit-distribution histogram, and sample equity curves.

## Model assumptions

Each simulated trade is treated as an independent Bernoulli outcome with a fixed win rate. Profit and loss per trade are calculated from:

- lot size
- take-profit distance/value
- stop-loss distance/value
- number of trades per day
- trading days per month

The scripts use a simplified multiplier of `100` in their P&L calculation. Confirm that this multiplier matches your broker’s XAUUSD contract specification before using results for risk decisions.

## Installation

```bash
git clone https://github.com/Malekinezhad/Gold-RiskManagement-Montecarlo.git
cd Gold-RiskManagement-Montecarlo
python -m venv .venv
```

Activate the environment:

```bash
# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the command-line version:

```bash
python gold_strategy_simulator.py
```

Run the graphical version:

```bash
python advanced_gold_strategy_simulator.py
```

## Parameters

| Parameter | Meaning |
|---|---|
| Starting Capital | Initial account balance |
| Lot Size | Position size used in the model |
| TP ($) | Take-profit input used by the P&L formula |
| SL ($) | Stop-loss input used by the P&L formula |
| Win Rate | Assumed probability of a winning trade |
| Trades/Day | Number of simulated trades per day |
| Trading Days | Number of trading days in the period |
| Simulations | Number of Monte Carlo paths |

## Suggested next improvements

- Add random seed support for reproducible runs.
- Add drawdown, ruin probability, and percentile/VaR metrics.
- Validate inputs and prevent invalid parameter ranges.
- Externalize parameters into CLI flags or a configuration file.
- Add automated tests.

## License

Released under the MIT License. Replace the copyright holder in `LICENSE` with your name if desired.
