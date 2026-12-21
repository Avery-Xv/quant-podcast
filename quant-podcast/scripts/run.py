"""Run from any workspace with the private interpreter created at installation."""
import os,subprocess,sys
from pathlib import Path
# Local runtime integration; preserve explicit caller cache configuration.
if sys.platform == 'darwin':
    dirs = ['/opt/homebrew/opt/node@24/bin', '/opt/homebrew/bin']
    os.environ['PATH'] = os.pathsep.join([d for d in dirs if Path(d).is_dir()] + [os.environ.get('PATH', '')])
os.environ.setdefault('XDG_CACHE_HOME', str(Path.cwd()/'.cache'/'quant-podcast'))
os.environ.setdefault('NODE_USE_SYSTEM_CA', '1')
k=Path(__file__).resolve().parent/'kit'
p=k/'.venv'/('Scripts/python.exe' if os.name=='nt' else 'bin/python')
if sys.argv[1:2] in (['research'],['research-check']):
    sys.exit(subprocess.call([sys.executable,'-X','utf8',str(k.parent/'research.py'),*sys.argv[1:]]))
if not p.exists():sys.exit('先用 Python 3.13 运行 '+str(k.parent.parent/'install_codex.py'))
os.umask(0o077)
sys.exit(subprocess.call([str(p),'-X','utf8',str(k.parent/'discover.py' if sys.argv[1:2] in (['scan'],['update'],['finish'],['attach'],['index']) else k/'podcast.py'),*sys.argv[1:]]))
