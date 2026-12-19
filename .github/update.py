"""Edit and render a release without publishing. Safe to call from any checkout."""
import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from datetime import date

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument('--note',nargs=3,action='append',metavar=('WHO','KIND','TEXT'),required=True)
parser.add_argument('--source',type=Path,help='Verified DarkAIO checkout')
parser.add_argument('--date',type=date.fromisoformat,default=date.today())
parser.add_argument('--state',default='Keep current')
parser.add_argument('--completion',default='Keep current')
args = parser.parse_args()
source = args.source.resolve() if args.source else None
os.chdir(root)
catalog = Path('catalog.json')
data = json.loads(catalog.read_text(encoding='utf8'))
head = data['releases'][0]
pending = {}
if source:
    # Only read the local verification status. No private metadata goes into the release.
    proof = json.loads(subprocess.check_output([sys.executable,'-B','-c',"""
import json
from tracker import server,ledger
ref=server.git('rev-parse','HEAD')
b=ledger.snapshot()['build'].get(ref[:10],{})
ok=not server.git('status','--porcelain') and b.get('sdk')==server.sdk_key() and b.get('status')==b.get('offline')=='G\u00e7ti'
print(json.dumps(ok))
"""],cwd=source,env={**os.environ,'PYTHONUTF8':'1'}))
    if not proof:
        raise SystemExit('A clean checkout and a matching verification record are required.')
    base = source/'darkaio'
    roster = json.loads((base/'roster.json').read_text(encoding='utf8'))
    if set(roster['champions'])!=set(data['champions']):
        raise SystemExit('Update the champion roster and artwork first.')
    av = re.search(r'pluginVersion\s*=\s*"([\d.]+)"',(base/'awareness/Plugin.cpp').read_text(encoding='utf8'))[1]
    versions = dict(champion=roster['version'],awareness=av)
    for key,rel in [('champion','out/darkaio.rplug'),('awareness','awareness/out/darkaio.awareness.rplug')]:
        src = base/rel
        dst = Path('builds')/src.name
        if versions[key]==head[key]:
            continue  # Keep the published binary even after a local rebuild.
        if not any((who=='Awareness')==(key=='awareness') for who,_,_ in args.note):
            raise SystemExit('Each updated plugin requires a player-facing note.')
        if src.is_symlink() or not src.resolve().is_relative_to(base):
            raise SystemExit('Unexpected plugin path.')
        pending[dst]=src.read_bytes()
    if pending:
        head = dict(**versions,date=args.date.isoformat(),changes=[])
        data['releases'].insert(0,head)
if args.state != 'Keep current' or args.completion != 'Keep current':
    who = args.note[0][0]
    if len(args.note)!=1 or who not in data['status']:
        raise SystemExit('Status changes require exactly one champion note.')
    if args.state != 'Keep current':
        data['status'][who]['state']=args.state
    if args.completion != 'Keep current':
        data['status'][who]['completion']=int(args.completion)
for note in reversed(args.note):
    if note not in head['changes']:
        head['changes'].insert(0,note)
pending[catalog]=(json.dumps(data,ensure_ascii=False,indent=2)+'\n').encode()
old={path:path.read_bytes() for path in pending}
try:
    for path,content in pending.items():
        path.write_bytes(content)
    subprocess.run([sys.executable,'-B','.github/render.py'],check=True)
except BaseException:
    for path,content in old.items():
        path.write_bytes(content)
    subprocess.run([sys.executable,'-B','.github/render.py'],check=True)
    raise
