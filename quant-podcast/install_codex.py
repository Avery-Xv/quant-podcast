"""Copy only this skill into Codex's user skill directory, then bootstrap it."""
import os,sys,shutil,subprocess,pathlib
P=pathlib.Path
os.umask(0o077)
src=P(__file__).resolve().parent
target=P(os.environ.get('CODEX_HOME') or P.home()/'.codex').expanduser().resolve()/'skills'/'quant-podcast'
if sys.version_info[:2]!=(3,13):sys.exit('需 Python 3.13')
for tool in ('node','npm','ffmpeg','ffprobe'):
    if not shutil.which(tool):sys.exit('请先安装并加入 PATH: '+tool)
backup=None
if '--upgrade' in sys.argv and target!=src and target.exists():
    if target.is_symlink() or not (target/'SKILL.md').is_file() or 'name: quant-podcast' not in (target/'SKILL.md').read_text(encoding='utf8'):
        sys.exit('目标不是可升级的 quant-podcast，未修改')
    if target in src.parents:sys.exit('请从安装目录以外的解压包执行升级')
    import datetime
    backup=target.parent.parent/'skill-backups'/('quant-podcast-'+datetime.datetime.now().strftime('%Y%m%d-%H%M%S-%f'))
    backup.parent.mkdir(parents=True,exist_ok=True)
    target.rename(backup)
    print('Backup',backup,flush=True)
try:
    if target!=src:
        if target.exists():
            if not (target/'SKILL.md').is_file():sys.exit('同名目录非本技能，保留原样')
            for f in src.rglob('*'):
                if not f.is_file() or any(x in f.parts for x in ['.venv','node_modules','__pycache__']):continue
                dest=target/f.relative_to(src)
                if not dest.is_file() or dest.read_bytes()!=f.read_bytes():sys.exit('已安装目录版本不同，未覆盖。请先备份原目录。')
        else:
            shutil.copytree(src,target,ignore=shutil.ignore_patterns('.venv','node_modules','__pycache__','.DS_Store'))
    kit=target/'scripts/kit'
    subprocess.run([sys.executable,'-X','utf8',str(kit/'install.py')],check=True)
    print('Installed',target)
except BaseException:
    if backup is not None:
        if target.exists():target.rename(backup.with_name(backup.name+'-failed'))
        backup.rename(target)
    raise
