import json,re,os,subprocess,collections,html
from html.parser import HTMLParser
os.chdir('/workspace/julia-esdaile-art/content-src')
log=json.load(open('html-log.json'))
class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.title='';s.intitle=False;s.metas={};s.links=[];s.canon=None;s.imgs=[];s.h=collections.Counter();s.ld=[];s.inld=False;s.buf='';s.inputs=[];s.labels=set();s.viewport=None;s.lang=None
    def handle_starttag(s,t,a):
        a=dict(a)
        if t=='html': s.lang=a.get('lang')
        if t=='title': s.intitle=True
        if t=='meta':
            k=a.get('name') or a.get('property')
            if k: s.metas[k]=a.get('content','')
        if t=='link' and a.get('rel')=='canonical': s.canon=a.get('href')
        if t=='a' and a.get('href'): s.links.append(a['href'])
        if t=='img': s.imgs.append(a)
        if re.fullmatch('h[1-6]',t): s.h[t]+=1
        if t=='script' and a.get('type')=='application/ld+json': s.inld=True; s.buf=''
        if t in('input','select','textarea') and a.get('type') not in ('hidden','submit'): s.inputs.append(a)
        if t=='label' and a.get('for'): s.labels.add(a['for'])
    def handle_endtag(s,t):
        if t=='title': s.intitle=False
        if t=='script' and s.inld:
            s.inld=False
            try:
                j=json.loads(s.buf); s.ld.append(j)
            except: s.ld.append('PARSE_ERR')
    def handle_data(s,d):
        if s.intitle: s.title+=d
        if s.inld: s.buf+=d
def ldtypes(ld):
    out=set()
    def walk(o):
        if isinstance(o,dict):
            t=o.get('@type')
            if t: out.update(t if isinstance(t,list) else [t])
            for v in o.values(): walk(v)
        elif isinstance(o,list):
            for v in o: walk(v)
    walk(ld); return sorted(out)
res={}; alllinks=collections.Counter(); allimgs={}
for u,m in log.items():
    if m['status']!=200: res[u]={'status':m['status']}; continue
    s=P(); s.feed(open(m['file'],encoding='utf-8',errors='ignore').read())
    noalt=[i.get('src') or i.get('data-src') for i in s.imgs if not (i.get('alt') or '').strip()]
    unl=[i for i in s.inputs if i.get('id') not in s.labels and not i.get('aria-label')]
    for l in s.links:
        if l.startswith('http') or l.startswith('/'): alllinks[l.split('#')[0]]+=1
    for i in s.imgs:
        src=i.get('src') or i.get('data-src')
        if src and src.startswith('http'): allimgs[src]=i
    res[u]={'status':200,'bytes':m['bytes'],'time':m['time'],'title':html.unescape(s.title.strip()),'desc':s.metas.get('description'),'og:title':s.metas.get('og:title'),'og:image':s.metas.get('og:image'),'twitter':s.metas.get('twitter:card'),'canonical':s.canon,'viewport':s.metas.get('viewport'),'robots':s.metas.get('robots'),'ld':ldtypes(s.ld),'h':dict(s.h),'imgs':len(s.imgs),'noalt':len(noalt),'unlabeled':len(unl),'lang':s.lang}
json.dump(res,open('audit-pages.json','w'),indent=1)
json.dump(list(alllinks),open('all-links.json','w'))
json.dump(allimgs,open('all-page-imgs.json','w'))
print(len(res),'pages', len(alllinks),'links',len(allimgs),'imgs')
for u,r in list(res.items())[:12]: print(u, {k:r.get(k) for k in ['status','bytes','time','title','desc','og:image','canonical','ld','h','imgs','noalt','unlabeled']})
prod=[r for u,r in res.items() if '/product/' in u and r.get('status')==200]
print('products:',len(prod),'no desc',sum(1 for r in prod if not r['desc']),'no og',sum(1 for r in prod if not r['og:image']),'no canon',sum(1 for r in prod if not r['canonical']),'Product LD',sum(1 for r in prod if 'Product' in r['ld']),'h1!=1',sum(1 for r in prod if r['h'].get('h1',0)!=1),'noalt total',sum(r['noalt'] for r in prod),'avg bytes',sum(r['bytes'] for r in prod)//len(prod),'avg t',sum(r['time'] for r in prod)/len(prod))
print('statuses',collections.Counter(r['status'] for r in res.values()))
print('viewport', set(r.get('viewport') for r in res.values()))
