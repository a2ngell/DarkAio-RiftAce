"""Idempotent publishing. Existing downloads never change under a reused version."""
from pathlib import Path
import subprocess
import tempfile
import json

REPO = 'a2ngell/DarkAio-RiftAce'


def gh(*args):
    return subprocess.check_output(['gh',*args],text=True,encoding='utf8').strip()


def main():
    if gh('repo','view','--json','nameWithOwner,isPrivate','--jq',
          'select(.isPrivate) | .nameWithOwner') != REPO:
        raise SystemExit('Expected a private DarkAio-RiftAce repository.')
    if gh('api',f'repos/{REPO}/commits/main','--jq','.sha') != subprocess.check_output(
            ['git','rev-parse','HEAD'],text=True).strip():
        raise SystemExit('The main branch has moved. Skipping this outdated release.')
    tag = Path('dist/tag').read_text().strip()
    binaries = ['builds/darkaio.rplug','builds/darkaio.awareness.rplug']
    extra = ['dist/DarkAio.html','SHA256SUMS']
    title = 'DarkAio RiftAce · '+tag[1:].replace('-aw',' + Awareness ')
    edits = ['--title',title,'--notes-file','dist/notes.md']
    releases = json.loads(gh('release','list','--limit','100','--json','tagName,isDraft'))
    existing = next((r for r in releases if r['tagName']==tag),None)
    if not existing:
        gh('release','create',tag,'--target','main','--draft',*edits,*binaries,*extra)
    elif existing['isDraft']:
        gh('release','upload',tag,'--clobber',*binaries,*extra)
    else:
        with tempfile.TemporaryDirectory() as temp:
            gh('release','download',tag,'-p','*.rplug','-D',temp)
            for filename in binaries:
                f = Path(filename)
                if f.read_bytes() != (Path(temp)/f.name).read_bytes():
                    raise SystemExit('Published plugin bytes changed. Increment the version.')
        gh('release','upload',tag,'--clobber',*extra)
    print(gh('release','edit',tag,'--draft=false','--latest',*edits))


if __name__ == '__main__':
    main()
