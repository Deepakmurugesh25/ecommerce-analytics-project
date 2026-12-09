"""Prepare order-level metrics from the original Olist CSV tables."""
import argparse
import json
import zipfile
from pathlib import Path
import pandas as pd

def build(source):
    # Read the original CSVs from a folder or ZIP archive.
    root=Path(source)
    z=zipfile.ZipFile(root) if root.is_file() else None
    def read(name,cols=None):
        n=name+'.csv'
        f=z.open(next(x for x in z.namelist() if x.endswith('/'+n) or x==n)) if z else next(root.rglob(n))
        return pd.read_csv(f,usecols=cols)
    o=read('olist_orders_dataset')
    c=read('olist_customers_dataset',['customer_id','customer_unique_id','customer_city','customer_state'])
    i=read('olist_order_items_dataset')
    pmt=read('olist_order_payments_dataset')
    r=read('olist_order_reviews_dataset',['order_id','review_score','review_answer_timestamp'])
    prod=read('olist_products_dataset',['product_id','product_category_name'])
    tr=read('product_category_name_translation')
    assert o.order_id.is_unique and c.customer_id.is_unique
    assert not i.duplicated(['order_id','order_item_id']).any()
    assert not pmt.duplicated(['order_id','payment_sequential']).any()
    o=o.merge(c,on='customer_id',validate='many_to_one')
    o['date']=pd.to_datetime(o.order_purchase_timestamp)
    o['year']=o.date.dt.year
    o['month']=o.date.dt.strftime('%Y-%m')
    o['weekend']=o.date.dt.dayofweek>=5
    delivered=pd.to_datetime(o.order_delivered_customer_date)
    eta=pd.to_datetime(o.order_estimated_delivery_date)
    o['days']=(delivered-o.date).dt.total_seconds()/86400
    o.loc[(o.order_status!='delivered')|(o.days<0),'days']=float('nan')
    o['late']=(delivered.dt.normalize()>eta.dt.normalize()).where(o.days.notna() & eta.notna())
    r=r.sort_values('review_answer_timestamp',kind='stable').drop_duplicates('order_id',keep='last')
    o=o.merge(r[['order_id','review_score']],on='order_id',how='left',validate='one_to_one')
    # Summarize each payment and item table before joining to avoid inflated totals.
    o=o.merge(pmt.groupby('order_id').payment_value.sum().rename('paid'),on='order_id',how='left',validate='one_to_one')
    o=o.merge(i.groupby('order_id').price.sum().rename('sales'),on='order_id',how='left',validate='one_to_one')
    i=i.merge(prod.merge(tr,on='product_category_name',how='left',validate='many_to_one'),on='product_id',how='left',validate='many_to_one')
    i['category']=i.product_category_name_english.fillna(i.product_category_name).fillna('unknown')
    i=i.merge(o[['order_id','year','customer_city','days']],on='order_id',validate='many_to_one')
    pmt=pmt.merge(o[['order_id','year','review_score']],on='order_id',validate='many_to_one')
    def rnd(x): return None if pd.isna(x) else round(float(x),2)
    def pairs(s): return [[str(k),rnd(v)] for k,v in s.items()]
    result={}
    for key in ['All','2016','2017','2018']:
        a=o if key=='All' else o[o.year==int(key)]
        b=i if key=='All' else i[i.year==int(key)]
        p=pmt if key=='All' else pmt[pmt.year==int(key)]
        sp=a[a.customer_city.str.lower()=='sao paulo']
        pet=b[b.category=='pet_shop'].drop_duplicates('order_id')
        valid=a.days.notna()
        result[key]={'kpi':[len(a),rnd(a.sales.sum()),rnd(a.paid.sum()),rnd(a.paid.mean()),rnd(a.days.mean()),rnd(a.late.mean()*100),rnd(a.review_score.mean()),rnd((a.order_status=='delivered').mean()*100)],'monthly':pairs(a.groupby('month').sales.sum()),'categories':pairs(b.groupby('category').price.sum().nlargest(7)),'states':pairs(a.groupby('customer_state').sales.sum().nlargest(7)),'payments':pairs(p.groupby('payment_type').payment_value.sum().sort_values(ascending=False)),'five':pairs(p[p.review_score==5].groupby('payment_type').order_id.nunique().sort_values(ascending=False)),'reviews':pairs(a[valid].groupby('review_score').days.mean()),'week':[rnd(a.loc[~a.weekend,'paid'].sum()),rnd(a.loc[a.weekend,'paid'].sum())],'pet':rnd(pet.days.mean()),'sp':[rnd(b[b.customer_city.str.lower()=='sao paulo'].price.mean()),rnd(sp.paid.mean()),len(sp)],'coverage':[int(a.paid.notna().sum()),int(valid.sum()),int(a.late.notna().sum()),int(a.review_score.notna().sum())]}
    assert abs(o.paid.sum()-pmt.payment_value.sum())<.01 and abs(o.sales.sum()-i.price.sum())<.01
    return result

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('source')
    ap.add_argument('--output',default='data/summary.json')
    args=ap.parse_args()
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(build(args.source), indent=2, allow_nan=False) + '\n', encoding='utf-8')
