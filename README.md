# Sales Forecasting Dashboard
Learning project (synthetic data): forecast monthly sales and present it as a dashboard, the classic retail/FMCG/finance analytics task.
## Run
```bash
python3 demo.py        # writes output/dashboard.html, open in browser
python3 -m unittest discover -s tests -v
```
No dependencies, Python 3.10+ standard library only.
## What it does
- Synthetic monthly sales with trend + yearly seasonality + noise
- Seasonal indices, deseasonalising, Holt exponential smoothing (level + trend), 6-month forecast
- Backtest on last 6 months with MAPE; self-contained HTML dashboard with SVG chart, KPI cards, tables
## Learning notes
- Always backtest: train on past, predict a held-out future, report MAPE. Never judge a forecast on training data.
- Seasonality first: divide by seasonal index, forecast the underlying level, multiply back.
- A forecast without a dashboard/story rarely gets used; KPI cards + chart + table is the minimum viable BI.
- Production next steps: Prophet/ARIMA/XGBoost with promo/holiday features, prediction intervals, Power BI/Tableau front end.
## Structure
`src/forecast.py` · `demo.py` · `tests/test_forecast.py` · generated `output/dashboard.html`
