import pathlib
from src.forecast import make_sales,forecast,backtest,render_dashboard
rows=make_sales(36); preds=forecast(rows,6); metrics=backtest(rows)
print("Backtest:",metrics); print("Next 6 months forecast:",preds)
out=pathlib.Path("output"); out.mkdir(exist_ok=True); (out/"dashboard.html").write_text(render_dashboard(rows,preds,metrics))
print("Dashboard written to output/dashboard.html - open it in a browser")
