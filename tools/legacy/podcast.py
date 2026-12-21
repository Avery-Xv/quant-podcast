"""Portable English YouTube podcast workflow. Python 3.13."""
import os,sys,json,subprocess as sp,shutil,hashlib,re,math,argparse
from pathlib import Path
os.umask(0o077)
base=Path(__file__).resolve().parent
scripts=base/'scripts'
server=base/'vendor/bgutil/server'
py=sys.executable
def run(*args,**kw):
    return sp.run(list(map(str,args)),check=True,**kw)
def script(name,*args,**kw):
    run(py,'-B','-X','utf8',scripts/(name+'.py'),*args,**kw)
def save(f,obj):
    f.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
def clock(t):
    n=math.ceil(float(t))
    return f'{n//3600}:{n//60%60:02}:{n%60:02}'
def asr(video,out):
    from faster_whisper import WhisperModel
    def stamp(t):
        s,ms=divmod(round(t*1000),1000)
        return f'{s//3600:02}:{s//60%60:02}:{s%60:02},{ms:03}'
    model=WhisperModel(str(base/'podcast-to-zh/scripts/kit/models/tiny.en'),device='cpu',compute_type='int8',cpu_threads=4)
    with out.open('x',encoding='utf8') as f:
        for i,x in enumerate(model.transcribe(str(video),language='en')[0],1):
            print(i,stamp(x.start)+' --> '+stamp(x.end),x.text.strip(),'','',sep='\n',end='',file=f)
def frames(d):
    folder=d/'slides'
    folder.mkdir()
    with (folder/'scene.log').open('wb') as log:
        run('ffmpeg','-nostdin','-i',d/'video.mp4','-vf',"select='gt(scene,0.3)',showinfo",'-fps_mode','vfr','-q:v','2',folder/'slide_%03d.jpg',stderr=log)
    pictures=list(folder.glob('slide_*.jpg'))
    if not 8<=len(pictures)<=200:
        for f in pictures:f.unlink()
        duration=float(sp.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',d/'video.mp4']))
        with (folder/'scene.log').open('wb') as log:
            run('ffmpeg','-nostdin','-i',d/'video.mp4','-vf',f'fps=1/{max(1,int(duration/60))},showinfo','-q:v','2',folder/'slide_%03d.jpg',stderr=log)
    times=re.findall(r'pts_time:([0-9.]+)',(folder/'scene.log').read_text(errors='replace'))
    save(folder/'frame-map.json',{f'slide_{i:03}.jpg':float(t) for i,t in enumerate(times,1)})
def fetch(d,url,speakers):
    if not url or not speakers:sys.exit('请给出 URL 和 --speakers')
    d.mkdir(parents=True,exist_ok=False)
    args=[py,'-m','yt_dlp','--ignore-config','--no-playlist','--js-runtimes','node','--no-cache-dir','--write-auto-subs','--write-subs','--sub-langs','en,en-orig','--sub-format','srt/vtt/best','--convert-subs','srt','--write-info-json','-f','bestvideo[height<=720][ext=mp4]+bestaudio[ext=m4a]/best[height<=720][ext=mp4]','-o','video.%(ext)s']
    if (server/'build/generate_once.js').exists():args+=['--extractor-args',f'youtubepot-bgutilscript:server_home={server}']
    run(*args,'--',url,cwd=d)
    info=d/'video.info.json'
    m=json.loads(info.read_text(encoding='utf8'))
    meta={k:m.get(k) for k in ('id','title','channel','upload_date','duration','chapters')}
    meta.update(speakers=speakers,caption_source='YouTube English subtitles')
    info.unlink()
    sub=d/'video.en.srt'
    if not sub.exists() and (d/'video.en-orig.srt').exists():(d/'video.en-orig.srt').rename(sub)
    if not sub.exists():
        meta['caption_source']='Local faster-whisper tiny.en'
        save(d/'episode.json',meta)
        asr(d/'video.mp4',sub)
    save(d/'episode.json',meta)
def main():
    p=argparse.ArgumentParser()
    p.add_argument('action',choices=['check','integrity','fetch','prepare','finish','asr'])
    p.add_argument('folder',nargs='?',default='example')
    p.add_argument('url',nargs='?')
    p.add_argument('--speakers')
    a=p.parse_args()
    if a.action=='integrity':
        count=0
        for line in (base/'SHA256SUMS').read_text(encoding='utf8').splitlines():
            sha,name=line.split('  ',1)
            with (base/name).open('rb') as f:
                if hashlib.file_digest(f,'sha256').hexdigest()!=sha:sys.exit('文件不一致 '+name)
            count+=1
        print('Verified',count,'files')
        return
    if a.action=='check':
        for name in ['node','ffmpeg','ffprobe']:
            print(name,shutil.which(name),flush=True)
            run(name,'--version' if name=='node' else '-version',stdout=sp.DEVNULL)
        run(py,'-m','yt_dlp','--version')
        script('verify-output','--check-deps')
        print('bgutil compiled:',(server/'build/generate_once.js').is_file())
        script('verify-output',base/'example','--mode','podcast','--duration','0:35:59')
        return
    d=Path(a.folder).resolve()
    if a.action=='asr':
        asr(d,d.with_suffix('.whisper.srt'))
        return
    if a.action=='fetch':fetch(d,a.url,a.speakers)
    m=json.loads((d/'episode.json').read_text(encoding='utf8'))
    shared=['--title',m['title'],'--video-url','https://www.youtube.com/watch?v='+m['id'],'--duration',clock(m['duration'])]
    if a.action=='finish':
        note=d/'LECTURE-NOTES.zh.md'
        script('trim-anchors',note,'--mode','podcast')
        script('strip-ads',note)
        script('verify-output',d,'--mode','podcast','--duration',clock(m['duration']))
        date=m.get('upload_date') or '00000000'
        script('render-episode-readme','--dir',d,*shared,'--speakers-line',m['speakers'],'--upload-date',f'{date[:4]}-{date[4:6]}-{date[6:]}','--channel',m.get('channel') or 'YouTube')
        with (d/'README.md').open('a',encoding='utf8') as f:f.write('\n[英文逐字稿](transcript.en.md) · [本地视频](video.mp4)\n')
        return
    script('transcript',d)
    script('deroll',d/'video.en.srt','-o',d/'clean.txt')
    if not (d/'slides').exists():frames(d)
    script('build_index',d,m['id'],'video')
    with (d/'prompt.txt').open('wb') as f:
        script('render-prompt',*shared,'--speakers',m['speakers'],'--work-dir',d,'--srt-path',d/'video.en.srt','--index-path',d/'INDEX.md','--slide-count',len(list((d/'slides').glob('*.jpg'))),'--output-path',d/'LECTURE-NOTES.zh.md',stdout=f)
    print('请让本地可读文件的 AI 按 prompt.txt 生成中文稿，再执行 finish。')
if __name__=='__main__': main()
