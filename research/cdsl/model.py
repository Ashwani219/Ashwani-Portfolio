"""CDSL | Rolling September years. Run python model.py with Python 3.10+."""
import csv
from pathlib import Path
from datetime import date

ROOT = Path(__file__).resolve().parent

def read(name):
    with (ROOT / name).open() as stream:
        return [{k: float(v) if k != 'period' else v for k, v in row.items()}
                for row in csv.DictReader(stream)]

quarters, annual = read('quarterly.csv'), read('annual.csv')
items = ['issuer', 'debit', 'events', 'data', 'treasury', 'other']
costs = ['staff', 'it', 'regulatory', 'admin']
ttm = {k: sum(q[k] for q in quarters[-4:]) for k in items + costs + ['total', 'pat']}
price, eps, discount, tax = 1368, 24.16, .12, .25
years = (date(2031, 9, 30) - date(2026, 12, 24)).days / 365.25
# Annual line growth in percent, aggregate cost growth, exit P/E
cases = {
    'Bear': ([7, 3, -5, 5, 0, 3], 8, 25),
    'Base': ([12, 10, 5, 10, 4, 8], 9, 40),
    'Bull': ([16, 15, 14, 14, 7, 12], 11, 55),
}

def forecast(name, n):
    growth, inflation, pe = cases[name]
    lines = {k: ttm[k]*(1+r/100)**n for k,r in zip(items, growth)}
    income = sum(lines.values())
    spend = sum(ttm[k] for k in costs)*(1+inflation/100)**n
    profit = (income-spend)*(1-tax)
    # Keep the observed EPS to consolidated PAT ratio fixed.
    earnings = profit*eps/ttm['pat']
    return dict(case=name, september=2026+n, **lines, total=income,
                expenses=spend, pat=profit, eps=earnings, exit_pe=pe,
                terminal_price=earnings*pe if n==5 else None)

def pv(earnings, pe, rate=discount):
    return earnings*pe/(1+rate)**years

def required_growth(pe, rate=discount):
    return (price*(1+rate)**years/(eps*pe))**.2-1

def checks():
    for q in quarters:
        assert sum(q[k] for k in items)==q['total']
        assert q['total']-sum(q[k] for k in costs)-q['tax']==q['pat']
    assert ttm['pat']==455+291-242==504 and ttm['total']==1239+758-637==1360
    for name in cases:
        for n in range(1,6):
            assert forecast(name,n)['pat']>0
        pe=cases[name][-1]
        assert abs(pv(eps*(1+required_growth(pe))**5,pe)-price)<1e-7

if __name__ == '__main__':
    checks()
    rows = [forecast(s,n) for s in cases for n in range(1,6)]
    with (ROOT/'forecast.csv').open('w',newline='') as stream:
        out=csv.DictWriter(stream,fieldnames=rows[0])
        out.writeheader()
        for row in rows:
            out.writerow({k:round(v,4) if isinstance(v,float) else v for k,v in row.items()})
    for name in cases:
        r=forecast(name,5)
        print(name, 'Sep31 EPS %.2f | PV excluding dividends %.2f | required EPS CAGR %.1f%%'
              %(r['eps'],pv(r['eps'],r['exit_pe']),100*required_growth(r['exit_pe'])))

def dividends(name, payout=.5, rate=discount):
    return sum(payout*forecast(name,n)['eps']/(1+rate)**(years-5+n) for n in range(1,6))


if __name__ == '__main__':
    with (ROOT/'valuation.csv').open('w',newline='') as stream:
        out=csv.writer(stream)
        out.writerow(['case','exit_pe','discount_pct','eps_cagr_pct','required_cagr_ex_div_pct',
                      'pv_price','pv_dividends','total_pv','reference_price'])
        for name in cases:
            r=forecast(name,5)
            multiple=r['exit_pe']
            exit_value=pv(r['eps'],multiple)
            div=dividends(name)
            out.writerow([name,multiple,100*discount,round(100*((r['eps']/eps)**.2-1),2),
                          round(100*required_growth(multiple),2),round(exit_value,2),
                          round(div,2),round(exit_value+div,2),price])
