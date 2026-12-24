import csv
from collections import defaultdict
with open('data/retail_sales.csv',newline='') as f:
    rows=list(csv.DictReader(f))
sales=sum(float(r['sales']) for r in rows)
profit=sum(float(r['profit']) for r in rows)
print(f'Orders: {len(rows)} | Revenue: ${sales:,.2f} | Profit: ${profit:,.2f} | Margin: {profit/sales:.1%}')
for field in ['region','category','product']:
    groups=defaultdict(lambda:[0,0])
    for r in rows:
        groups[r[field]][0]+=float(r['sales'])
        groups[r[field]][1]+=float(r['profit'])
    print(field,sorted(groups.items(),key=lambda x:-x[1][0]))
