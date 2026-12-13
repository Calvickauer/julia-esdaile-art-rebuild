import json,re,html,os
os.chdir('/workspace/julia-esdaile-art/content-src')
p=json.load(open('products-p1.json'))
order=json.load(open('order-date-desc.json'))
lastmod=dict(re.findall(r'<loc>([^<]*)</loc><lastmod>([^<]*)',open('wp-sitemap-posts-product-1.xml').read()))
C={
 'sunsets':[1791,1785,1741,1727,1712,1704,1590,1586,1566,1562,1554,1504,1136,1127,592,1716,1574],
 'coast':[1789,1788,1784,1741,1716,1708,1634,1633,1612,1574,1510,1384,1133,1130,1124,1121,1117,1725,888,727,589,1586,1562,1554,1590,1566,1712,1504],
 'forests':[1790,1678,1632,1099,1608,1010],
 'marine':[560,880,864,857,852,742,737,710,650,594,519,444,443,833],
 'birds':[1594,1017,1001,995,905,871,658,561,592],
 'florals':[560,1784,1633,1634,1788,972,958,589,442,1001],
 'minis':[1791,1785,1784,1734],
}
def clean(s): return html.unescape(re.sub(r'\s+',' ',s)).strip()
def strip(h): return clean(re.sub('<[^>]+>',' ',h))
def money(v): return int(v)/100 if v not in (None,'') else None
out=[]
for x in p:
    desc=x['description']
    text=strip(desc)
    cat=[c['name'] for c in x['categories']]
    kind={'All Prints':'print','Originals':'original','Greeting Cards':'cards','Sticker':'sticker'}[cat[0]]
    m=re.search(r'original (acrylic|watercolor) painting',text,re.I)
    medium=''
    if kind=='original' and m: medium='Acrylic on canvas' if 'canvas' in text.lower() else m.group(1).capitalize()
    elif kind=='print' and m: medium=f'Giclée print of an original {m.group(1).lower()} painting'
    size=''
    ms=re.search(r'measures ([0-9.]+) ?(?:×|x) ?([0-9.]+) ?″',text)
    if kind=='original' and ms: size=f'{ms.group(1)}″ × {ms.group(2)}″'
    vars_=[]
    for v in x['variations']:
        vj=json.load(open(f"variations/{v['id']}.json"))
        label=' / '.join(clean(a.get('value','')) for a in vj.get('variation','') and [] or [])
        name=clean(vj['name'])
        attrs=v['attributes']
        terms={t['slug']:clean(t['name']) for a in x['attributes'] for t in a['terms']}
        label=', '.join((terms.get(a['value']) or a['value'] or ('Any '+a['name'])) for a in attrs)
        pr=vj['prices']
        vars_.append({'id':v['id'],'label':label,'price':money(pr['price']),'regularPrice':money(pr['regular_price']),'salePrice':money(pr['sale_price']) if vj['on_sale'] else None,'inStock':vj['is_in_stock']})
    vars_.sort(key=lambda v:(v['price'] or 0))
    pr=x['prices']
    prices=[v['price'] for v in vars_ if v['price'] is not None] or [money(pr['price'])]
    coll=[k for k,ids in C.items() if x['id'] in ids]
    out.append({'id':x['id'],'slug':x['slug'],'title':clean(x['name']),'kind':kind,'categories':cat,'collections':coll,
      'medium':medium,'size':size,'price':money(pr['price']),'regularPrice':money(pr['regular_price']),'salePrice':money(pr['sale_price']) if x['on_sale'] else None,'onSale':x['on_sale'],
      'priceMin':min(prices),'priceMax':max(prices),'currency':pr['currency_code'],'inStock':x['is_in_stock'],
      'descriptionHtml':desc,'description':text,'variants':vars_,
      'attributes':[{'name':a['name'],'terms':[clean(t['name']) for t in a['terms']]} for a in x['attributes']],
      'images':[{'src':i['src'],'file':os.path.splitext(os.path.basename(i['src']))[0],'alt':''} for i in x['images']],
      'permalink':x['permalink'],'dateModified':lastmod.get(x['permalink'],''),'newestRank':order.index(x['id']) if x['id'] in order else 999})
os.makedirs('../src/data',exist_ok=True)
json.dump(out,open('../src/data/products.json','w'),indent=1,ensure_ascii=False)
import collections
print(collections.Counter(o['kind'] for o in out)); print({k:sum(1 for o in out if k in o['collections']) for k in C})
print([o['title'] for o in out if not o['collections'] and o['kind']!='sticker'])
print(out[0]['medium'],out[0]['size'],out[13]['variants'],out[13]['medium'])
print(sum(1 for o in out if o['onSale']),'on sale')
