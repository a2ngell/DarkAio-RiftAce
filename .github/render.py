"""Render only curated player notes. No Git log or source tree input."""
from base64 import b64encode
from datetime import date
from hashlib import sha256
from pathlib import Path
import json
import re

repo = 'https://github.com/a2ngell/DarkAio-RiftAce'
site = Path('.github/site')
out = Path('dist')
out.mkdir(exist_ok=True)
data = json.loads(Path('catalog.json').read_text(encoding='utf8'))
roster = data['champions']
names = {**roster, 'Awareness':'Awareness', 'General':'General'}
types = {'Added':'🟢','Fixed':'🔧','Updated':'🔴','Known issue':'🟠'}
releases = data['releases']
latest = releases[0]
cv, av = latest['champion'],latest['awareness']
tag = f'v{cv}-aw{av}'
base = f'{repo}/releases/download/{tag}'
files = {'darkaio.rplug':cv, 'darkaio.awareness.rplug':av}
notes = {id:[] for id in names}


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def write(path, text):
    Path(path).write_text(text.rstrip()+'\n',encoding='utf8',newline='\n')


def day(r):
    return date.fromisoformat(r['date']).strftime('%d %b %Y')


def safe(text):
    return (isinstance(text,str) and not re.search('[\u011f\u00fc\u015f\u0131\u00f6\u00e7\u011e\u00dc\u015e\u0130\u00d6\u00c7]',text) and 5 <= len(text.strip()) <= 320 and
            not re.search(r'[\r\n<>@{}\\/\[\]]|https?:|github|debug|commit|worktree|ledger|tracker|\.cpp|\.pdb|DA-\d+|\b(?:sha|abi|sdk|ci|build|refactor|agent|worktree|compiler|debug|log)\b|\b[a-f0-9]{8,}\b',text,re.I))


require(set(data)=={'champions','releases','status'} and roster and len(names)==len(roster)+2,'Invalid catalog')
statuses = data['status']
states = {
    'Not playable': ('🔴', 'Do not use this champion in the current release. An update is planned.'),
    'Not recommended': ('🟠', 'Review pending. We recommend waiting for an update.'),
    'Preview': ('🟣', 'Preview only. In-game verification is still pending.'),
    'Ready': ('🟢', 'Verified for this release.')
}
progress = 'Completion tracks ten development and verification steps for the current update. Each step adds 10%. Check the status before playing.'
require(set(statuses) == set(roster), 'Every champion needs a status')
for who,name in roster.items():
    info = statuses[who]
    require(set(info) == {'state','completion'} and info['state'] in states and
            type(info['completion']) is int and info['completion'] in range(0,101,10), 'Invalid status for '+who)
    require(info['state'] != 'Ready' or info['completion'] == 100, 'Ready requires full verification')
    require(re.fullmatch('[A-Za-z0-9]+',who) and re.fullmatch("[A-Za-z0-9 ']+",name),'Invalid champion name')
previous = None
for r in releases:
    require(set(r)=={'date','champion','awareness','changes'} and r['changes'],'Missing release notes')
    pair = []
    for val in (r['champion'],r['awareness']):
        require(re.fullmatch(r'\d+\.\d+\.\d+',val),'Invalid version format')
        pair.append(tuple(map(int,val.split('.'))))
    if previous:
        require(previous[0]>=r['date'] and previous[1]!=pair and
                all(a>=b for a,b in zip(previous[1],pair)),'Newest release must come first')
    previous = r['date'],pair
    for who,kind,text in r['changes']:
        require(who in names and kind in types and safe(text),f'Invalid player note · {who}')
        ver = r['awareness' if who=='Awareness' else 'champion']
        notes[who].append((ver,day(r),kind,text))


def format_note(who,kind,text,link=False):
    name = names[who]
    if link and who!='General':
        path = 'Awareness.md' if who=='Awareness' else f'champions/{who}.md'
        name = f'[{name}]({path})'
    return f'- {types[kind]} **{name}** · {kind} — {text}'


def block(r,link=False):
    return '\n'.join(format_note(*note,link) for note in r['changes'])


def log(who):
    lines = [f'### {types[kind]} {kind}　·　v{ver}　·　{d}\n\n{text}' for ver,d,kind,text in notes[who]]
    return '\n\n'.join(lines) or 'No individual patch notes yet. Check back after the next review.'


def uri(path):
    path = Path(path)
    mime = {'.jpg':'jpeg','.png':'png','.svg':'svg+xml'}[path.suffix]
    return f'data:image/{mime};base64,'+b64encode(path.read_bytes()).decode('ascii')


checks = []
for name,v in files.items():
    b = Path('builds',name).read_bytes()
    require(b[:2]==b'MZ' and v.encode()+b'\0' in b,name+' version mismatch')
    require(b'.pdb' not in b.lower() and b'\\users\\' not in b.lower(),'Private path detected')
    checks.append(sha256(b).hexdigest()+'  '+name)
require({p.name for p in Path('builds').iterdir()} == set(files),'Expected the two release plugins only')
write('SHA256SUMS','\n'.join(checks))
write(out/'tag',tag)
unavailable = [roster[k] for k,d in statuses.items() if d['state']=='Not playable']
warnings = ('**Not playable** · '+', '.join(unavailable)+'\n\n' if unavailable else '') + 'Check the [champion list]('+repo+'#champions) before playing. Champions marked **Not recommended** are awaiting review.'
write(out/'notes.md',f"""## DarkAio RiftAce · {day(latest)}

**Champion {cv}**　·　**Awareness {av}**　·　{len(roster)} champions

{block(latest)}

[Release history]({repo}/blob/main/CHANGELOG.md) · [Champion status]({repo}#champions)

{warnings}

Download **darkaio.rplug** for champions and **darkaio.awareness.rplug** for the standalone overlay.
Open **DarkAio.html** in your browser to search by champion, status or change type.""")
archive = '\n\n'.join(f"## Champion {r['champion']} · Awareness {r['awareness']}　/　{day(r)}\n\n{block(r,True)}" for r in releases)
write('CHANGELOG.md','[← DarkAio RiftAce](README.md)\n\n# Release history\n\n'+archive)
write('Awareness.md',f"""[← Champions](README.md#champions)　/　[All changes](CHANGELOG.md)

# Awareness　·　v{av}

[Download Awareness ↓]({base}/darkaio.awareness.rplug)

{log("Awareness")}""")
Path('champions').mkdir(exist_ok=True)
gallery = []
images = {}
for who,name in roster.items():
    icon = f'assets/champions/{who}.png'
    art = f'assets/splash/{who}.jpg'
    images[who] = {'icon':uri(icon),'art':uri(art)}
    pct = statuses[who]['completion']
    state = statuses[who]['state']
    badge, message = states[state]
    link = f'[Download Champion {cv} ↓]({base}/darkaio.rplug)' if state in ('Ready','Preview') else '[Check all champion statuses](../README.md#champions)'
    write(f'champions/{who}.md', f"""[← Champions](../README.md#champions)　/　[All changes](../CHANGELOG.md)

# {name}

{badge} **{state}**　·　**{pct}% complete**　·　{pct//10} of 10 steps

{message}

{link}

![{name}](../{art})

## Latest changes

{log(who)}""")
    subtitle = f'{badge} {state}<br/>{pct}% complete'
    gallery.append(f'<td align="center" width="16%"><a href="champions/{who}.md"><img src="{icon}" width="84" alt="{name}"/><br/><b>{name}</b></a><br/><sub>{subtitle}</sub></td>')
gallery.append('<td align="center"><a href="Awareness.md"><img src="assets/mark.svg" width="78" alt="Awareness"/><br/><b>Awareness</b></a><br/><sub>v'+av+'</sub></td>')
grid = '\n'.join('<tr>\n'+'\n'.join(gallery[i:i+6])+'\n</tr>' for i in range(0,len(gallery),6))
write('README.md',f"""![DarkAio RiftAce](assets/banner.svg)

<div align="center">

**[Champions](#champions)　 /　 [Awareness](Awareness.md)　 /　 [Release history](CHANGELOG.md)　 /　 [Releases]({repo}/releases)**

</div>

## Downloads

| Windows x64 | Version | File |
|:---|:---:|:---|
| **Champion** · {len(roster)} champions | {cv} | **[↓ darkaio.rplug]({base}/darkaio.rplug)** |
| **Awareness** · In-game overlay | {av} | **[↓ darkaio.awareness.rplug]({base}/darkaio.awareness.rplug)** |

[**Download interactive catalog ↗**]({base}/DarkAio.html)　·　[Verify files](SHA256SUMS)

{warnings}

## Latest changes　·　{day(latest)}

{block(latest,True)}

[Earlier updates and known issues →](CHANGELOG.md)

## Champions

Select a portrait for recent updates, fixes and known issues. {progress}

🟣 **Preview** · In-game checks pending　 🟠 **Not recommended** · Update planned　 🔴 **Not playable** · Do not use

<table>
{grid}
</table>

---

<sub>DarkAio RiftAce · a2ngell · Champion art © Riot Games, [Data Dragon](https://developer.riotgames.com/docs/lol#data-dragon). DarkAio is an independent project and is not endorsed by Riot Games.</sub>""")
html = (site/'index.html').read_text(encoding='utf8')
parts = dict(CV=cv,AV=av,DATE=day(latest),REPO=repo,BASE=base,MARK=uri('assets/mark.svg'),
             DATA=json.dumps({**data,'images':images,'states':states},ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c'))
for key,file in [('APP','app.js'),('HUNTER','hunter.js'),('STYLE','style.css')]:
    parts[key]=(site/file).read_text(encoding='utf8')
html=re.sub(r'@([A-Z]+)@',lambda m:parts[m[1]],html)
write(out/'DarkAio.html',html)
print(tag,len(roster),'champions,',sum(map(len,notes.values())),'notes')
