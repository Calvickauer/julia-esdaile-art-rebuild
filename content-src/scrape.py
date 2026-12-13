import json, time, subprocess, os, re, sys
os.chdir('/workspace/julia-esdaile-art/content-src')
UA='Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36'
def get(url, out=None):
    args=['curl','-sS','-L','-A',UA,'--max-time','60','-w','\n%{http_code} %{size_download} %{time_total} %{url_effective}']
    r=subprocess.run(args+[url],capture_output=True)
    body=r.stdout
    tail=body.rsplit(b'\n',1)
    meta=tail[-1].decode().split(' ')
    data=tail[0]
    if out: open(out,'wb').write(data)
    time.sleep(0.25)
    return data, int(meta[0]), int(meta[1]), float(meta[2])
p=json.load(open('products-p1.json'))
os.makedirs('variations',exist_ok=True); os.makedirs('html',exist_ok=True)
# ordered by date desc
d,_,_,_=get('https://juliaesdaileart.com/wp-json/wc/store/v1/products?per_page=100&orderby=date&order=desc&_fields=id')
json.dump([x['id'] for x in json.loads(d)], open('order-date-desc.json','w'))
for x in p:
    for v in x['variations']:
        f=f"variations/{v['id']}.json"
        if not os.path.exists(f): get(f"https://juliaesdaileart.com/wp-json/wc/store/v1/products/{v['id']}", f)
print('variations done')
log={}
pages=['https://juliaesdaileart.com/','https://juliaesdaileart.com/about-me/','https://juliaesdaileart.com/contact/','https://juliaesdaileart.com/events/','https://juliaesdaileart.com/homepage/','https://juliaesdaileart.com/julia-esdaile-art/refund_returns/','https://juliaesdaileart.com/shop/','https://juliaesdaileart.com/cart/']
for f in ['wp-sitemap-posts-post-1.xml','wp-sitemap-taxonomies-category-1.xml','wp-sitemap-taxonomies-product_cat-1.xml']:
    pages+=re.findall('<loc>([^<]*)',open(f).read())
pages+=[x['permalink'] for x in p]
for u in pages:
    slug=re.sub('[^a-z0-9]+','_',u.replace('https://juliaesdaileart.com',''))or 'home'
    d,code,size,t=get(u,f'html/{slug}.html')
    log[u]={'file':f'html/{slug}.html','status':code,'bytes':size,'time':t}
json.dump(log,open('html-log.json','w'),indent=1)
print('html done', len(log))
