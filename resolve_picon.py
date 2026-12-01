"""MusicBox picon index v2 reference resolver; standard library only."""
import re, unicodedata, json
from pathlib import Path

def normalize(s):
 s=unicodedata.normalize('NFKD',str(s).casefold().replace('ł','l'));s=''.join(c for c in s if not unicodedata.combining(c))
 s=re.sub(r'\((?:\s*(?:mp3|aac\+?|ogg|opus|flac|aac[- ]?lc|he[- ]?aac|\d+\s*k(?:bps|b/s)?)(?:\s+\d+\s*k(?:bps|b/s)?)?\s*)\)', ' ',s)
 s=re.sub(r'\b(?:\d+\s*(?:kbps|kb/s|kbit/s|kb/s|k))\b',' ',s)
 s=re.sub(r'\b(?:mp3|aac\+?|ogg|opus|flac)\b\s*$', ' ',s)
 s=re.sub(r'[^a-z0-9]+',' ',s).strip()
 return re.sub(r'\s+',' ',s)

def resolve(index, stationuuid='', name='', allow_family=True):
    """Return (relative path, match type) or (None, 'missing'). No fuzzy guessing."""
    key=str(stationuuid or '').strip().lower()
    path=index.get('by_uuid',{}).get(key)
    kind=index.get('match_type_by_uuid',{}).get(key,'catalog')
    if path and (allow_family or kind!='family') and path in index.get('files',{}):
        return path,kind
    n=normalize(name)
    path=index.get('by_name',{}).get(n)
    if path and path in index.get('files',{}): return path,'name'
    if allow_family:
        path=index.get('family_by_name',{}).get(n)
        if path and path in index.get('files',{}): return path,'family'
    return None,'missing'

if __name__=='__main__':
    import sys
    index=json.loads(Path(__file__).with_name('index.json').read_text(encoding='utf-8'))
    print(resolve(index,name=' '.join(sys.argv[1:])))
