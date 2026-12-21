"""Prepare evidence for Codex and validate the completed Markdown against its episode."""
import re,json,sys,os
from pathlib import Path
os.umask(0o077)
sections=['访谈证据','A 股研究假设','因子与数据','模型与对照实验','风险与否决条件']
def seconds(stamp):
    parts=list(map(int,stamp.split(':')))
    if any(v>59 for v in parts[1:]):raise ValueError('无效时间 '+stamp)
    return sum(x*60**n for n,x in enumerate(reversed(parts)))
def source(d):
    en=(d/'transcript.en.md').read_text(encoding='utf8')
    # Research-only episodes may have a clearly named summary, never a fake full transcript.
    chinese=d/'LECTURE-NOTES.zh.md'
    if not chinese.is_file():chinese=d/'SUMMARY.zh.md'
    if not chinese.is_file():sys.exit('缺少中文讲稿或明确标注的 SUMMARY.zh.md')
    zh=chinese.read_text(encoding='utf8')
    meta=json.loads((d/'episode.json').read_text(encoding='utf8')) if (d/'episode.json').exists() else {}
    match=re.search(r'(?:youtu\.be/|youtube\.com/watch\?v=)([\w-]{11})',en[:2500])
    vid=meta.get('id') or (match[1] if match else '')
    if match and match[1]!=vid:sys.exit('英文稿与节目 ID 不一致')
    if not en.strip() or not zh.strip():sys.exit('缺少可用的双语稿')
    marks=re.findall(r'(?m)^##\s+\[(\d+(?::\d\d){1,2})\]',en)
    if not marks:sys.exit('需要带时间戳的英文逐字稿，请先核对原始材料')
    clean=d/'clean.txt'
    if clean.is_file():marks+=re.findall(r'(?m)^\[(\d+:\d\d:\d\d)\]',clean.read_text(encoding='utf8'))
    return vid,{seconds(t) for t in marks},meta.get('duration')
def prepare(d):
    vid,marks,duration=source(d)
    print((Path(__file__).parent/'research-guide.md').read_text(encoding='utf8'))
    print('来源',vid or '本地逐字稿','时长（秒）',duration,'可引用时间数',len(marks))
    print('现有笔记请先审阅并保留原稿' if (d/'RESEARCH.md').exists() else '请由当前 Codex 写入',d/'RESEARCH.md')
    print('示例定位格式',link(vid,min(marks)))
def link(vid,n):
    label=f'{n//60:02}:{n%60:02}'
    url=f'https://www.youtube.com/watch?v={vid}&t={n}s' if vid else 'transcript.en.md'
    return f'[{label}]({url})'
def check(d):
    vid,marks,duration=source(d)
    f=d/'RESEARCH.md'
    if not f.is_file():sys.exit('缺少 RESEARCH.md。先运行 research 并完成研究笔记。')
    s=f.read_text(encoding='utf8')
    if re.search(r'(?i)\b(?:TODO|TBD|FIXME)\b|待补充|待填写|@+\d+@+|\{\{[^}]+\}\}',s):sys.exit('存在未填写占位符')
    parts=re.split(r'(?m)^## ([^\n]+)\n',s)
    bodies=dict(zip(parts[1::2],parts[2::2]))
    for key in sections:
        if len(re.findall('[一-鿿]',bodies.get(key,'')))<35:sys.exit('缺少实质内容：'+key)
    refs=set()
    for stamp,url in re.findall(r'\[(\d+(?::\d\d){1,2})\]\(([^)]+)\)',bodies[sections[0]]):
        n=seconds(stamp)
        if n not in marks or (duration and n>=duration) or link(vid,n)!=f'[{stamp}]({url})':sys.exit('引用时间或节目不匹配：'+stamp)
        refs.add(n)
    if len(refs)<3:sys.exit('访谈证据至少需要三个独立时间点')
    for key,terms in [(1,['待验证']),(2,['数据','可用']),(3,['基线','样本外','指标']),(4,['泄漏','成本','否决'])]:
        for term in terms:
            if term not in bodies[sections[key]]:sys.exit(sections[key]+' 需明确 '+term)
    print('RESEARCH PASS',len(refs),'个有效时间点',len(re.findall('[一-鿿]',s)),'汉字')
if __name__=='__main__':
    if len(sys.argv)!=3 or sys.argv[1] not in ('research','research-check'):sys.exit('research | research-check DIR')
    (prepare if sys.argv[1]=='research' else check)(Path(sys.argv[2]).resolve())
