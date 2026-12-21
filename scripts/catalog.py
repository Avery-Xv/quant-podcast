"""Build library views from one registry; never infer that a transcript has been read."""
from pathlib import Path
import argparse,json,os
ROOT=Path(__file__).resolve().parents[1]
def write(path,text):
 p=ROOT/path;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text+'\n',encoding='utf8')
def label(s):return s.replace('|','／').replace('\n',' ').replace('[','').replace(']','')
def main():
 parser=argparse.ArgumentParser();parser.add_argument('--mark-read');parser.add_argument('--mark-unread');args=parser.parse_args()
 reg=ROOT/'library/registry.json';data=json.loads(reg.read_text());items=data['episodes']
 for key,state in [(args.mark_read,'read'),(args.mark_unread,'unread')]:
  if key:
   matches=[x for x in items if x['id']==key or x['path'].split('/')[-1]==key]
   if len(matches)!=1:parser.error('节目 ID 或目录名不存在或不唯一')
   matches[0]['reading_status']=state
 if args.mark_read or args.mark_unread:reg.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
 items.sort(key=lambda x:x['published'],reverse=True)
 def row(x,base):
  folder=ROOT/x['path'];rel=os.path.relpath(folder,ROOT/base)
  links=[]
  for name,title in [('LECTURE-NOTES.zh.md','中文讲稿'),('SUMMARY.zh.md','中文摘要'),('transcript.en.md','英文'),('RESEARCH.md','研究笔记')]:
   if (folder/name).is_file():links.append(f'[{title}]({rel}/{name})')
  status={'unread':'待读','read':'已读','unknown':'未记录'}[x['reading_status']]
  material='完整译稿' if x['materials']=='full-transcript' else '摘要＋研究笔记'
  return f'|{x["published"]}|[{label(x["title"])}]({rel}/)|{status}|{material}|'+ ' · '.join(links)+'|'
 header=['|日期|节目|阅读状态|资料状态|阅读入口|','|---|---|---|---|---|']
 write('library/README.md','\n'.join(['# 全部播客','',f'共 {len(items)} 期。所有节目只存一份，新旧内容统一管理。','', '[返回首页](../README.md) · [新增待读](../inbox/README.md) · [候选区](../candidates/README.md)','','“未记录”表示尚未登记阅读状态，不表示已读。资料完整度与阅读状态分别管理。','',*header,*[row(x,'library') for x in items]]))
 unread=[x for x in items if x['reading_status']=='unread']
 write('inbox/README.md','\n'.join(['# 新增待读','',f'当前 {len(unread)} 期。这是阅读队列，文件统一存放在 library，不复制到这里。','', '[返回首页](../README.md) · [全部播客](../library/README.md) · [候选区](../candidates/README.md)','','读完后告诉助手“把某期标为已读”，即可移出队列，节目资料仍保留在统一库。','',*header,*[row(x,'inbox') for x in unread]]))
 candidate=json.loads((ROOT/'candidates/candidates.json').read_text());known={x['id'] for x in items if x['id']};byid={x['id']:x for x in candidate['candidates']}
 selected=[x for x in candidate['selected'] if x['id'] not in known]
 lines=['# 候选区','','已发现、尚未收录的节目。选择后直接归入统一 library，并加入新增待读队列。','', '[返回首页](../README.md) · [新增待读](../inbox/README.md) · [全部播客](../library/README.md)','','本轮补查：2026-08-14 至 2026-12-21；依据官方简介和章节初筛，尚未逐集精听。','']
 for tier in ['优先','备选']:
  choices=[x for x in selected if x['tier']==tier];lines += [f'## {tier}（{len(choices)} 期）','','|日期|节目|入选理由|','|---|---|---|']
  for x in choices:
   r=byid[x['id']];lines.append(f'|{r["date"]}|[{label(x["title"])}](https://www.youtube.com/watch?v={x["id"]})|{label(x["rationale"])}|')
  lines+=['']
 lines+=['[完整扫描清单与筛选说明](SCAN-2026-12-21.md)','','候选项收录后会从本页自动隐藏；历史扫描记录保留供追溯。']
 write('candidates/README.md','\n'.join(lines))
 notes=[x for x in items if (ROOT/x['path']/'RESEARCH.md').is_file()]
 write('RESEARCH-CATALOG.md','\n'.join(['# 研究笔记','','[返回首页](README.md) · [全部播客](library/README.md)','','以下为现有研究笔记。材料观点、研究假设和实证结果须分别判断；本次生成的六份笔记尚未回测。','',*[f'- {x["published"]} [{label(x["title"])}]({x["path"]}/RESEARCH.md)' for x in notes]]))
 write('README.md','\n'.join(['# 量化播客库','','## 从这里开始','','|入口|用途|','|---|---|',f'|[候选区](candidates/README.md)|{len(selected)} 期推荐候选，决定下一批收录什么|',f'|[新增待读](inbox/README.md)|{len(unread)} 期已收录、待阅读的节目|',f'|[全部播客](library/README.md)|{len(items)} 期统一存放，不再区分新库和旧库|',f'|[研究笔记](RESEARCH-CATALOG.md)|{len(notes)} 份现有研究笔记|','','候选 → 收录到统一库 → 加入待读 → 标为已读。每期只有一份资料，阅读状态和译稿完成度分别记录。','','新增三期目前是“中文摘要＋研究笔记”；补充的 Ori Ben-Akiva 一期已有中文讲稿。旧库 83 期阅读状态未记录，不默认已读。','','## 安装与维护','','- [独立技能与安装说明](quant-podcast/INSTALL.md)：不依赖 AE，不调用第三方翻译 API。','- 视频和模型由 Git LFS 管理，克隆前安装 Git LFS，克隆后执行 `git lfs pull`。','- [项目维护约定](AGENTS.md)：新增节目、候选更新和阅读状态维护。','- tools/legacy 保留原项目工具；docs/history 与 docs/verification 保存历史目录和验收记录。','','节目及字幕权利归原权利人；收录不为第三方内容额外授予开源许可。']))
 print(f'Catalog updated: {len(items)} episodes, {len(unread)} unread, {len(selected)} candidates, {len(notes)} research notes')
if __name__=='__main__':main()
