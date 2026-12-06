# A-Share Quant Lab

Personal quantitative research workspace by **Suwen Liu**, focused on China's A-share market.

## What I build

- **Market-data pipelines** — daily bars, adjustment factors, financial statements, industry classifications, and cross-source validation.
- **Factor research** — reproducible single-factor tests, Rank IC / Rank ICIR evaluation, and selection-overlap checks before a factor is trusted.
- **Market-structure tools** — breadth, turnover, limit-up/limit-down, and sector-rotation summaries for daily review.
- **AI-assisted research workflows** — using coding agents and language models for data checks, experiment scaffolding, and research documentation, with results verified against source data.

## Included utility

`src/rank_ic.py` is a small, dependency-free implementation of Spearman Rank IC for factor evaluation. It handles missing values and tied ranks.

```python
from src.rank_ic import rank_ic

factor = [0.12, -0.03, 0.08, 0.21]
forward_return = [0.02, -0.01, 0.01, 0.04]
print(rank_ic(factor, forward_return))
```

Run the tests with:

```bash
python -m unittest discover -s tests
```

## Research principles

1. Point-in-time data first; no look-ahead bias.
2. Validate a new data source against an independent source before switching to it.
3. Separate raw data, derived panels, experiments, and production configuration.
4. Treat a good backtest as a hypothesis, not as proof.
5. Keep private market data and live-trading code out of public repositories.

## Status

Active personal research project. This public repository contains documentation and small general-purpose utilities; licensed market data, third-party course material, and live-trading configuration are not included.

## Disclaimer

For research and education only. Nothing here is investment advice or a recommendation to buy or sell any security.
