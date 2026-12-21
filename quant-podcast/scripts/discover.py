"""Read official Atom feeds. All account and translation work stays outside the downloader."""
import argparse,sys,os,json,re,hashlib,subprocess,tempfile,datetime as dt
import xml.etree.ElementTree as ET
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import requests
import research
os.umask(0o077)
here=Path(__file__).resolve().parent
ID=r'[A-Za-z0-9_-]{11}'
UTC=dt.timezone.utc
topics={
'量价与微观结构':(30,r'order flow|order book|price impact|microstructure|mean reversion|momentum|liquidity|market mak\w+|market depth|high.frequency|hft|low.latency|price action|statistical arbitrage'),
'模型训练':(25,r'feature engineering|machine learning|overfitting|backtest\w*|deep learning|neural network\w*|quant models?|out.of.sample|training data|model training|prediction model\w*|causal inference'),
'财务与选股':(20,r'earnings|accounting|financial statements?|fundamental\w*|valuation|cash flows?|profitability|systematic equity|quant equity|stock selection|equity factors?|analyst estimates?|balance sheet'),
'另类数据':(15,r'alternative data|alt data|sentiment|nlp|satellite|web scraping|natural language|textual|news data|credit card|transcripts?|llms?|text data'),
'组合与风险':(10,r'factor exposures?|factor bets?|factor investing|risk models?|risk management|portfolio construction|crowding|tracking error|active extension|portfolio optimization|market.neutral|risk premia|drawdowns?|quant winter|factor risks?')}
def score(title,desc,age):
    text=title+' '+re.sub(r'https?://\S+',' ',desc[:2500])
    hits={}; value=0
    for cat,(weight,rx) in topics.items():
        words=sorted(set(re.findall(r'\b(?:'+rx+r')\b',text.lower())))
        if words:
            hits[cat]=words
            value+=weight*min(1,len(words)/3)
    fresh=10 if age<=7 else 6 if age<=14 else 3 if age<=30 else 0
    return (min(100,round(40+0.6*value+fresh+min(25,4*sum(map(len,hits.values()))))) if hits else 0),hits
def load(path):return json.loads(path.read_text(encoding='utf8'))
def put(path,data):
    if not isinstance(data,str):data=json.dumps(data,indent=2,ensure_ascii=False)+'\n'
    with tempfile.NamedTemporaryFile('w',encoding='utf8',dir=path.parent,delete=False) as f:f.write(data)
    os.replace(f.name,path)
def collect(pair):
    name,channel=pair
    try:
        if not re.fullmatch(r'UC[\w-]{22}',channel):raise ValueError('channel ID')
        r=requests.get('https://www.youtube.com/feeds/videos.xml',params={'channel_id':channel},timeout=(8,18))
        r.raise_for_status()
        entries=[]
        for node in ET.fromstring(r.content).findall('{*}entry'):
            vid=node.findtext('{*}videoId','')
            if not re.fullmatch(ID,vid) or node.findtext('{*}channelId')!=channel:continue
            title=' '.join(node.findtext('{*}title','').split())
            entries.append(dict(id=vid,title=title,channel=name,published=node.findtext('{*}published'),desc=node.findtext('.//{*}description',''),short='/shorts/' in node.find('{*}link').get('href','')))
        if not entries:raise ValueError('no verified entries')
        return entries,None
    except Exception as exc:return [],name+' '+str(exc)[:230]
def search(term):
    try:
        result=subprocess.run([sys.executable,'-m','yt_dlp','--ignore-config','--no-cache-dir','--flat-playlist','--dump-json','--extractor-args','youtubetab:approximate_date','--','ytsearch15:'+term],capture_output=True,encoding='utf8',timeout=80,check=True)
        rows=[]
        for line in result.stdout.splitlines():
            m=json.loads(line)
            if not m.get('timestamp') or not re.fullmatch(ID,m.get('id','')):continue
            rows.append(dict(id=m['id'],title=' '.join(m['title'].split()),channel=m.get('channel') or 'YouTube',published=dt.datetime.fromtimestamp(m['timestamp'],UTC).isoformat(),desc=m.get('description') or '',short=(m.get('duration') or 0)<600,approximate=True))
        return rows,None if rows else '搜索无可用结果'
    except Exception as exc:return [],'搜索失败 '+type(exc).__name__

def digest(f):
    with f.open('rb') as s:return hashlib.file_digest(s,'sha256').hexdigest()
def records(root):
    for path in sorted(root.glob('yt-*/archive.json')):
        d=path.parent
        rec=load(path)
        if d.name=='yt-'+rec['id'] and (d/'video.mp4').is_file() and all((d/f).is_file() and digest(d/f)==h for f,h in rec['files'].items()):
            yield rec
def esc(text):return re.sub(r'[\[\]<>|\r\n]',' ',text)
def index(root):
    rows=['# 已验收的播客','']
    for rec in sorted(records(root),key=lambda r:r['published'],reverse=True):
        key='yt-'+rec['id']
        rows.append(f"- {rec['published'][:10]} · {rec['channel']} · {rec['score']} 分 · [{esc(rec['title'])}]({key}/LECTURE-NOTES.zh.md) · [英文]({key}/transcript.en.md) · [资料]({key}/README.md)")
        if 'RESEARCH.md' in rec['files']:rows[-1]+=f' · [研究笔记]({key}/RESEARCH.md)'
    put(root/'CATALOG.md','\n'.join(rows)+'\n')
def archive(d):
    meta=load(d/'episode.json')
    if not re.fullmatch(ID,meta['id']) or d.name!='yt-'+meta['id']:sys.exit('Episode ID mismatch')
    notes=(d/'LECTURE-NOTES.zh.md').read_text(encoding='utf8')
    if re.search(r'@+\d+@+|\{\{[A-Z_]+\}\}|待补译',notes):sys.exit('未完成的占位符')
    files=['RESEARCH.md','README.md','transcript.en.md','LECTURE-NOTES.zh.md','video.en.srt','episode.json','INDEX.md']
    if not all((d/f).stat().st_size>0 for f in files+['video.mp4']):sys.exit('缺少产物')
    row=load(d/'candidate.json') if (d/'candidate.json').exists() else {}
    if row and row['id']!=meta['id']:sys.exit('Candidate ID mismatch')
    published=(None if row.get('approximate') else row.get('published')) or dt.datetime.strptime(meta['upload_date'],'%Y%m%d').date().isoformat()
    score0,hits=score(meta['title'],'',999)
    readme=(d/'README.md').read_text(encoding='utf8')
    if '](RESEARCH.md)' not in readme:
        put(d/'README.md',readme.rstrip()+'\n\n[量化研究笔记](RESEARCH.md)\n')
    rec=dict(id=meta['id'],title=meta['title'],channel=meta['channel'],published=published,score=row.get('score',score0),hits=row.get('hits',hits),files={f:digest(d/f) for f in files},verified=dt.datetime.now(UTC).isoformat())
    put(d/'archive.json',rec)
    index(d.parent)
    print('Archived',d)
def scan(a):
    root=Path(a.root).resolve()
    root.mkdir(parents=True,exist_ok=True)
    channels=load(Path(a.channels) if a.channels else here/'channels.json')
    known={} if a.no_seed else load(here/'seed.json')
    if a.library:
        if not Path(a.library).is_dir():sys.exit('旧库路径不存在')
        for f in Path(a.library).glob('*/LECTURE-NOTES.zh.md'):
            m=re.search(r'(?:youtu.be/|youtube.com/watch\?v=)('+ID+')',f.read_text(encoding='utf8')[:3000])
            if m:known[m[1]]=f.parent.name
    for folder in root.glob('yt-*'):
        if folder.is_dir():known.pop(folder.name[3:],None)
    known.update({x['id']:'archived' for x in records(root)})
    now=dt.datetime.now(UTC)
    rows=[];errors=[]; seen=set();counts={}
    with ThreadPoolExecutor(max_workers=4) as pool:
        batches=list(pool.map(collect,channels.items()))
        if a.search:batches.append(search(a.search))
        for entries,err in batches:
            if err:errors.append(err);continue
            for row in entries:
                vid=row['id'];title=row['title'];date=dt.datetime.fromisoformat(row['published'])
                age=(now.date()-date.date()).days
                sc,hits=score(title,row['desc'],age)
                search_text=(title+' '+row.pop('desc')+' '+str(hits)).lower()
                d=root/('yt-'+vid)
                short=row.pop('short')
                if vid in seen:state='同批重复'
                elif vid in known:state='已收录'
                elif date>now or age>=a.days:state='时间窗外'
                elif short or re.search(r'#shorts?\b|\b(trailer|teaser|exclusive first look)\b',title,re.I):state='短片或预告'
                elif a.keyword and a.keyword.lower() not in search_text:state='主题不符'
                elif a.channel and a.channel.casefold()!=row['channel'].casefold():state='其他频道'
                elif d.exists():state='待复核' if (d/'LECTURE-NOTES.zh.md').exists() else '待恢复'
                elif not hits or sc<a.minimum:state='低于阈值'
                else:state='候选'
                seen.add(vid);counts[state]=counts.get(state,0)+1
                rows.append(dict(**row,score=sc,hits=hits,state=state))
    if not rows:sys.exit('无可用频道 '+str(errors))
    if errors:print('部分频道失败',errors,file=sys.stderr)
    rows.sort(key=lambda r:(r['state']=='候选',r['score'],r['published']),reverse=True)
    data=dict(utc=now.isoformat(),days=a.days,minimum=a.minimum,query=a.search,channels=channels,errors=errors,counts=counts,items=rows)
    put(root/'latest.json',data)
    md=['# 量化播客候选', '',f"扫描于 {data['utc']} · 最近 {a.days} 个 UTC 日 · 最低 {a.minimum} 分。分数反映题目和简介与研究兴趣的匹配程度。", '', ' · '.join(f'{k} {v}' for k,v in counts.items()),*errors,'','| 日期 | 频道 | 节目 | 分 | 状态 | 依据 |','|---|---|---|---:|---|---|']
    for r in rows:
        tags='；'.join(k+'（'+', '.join(v)+'）' for k,v in r['hits'].items())
        md.append(f"|{r['published'][:10]}{'（估）' if r.get('approximate') else ''}|{esc(r['channel'])}|[{esc(r['title'])}](https://www.youtube.com/watch?v={r['id']})|{r['score']}|{r['state']}|{tags}|")
    put(root/'LATEST.md','\n'.join(md)+'\n')
    print(counts,errors)
    eligible=[r for r in rows if r['state']=='候选']
    for r in eligible[:10]:print(r['id'],r['score'],r['title'])
    if a.action=='update':
        failures=[]
        for r in eligible[:a.limit]:
            d=root/('yt-'+r['id'])
            try:runkit('fetch',root,'https://www.youtube.com/watch?v='+r['id'])
            except subprocess.CalledProcessError:
                print('DOWNLOAD_FAILED',r['id'],file=sys.stderr)
                failures.append(r['id'])
                continue
            put(d/'candidate.json',r)
            print('TRANSLATE',d)
        if failures:sys.exit('Failed: '+str(failures))
def runkit(*args):subprocess.run([sys.executable,'-X','utf8',str(here/'kit/podcast.py'),*map(str,args)],check=True)
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('action',choices=['scan','update','finish','attach','index'])
    p.add_argument('root',nargs='?',default='quant-podcasts')
    for name,default in [('days',30),('minimum',65),('limit',1)]:p.add_argument('--'+name,type=int,default=default)
    for name in ['channels','keyword','channel','library','search']:p.add_argument('--'+name)
    p.add_argument('--no-seed',action='store_true')
    a=p.parse_args()
    if a.days<1 or a.limit<1 or not 0<=a.minimum<=100:p.error('invalid days, limit or minimum')
    if a.action in ('finish','attach'):
        d=Path(a.root).resolve()
        research.check(d)
        if a.action=='finish':
            runkit('finish',a.root)
        else:
            if not (d/'archive.json').exists():sys.exit('attach 仅供已有归档补研究笔记')
            old=load(d/'archive.json')
            if old['id']!=load(d/'episode.json')['id']:sys.exit('节目 ID 已变更')
            for name,h in old['files'].items():
                if name!='RESEARCH.md' and digest(d/name)!=h:sys.exit('其他原件已改变，未写归档：'+name)
        archive(d)
    elif a.action=='index':index(Path(a.root))
    else:scan(a)
