"""Check local navigation, bidirectional T/D links and generated data."""
from collections import Counter
import csv
import json
from pathlib import Path
import re

root = Path(__file__).resolve().parent
study = root / 'research' / 'ideas'
pages = {p: p.read_text(encoding='utf-8') for p in root.rglob('*.md') if not set(p.parts) & {'.venv','build','.git'}}
checked = 0
for page, text in pages.items():
    for url in re.findall(r'\]\(([^)]+)\)', text):
        if url.startswith(('http:', 'https:')):
            continue
        path, _, mark = url.partition('#')
        target = (page.parent / path).resolve() if path else page
        assert target.is_file(), (page, url)
        if mark:
            assert f'id="{mark}"' in pages[target], (page, url)
        checked += 1
timeline = json.loads((root/'timeline/timeline.json').read_text(encoding='utf-8'))
data = json.loads((study/'data.json').read_text(encoding='utf-8'))
td = {r['id']:r for r in timeline['items']}
sources = {d['id']:d for d in data['references']}
mapping = {k:s['id'] for s in data['studies'] for k in s['readings']}
assert set(mapping) == set(sources)
relations = [(x['event'],d['id'],x['relation']) for d in sources.values() for x in d['links']]
assert set(td) == {t for t,_,_ in relations}
assert len(relations)==len({(t,d) for t,d,_ in relations})
with (study/'crosswalk.csv').open(encoding='utf-8',newline='') as f:
    rows = list(csv.DictReader(f))
assert Counter((r['event_id'],r['document_id'],r['relationship']) for r in rows) == Counter(relations)
for r in rows:
    t = td[r['event_id']]
    assert int(r['timeline_page']) == t['page'] and int(r['year']) == t['year']
    assert mapping[r['document_id']] == r['study_id']
for group in data['lineage']:
    for row in group['rows']:
        assert row['origin'] in sources and row['response'] in sources and row['locator']
print(f'{checked} local links, {len(td)} events, {len(sources)} works, {len(relations)} cross-references. OK.')
