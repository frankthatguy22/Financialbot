# MNQ Market Intelligence

Analytical and reporting platform for Micro E-mini Nasdaq-100 futures (MNQ). Starts with historical/delayed data. No brokerage connection or trade execution.

## Phase 1

Includes a Streamlit dashboard shell, configurable position/stop assumptions, a price-risk calculator, documentation, and starter tests. No market data is connected and no trade signals or historical results are generated.

## Assumptions

- MNQ, 2 contracts, $2 per index point per contract
- 15-minute entry timeframe
- 50–75-point stop range
- Price risk before costs: $200 at 50 points, $240 at 60 points, $300 at 75 points

Commissions and slippage are not included yet.

## Setup

Requires Python 3.10+. See [docs/SETUP.md](docs/SETUP.md).

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
pytest
streamlit run app/main.py
```

On Windows, see the setup guide for PowerShell commands.

## Layout

`app/` dashboard; `config/` settings; `analysis/` future market structure; `backtesting/` simulations; `data/` local data; `database/` storage; `reports/` generated reports; `scheduler/` scheduled jobs; `ai/` optional explanations; `tests/` automated tests; `docs/` documentation.

## Security and cost

Never commit credentials. `.env` is ignored by Git. No paid service is needed for Phase 1. Review and approve any future paid data or AI API usage before activation.
