# Strategy Rules — Initial Configuration

This records the supplied strategy assumptions. An order-block touch alone is not a confirmed signal.

## Instrument and position

- MNQ, 2 contracts, $2/index point/contract
- Position value: $4 per index point
- Entry timeframe: 15 minutes
- Stop range: 50–75 index points

## Price risk before costs

| Stop | Risk for two contracts |
| ---: | ---: |
| 50 points | $200 |
| 60 points | $240 |
| 75 points | $300 |

These values exclude commission and slippage. Costs must be configured and disclosed before backtest results are described as net performance.

## Structural stops

If structural invalidation suggests a stop outside the configured range, flag the setup as outside the rules rather than silently moving the stop.

## Signal and data boundaries

- Analytical and reporting platform only; no automatic execution.
- Price-action liquidity zones are estimates, not verified order records.
- Python will calculate prices, levels, signals, risk, and performance.
- Optional AI may explain validated calculations but must not invent prices or signals.
