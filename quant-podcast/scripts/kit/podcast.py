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
    model=WhisperModel(str(base/'models/tiny.en'),device='cpu',compute_type='int8',cpu_threads=4)
    with out.open('x',encoding='utf8') as f:
        for i,x in enumerate(model.transcribe(str(video),language='en')[0],1):
            print(i,stamp(x.start)+' --> '+stamp(x.end),x.text.strip(),'','',sep='\n',end='',file=f)
def frames(d):
    folder=d/'slides'
    folder.mkdir()
    with (folder/'scene.log').open('wb') as log:
        run('ffmpeg','-nostdin','-i',d/'video.mp4','-vf',"select='gt(scene,0.3)',showinfo",'-fps_mode','vfr','-q:v','2','-pix_fmt','yuvj420p',folder/'slide_%03d.jpg',stderr=log)
    pictures=list(folder.glob('slide_*.jpg'))
    if not 8<=len(pictures)<=200:
        for f in pictures:f.unlink()
        duration=float(sp.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',d/'video.mp4']))
        with (folder/'scene.log').open('wb') as log:
            run('ffmpeg','-nostdin','-i',d/'video.mp4','-vf',f'fps=1/{max(1,int(duration/60))},showinfo','-q:v','2','-pix_fmt','yuvj420p',folder/'slide_%03d.jpg',stderr=log)
    times=re.findall(r'pts_time:([0-9.]+)',(folder/'scene.log').read_text(errors='replace'))
    save(folder/'frame-map.json',{f'slide_{i:03}.jpg':float(t) for i,t in enumerate(times,1)})
def fetch(d,url,speakers):
    if not url:sys.exit('请给出 URL')
    speakers = speakers or '主持人和嘉宾待根据原片确认'
    d.mkdir(parents=True,exist_ok=False)
    args=[py,'-m','yt_dlp','--ignore-config','--no-playlist','--js-runtimes','node','--no-cache-dir','--write-auto-subs','--write-subs','--sub-langs','en-orig','--sub-format','vtt/srt/best','--convert-subs','srt','--write-info-json','-f','bestvideo[height<=360][ext=mp4]+bestaudio[ext=m4a][language^=en]/bestvideo[height<=360][ext=mp4]+bestaudio[ext=m4a][language=?en]/best[height<=360][ext=mp4][language=?en]','-o','video.%(ext)s']
    if (server/'build/generate_once.js').exists():args+=['--extractor-args',f'youtubepot-bgutilscript:server_home={server}']
    result=sp.run([*args,'--',url],cwd=d,stderr=sp.PIPE,text=True)
    if result.returncode:
        if 'Unable to download video subtitles' not in result.stderr:sys.exit(result.stderr[-1500:])
        print('字幕源不可用，下载视频后使用本地英文转写。',flush=True)
        for f in d.glob('video.en*.srt'): f.rename(f.with_suffix('.failed'))
        run(*args,'--no-write-subs','--no-write-auto-subs','--',url,cwd=d)
    info=d/'video.info.json'
    m=json.loads(info.read_text(encoding='utf8'))
    meta={k:m.get(k) for k in ('id','title','channel','upload_date','duration','chapters')}
    meta.update(speakers=speakers,caption_source='YouTube English original captions' if (d/'video.en-orig.srt').exists() else 'YouTube English subtitles')
    info.unlink()
    sub=d/'video.en.srt'
    if not sub.exists() and (d/'video.en-orig.srt').exists():(d/'video.en-orig.srt').rename(sub)
    if not sub.exists():
        retry=[py,'-m','yt_dlp','--ignore-config','--no-playlist','--js-runtimes','node','--no-cache-dir','--skip-download','--write-auto-subs','--write-subs','--sub-langs','en','--sub-format','srt/vtt/best','--convert-subs','srt','-o','video.%(ext)s','--',url]
        sp.run(retry,cwd=d)
    if not sub.exists() or not sub.stat().st_size:
        if sub.exists():sub.rename(d/'empty-subtitle.txt')
        meta['caption_source']='Local faster-whisper tiny.en'
        save(d/'episode.json',meta)
        asr(d/'video.mp4',sub)
    if not sub.is_file() or '-->' not in sub.read_text(encoding='utf8'):sys.exit('缺少有效字幕')
    save(d/'episode.json',meta)
def static_cover(d):
    from PIL import Image, ImageChops, ImageStat
    files=sorted((d/'slides').glob('slide_*.jpg'))
    if len(files)<5:return False
    ref=None
    for f in files:
        with Image.open(f) as im: thumb=im.convert('RGB').resize((64,36))
        if ref is None:ref=thumb
        if sum(ImageStat.Stat(ImageChops.difference(ref,thumb)).mean)/3>1.0:return False
    return True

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
        import faster_whisper
        if not (base/'models/tiny.en/model.bin').is_file(): sys.exit('Missing tiny.en')
        if not (server/'build/generate_once.js').is_file(): sys.exit('Missing bgutil build')
        print('Skill dependencies OK')
        return
    d=Path(a.folder).resolve()
    if a.action=='asr':
        asr(d,d.with_suffix('.whisper.srt'))
        return
    if a.action=='fetch':
        from urllib.parse import urlsplit,parse_qs
        u=urlsplit(a.url or '')
        host=(u.hostname or '').lower()
        if u.scheme not in ('https','http') or host not in {'www.youtube.com','youtube.com','m.youtube.com','music.youtube.com','youtu.be','www.youtube-nocookie.com'}:
            sys.exit('需要单集 YouTube 链接')
        parts=u.path.strip('/').split('/')
        vid=parts[0] if host=='youtu.be' else (parts[1] if len(parts)==2 and parts[0] in ('embed','live','shorts') else parse_qs(u.query).get('v',[''])[0])
        if not re.fullmatch(r'[A-Za-z0-9_-]{11}',vid):sys.exit('需要单集视频 ID')
        d=d/('yt-'+vid)
        print('Episode:',d,flush=True)
        if d.exists():
            if d.is_symlink() or not (d/'episode.json').is_file():sys.exit('目录已有文件，请检查并使用其他输出目录')
            if json.loads((d/'episode.json').read_text(encoding='utf8'))['id']!=vid:sys.exit('已有目录 ID 不符')
            if (d/'LECTURE-NOTES.zh.md').exists():
                print('已有稿件，先核验，切勿覆盖。')
                return
        else:fetch(d,'https://www.youtube.com/watch?v='+vid,a.speakers)
    m=json.loads((d/'episode.json').read_text(encoding='utf8'))
    shared=['--title',m['title'],'--video-url','https://www.youtube.com/watch?v='+m['id'],'--duration',clock(m['duration'])]
    if a.action=='finish':
        note=d/'LECTURE-NOTES.zh.md'
        script('trim-anchors',note,'--mode','podcast')
        script('strip-ads',note)
        extra=['--anchor-min','1','--anchor-max','1'] if static_cover(d) else []
        if extra:print('Static artwork: exactly one cover required.')
        script('verify-output',d,'--mode','podcast','--duration',clock(m['duration']),*extra)
        date=m.get('upload_date') or '00000000'
        script('render-episode-readme','--dir',d,*shared,'--speakers-line',m['speakers'],'--upload-date',f'{date[:4]}-{date[4:6]}-{date[6:]}','--channel',m.get('channel') or 'YouTube')
        with (d/'README.md').open('a',encoding='utf8') as f:f.write('\n[英文逐字稿](transcript.en.md) · [本地视频](video.mp4)\n')
        return
    script('transcript',d)
    script('deroll',d/'video.en.srt','-o',d/'clean.txt')
    if not (d/'slides/frame-map.json').exists():
        if (d/'slides').exists(): (d/'slides').rename(d/('slides-incomplete-'+os.urandom(4).hex()))
        frames(d)
    script('build_index',d,m['id'],'video')
    with (d/'prompt.txt').open('wb') as f:
        script('render-prompt',*shared,'--speakers',m['speakers'],'--work-dir',d,'--srt-path',d/'video.en.srt','--index-path',d/'INDEX.md','--slide-count',len(list((d/'slides').glob('*.jpg'))),'--output-path',d/'LECTURE-NOTES.zh.md',stdout=f)
    if static_cover(d):
        with (d/'prompt.txt').open('a',encoding='utf8') as out:out.write('\n画面检测为静态封面，本集只嵌 1 张封面，替代讲稿模板中的 5–15 张规定。\n')
    print('继续读取 clean.txt、INDEX.md 和 prompt.txt，写完整中文稿并执行 finish。')
if __name__=='__main__': main()
