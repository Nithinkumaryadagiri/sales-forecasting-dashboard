import unittest
from src.forecast import make_sales,forecast,backtest,render_dashboard,seasonal_indices
class T(unittest.TestCase):
    def test_forecast_len_positive(self):
        p=forecast(make_sales(36),6); self.assertEqual(len(p),6); self.assertTrue(all(x>0 for x in p))
    def test_backtest_mape_reasonable(self): self.assertLess(backtest(make_sales(36))["mape_percent"],20)
    def test_seasonal(self): self.assertEqual(len(seasonal_indices(make_sales(36))),12)
    def test_dashboard_html(self):
        rows=make_sales(36); h=render_dashboard(rows,forecast(rows,3),backtest(rows)); self.assertIn("<svg",h); self.assertIn("Sales Forecast",h)
if __name__=="__main__": unittest.main()
