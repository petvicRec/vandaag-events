#!/usr/bin/env python3
"""Checks events.json before it is pushed. Run: python3 check.py
Prints every problem and exits with 1 if there is one. Needs nothing but Python 3."""
import datetime as dt, json, pathlib, re, sys

CITIES = {'amsterdam': (52.37, 4.90), 'rotterdam': (51.92, 4.48), 'den-haag': (52.08, 4.31), 'utrecht': (52.09, 5.12),
          'groningen': (53.22, 6.57), 'eindhoven': (51.44, 5.48), 'maastricht': (50.85, 5.69)}
CATS = {'music', 'stage', 'night', 'kids', 'outdoors', 'art', 'market', 'talks'}
ART = set('book burst candle car craft crown curtain disco film frame glass guitar horn keys kite lights mic mill organ '
          'palm quiz record run ship skate stall star swan talk tent tree tulip violin wave'.split())
NEEDED = {'id', 'city', 'cat', 'art', 'title', 'kind', 'venue', 'start', 'end', 'time', 'price', 'about', 'url'}
OPTIONAL = {'addr', 'lat', 'lon', 'until', 'timeBy', 'closed', 'sold', 'age', 'lang', 'note', 'pick'}
MAX_DAYS = 62  # never look further ahead than two months

data = json.loads((pathlib.Path(__file__).parent / 'events.json').read_text(encoding='utf-8'))
problems = []
def bad(e, why): problems.append(f"{e.get('id', '-')} {e.get('title', '?')}: {why}")
def is_day(s):
    try: return bool(dt.date.fromisoformat(s))
    except (TypeError, ValueError): return False

first, last = data['first'], data['last']
if not (is_day(first) and is_day(last) and 0 <= (dt.date.fromisoformat(last) - dt.date.fromisoformat(first)).days <= MAX_DAYS):
    problems.append(f'first/last: {first} to {last} is longer than two months')

ids, seen = set(), set()
for e in data['events']:
    if NEEDED - e.keys(): bad(e, f'missing {sorted(NEEDED - e.keys())}'); continue
    if e.keys() - NEEDED - OPTIONAL: bad(e, f'unknown fields {sorted(e.keys() - NEEDED - OPTIONAL)}')
    if e['id'] in ids: bad(e, 'id used twice')
    ids.add(e['id'])
    key = (e['city'], e['start'], e['time'], e['venue'], e['title'])
    if key in seen: bad(e, 'listed twice')
    seen.add(key)
    if e['city'] not in CITIES: bad(e, 'unknown city'); continue
    if e['cat'] not in CATS: bad(e, f"unknown cat {e['cat']}")
    if e['art'] not in ART: bad(e, f"unknown art {e['art']}")
    if not (is_day(e['start']) and is_day(e['end']) and e['start'] <= e['end']): bad(e, 'bad dates'); continue
    if e['start'] > last or e['end'] < first: bad(e, 'outside the window')
    if any(not (is_day(d) and e['start'] <= d <= e['end']) for d in [*e.get('closed', []), *e.get('timeBy', {})]): bad(e, 'closed/timeBy outside its own dates')
    if not (e['price'] is None or isinstance(e['price'], (int, float)) and e['price'] >= 0): bad(e, 'price must be a number or null')
    if not e['url'].startswith('https://'): bad(e, 'url must be https')
    if re.match(r'\d\d?[.:]\d', e['time']) and not re.match(r'\d\d:\d\d(–\d\d:\d\d| and |$)', e['time']): bad(e, f"time {e['time']}")
    if 'until' in e and not re.fullmatch(r'\d\d:\d\d', e['until']): bad(e, 'bad until')
    if not 20 <= len(e['about']) <= 260: bad(e, f"about has {len(e['about'])} characters")
    if ('lat' in e) != ('lon' in e): bad(e, 'lat and lon go together')
    if 'lat' in e and (abs(e['lat'] - CITIES[e['city']][0]) > .15 or abs(e['lon'] - CITIES[e['city']][1]) > .25): bad(e, 'lat/lon is not in this city')
    for k in ('title', 'about', 'pick', 'note', 'kind', 'venue'):
        if re.search(r'<|&\w+;|undefined|NaN|  ', e.get(k, '')): bad(e, f'odd text in {k}')
for y in data.get('yearly', []):
    if {'title', 'place', 'start', 'end', 'price', 'art', 'about', 'url'} - y.keys() or y['art'] not in ART or not is_day(y['start']): bad(y, 'yearly entry incomplete')

print('\n'.join(problems) or f"OK: {len(data['events'])} events, {len(data.get('yearly', []))} yearly, {first} to {last}")
sys.exit(bool(problems))
