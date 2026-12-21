"""Install from the unpacked directory with Python 3.13."""
import os,sys,venv,shutil,subprocess as sp
from pathlib import Path
os.umask(0o077)
if sys.version_info[:2]!=(3,13):sys.exit('请使用 Python 3.13 运行 install.py')
root=Path(__file__).resolve().parent
os.chdir(root)
os.environ['npm_config_cache']=str(root/'.venv/npm-cache')
os.environ['npm_config_devdir']=str(root/'.venv/node-gyp')
for tool in ['ffmpeg','ffprobe','node','npm']:
    if not shutil.which(tool):sys.exit('请先安装并加入 PATH  '+tool)
env=root/'.venv'
venv.EnvBuilder(with_pip=True).create(env)
p=env/('Scripts/python.exe' if os.name=='nt' else 'bin/python')
def run(*args,**kwargs):sp.run(list(map(str,args)),check=True,**kwargs)
run(p,'-m','pip','install','-r','requirements.txt' if '--basic' in sys.argv else 'requirements-asr.txt')
run(p,'-m','pip','check')
server=root/'vendor/bgutil/server'
if '--skip-provider' not in sys.argv:
    run(shutil.which('npm'),'ci','--no-audit','--no-fund',cwd=server)
    run('node','node_modules/typescript/bin/tsc',cwd=server)
run(p,'-X','utf8','podcast.py','check')
print('Python:',p)
