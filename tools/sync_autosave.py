"""Merge the editor autosave (db JSON, media referenced by cloud id) into project.json.
Media data is reused from the current project.json when the asset id+name match.
usage: python3 sync_autosave.py autosave.json project.json [id=path ...]"""
import sys, json, base64, mimetypes
auto = json.load(open(sys.argv[1])); old = json.load(open(sys.argv[2]))
extra = dict(a.split('=', 1) for a in sys.argv[3:])
have = {(a['id'], a['name']): a.get('data') for a in old.get('assets', [])}
out = []
for m in auto['assets']:
    m = {k: v for k, v in m.items() if k not in ('cloud', 'enc')}
    if m['id'] in extra:
        p = extra[m['id']]; mt = m.get('mime') or mimetypes.guess_type(p)[0] or 'application/octet-stream'
        m['data'] = 'data:%s;base64,%s' % (mt, base64.b64encode(open(p, 'rb').read()).decode())
    else:
        m['data'] = have.get((m['id'], m['name']))
        if m['data'] is None: sys.exit('missing media for ' + m['id'] + ' ' + m['name'])
    out.append(m)
auto['assets'] = out; auto['cur'] = 0
json.dump(auto, open(sys.argv[2], 'w'), ensure_ascii=False)
print('ok', len(auto['pages']), 'pages', len(out), 'media')
