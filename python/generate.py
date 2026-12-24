import csv, random
from datetime import date, timedelta
random.seed(42)
regions = ['North','South','East','West']
products = {'Furniture':['Desk','Chair','Shelf'], 'Technology':['Monitor','Mouse','Keyboard'], 'Office Supplies':['Paper','Pen','Binder']}
with open('data/retail_sales.csv','w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['order_id','date','region','category','product','sales','profit','discount'])
    for i in range(2500):
        cat=random.choice(list(products))
        product=random.choice(products[cat])
        region=random.choice(regions)
        discount=random.choice([0,0.1,0.2,0.3,0.4])
        sales=round(random.uniform(40,600)*(1-discount),2)
        profit=round(sales*(random.uniform(.12,.35)-discount*.65),2)
        day=date(2023,1,1)+timedelta(days=random.randrange(1096))
        w.writerow([i+1,day,region,cat,product,sales,profit,discount])
