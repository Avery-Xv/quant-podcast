"""Render a repo-style transcript from AE's SRT, without reading any reference transcript."""
import sys,os,json,re
from pathlib import Path
os.umask(0o077)
from deroll import parse_srt,dedup_stream

root=Path(sys.argv[1])
meta=json.loads((root/'episode.json').read_text())
def stamp(t):
    return '%d:%02d'%divmod(int(t),60)
tokens=dedup_stream(parse_srt(root/'video.en.srt'))
groups=[]
for word,t in tokens:
    if not groups or t-groups[-1][0]>=30:groups.append((t,[]))
    groups[-1][1].append(word)
s=f"""# {meta['channel']} — {meta['title']}

**Source**: https://www.youtube.com/watch?v={meta['id']}  
**Speakers**: {meta['speakers']}  
**Caption source**: {meta.get('caption_source','English subtitles')}  
**Last timestamp**: {stamp(tokens[-1][1])}  
**Chunks**: {len(groups)} (~30s each)  
**Total words**: {len(tokens):,} (whitespace-separated, including turn markers)

> Automatic captions may mishear names and technical terms. Use the timestamps to check the recording.

---
"""
for t,part in groups:s+=f'\n## [{stamp(t)}]\n\n'+' '.join(part)+'\n'
(root/'transcript.en.md').write_text(s)
print(len(groups),len(tokens),stamp(tokens[-1][1]))
