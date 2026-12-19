"""Sales forecasting (exponential smoothing + seasonality) and HTML dashboard."""
import math, random, html
def make_sales(months=36,seed=7):
    rng=random.Random(seed); rows=[]
    for i in range(months):
        seasonal=1+0.25*math.sin(2*math.pi*(i%12)/12)
        value=(1000+18*i)*seasonal+rng.uniform(-60,60)
        rows.append({"month":f"2023-{i%12+1:02d}" if i<12 else f"{2023+i//12}-{i%12+1:02d}","sales":round(value,2)})
    return rows
def seasonal_indices(rows,period=12):
    overall=sum(r["sales"] for r in rows)/len(rows); idx=[]
    for m in range(period):
        vals=[r["sales"] for i,r in enumerate(rows) if i%period==m]
        idx.append((sum(vals)/len(vals))/overall if vals else 1.0)
    return idx
def forecast(rows,horizon=6,alpha=0.4):
    idx=seasonal_indices(rows); deseason=[r["sales"]/idx[i%12] for i,r in enumerate(rows)]
    level=deseason[0]; trend=0.0
    for v in deseason[1:]:
        prev=level; level=alpha*v+(1-alpha)*(level+trend); trend=0.2*(level-prev)+0.8*trend
    out=[]
    for h in range(1,horizon+1):
        m=(len(rows)+h-1)%12; out.append(round((level+h*trend)*idx[m],2))
    return out
def mape(actual,pred):
    return round(sum(abs(a-p)/a for a,p in zip(actual,pred))/len(actual)*100,2)
def backtest(rows,holdout=6):
    train,test=rows[:-holdout],rows[-holdout:]; pred=forecast(train,holdout)
    return {"actual":[r["sales"] for r in test],"predicted":pred,"mape_percent":mape([r["sales"] for r in test],pred)}
def _svg(rows,preds,width=760,height=260):
    vals=[r["sales"] for r in rows]+preds; lo,hi=min(vals)*0.9,max(vals)*1.05
    def pts(data,offset=0):
        return " ".join(f"{40+(i+offset)*(width-60)/(len(rows)+len(preds)-1):.1f},{height-30-(v-lo)/(hi-lo)*(height-60):.1f}" for i,v in enumerate(data))
    return f'<svg width="{width}" height="{height}" xmlns="http://www.w3.org/2000/svg"><rect width="100%" height="100%" fill="#0f172a"/><polyline fill="none" stroke="#38bdf8" stroke-width="3" points="{pts([r["sales"] for r in rows])}"/><polyline fill="none" stroke="#f59e0b" stroke-width="3" stroke-dasharray="6" points="{pts([rows[-1]["sales"]]+preds,len(rows)-1)}"/></svg>'
def render_dashboard(rows,preds,metrics):
    total=sum(r["sales"] for r in rows); avg=total/len(rows)
    rows_html="".join(f"<tr><td>{html.escape(r['month'])}</td><td>{r['sales']:.0f}</td></tr>" for r in rows[-12:])
    pred_html="".join(f"<tr><td>+{i+1} month</td><td>{p:.0f}</td></tr>" for i,p in enumerate(preds))
    return f"""<!doctype html><html><head><meta charset="utf-8"><title>Sales Forecast Dashboard</title><style>body{{font-family:Arial;background:#020617;color:#e2e8f0;margin:32px}} .cards{{display:flex;gap:16px}} .card{{background:#1e293b;padding:16px;border-radius:12px}} table{{border-collapse:collapse}} td,th{{border:1px solid #334155;padding:6px 12px}}</style></head><body><h1>Sales Forecast Dashboard</h1><div class="cards"><div class="card">Total sales<br><b>{total:.0f}</b></div><div class="card">Monthly average<br><b>{avg:.0f}</b></div><div class="card">Backtest MAPE<br><b>{metrics['mape_percent']}%</b></div></div><h2>History (blue) vs forecast (orange dashed)</h2>{_svg(rows,preds)}<h2>Last 12 months</h2><table>{rows_html}</table><h2>Next {len(preds)} months forecast</h2><table>{pred_html}</table></body></html>"""
