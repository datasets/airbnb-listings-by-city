"""Summarises each city's Inside Airbnb listings.csv into city and neighbourhood tables.
python3 scripts/build.py <download dir>

Checks every file against archive/cities.csv (SHA-256). Publishes only counts and shares, no
host names or listing-level records.
"""
import collections, csv, hashlib, io, os, re, statistics, sys

src = sys.argv[1]
cities = list(csv.DictReader(open('archive/cities.csv', encoding='utf-8')))
city_rows, hood_rows = [], []


def pct(a, b):
    return round(100 * a / b, 1) if b else ''


# Names garbled another way in the source (Bergamo's letter is lost altogether)
ODD = {'Alm\ufffd': 'Almè', 'D\x9abling': 'Döbling', 'F\x9fnfhaus': 'Fünfhaus', 'W\x8ahring': 'Währing', 'Landstra§e': 'Landstraße', 'CITT\x85': 'CITTÀ'}


def mend(name):
    """Repairs names Inside Airbnb's files hold as UTF-8 read in the wrong encoding (GuipÃºzcoa -> Guipúzcoa)."""
    for bad, good in ODD.items():
        name = name.replace(bad, good)
    if not re.search('[ÃÂÅÄâ]', name):
        return name
    raw = b''
    for ch in name:
        try:
            raw += ch.encode('cp1252')
        except UnicodeEncodeError:
            if ord(ch) > 255:
                return name
            raw += bytes([ord(ch)])
    try:
        return raw.decode('utf-8')
    except UnicodeDecodeError:
        return name


for c in cities:
    data = open(os.path.join(src, c['file']), 'rb').read()
    assert hashlib.sha256(data).hexdigest() == c['sha256'], c['file']
    L = list(csv.DictReader(io.StringIO(data.decode('utf-8'), newline='')))
    assert len(L) == int(c['rows'])
    n = len(L)
    room = collections.Counter(r['room_type'] for r in L)
    multi = sum(1 for r in L if r['calculated_host_listings_count'] and int(r['calculated_host_listings_count']) >= 2)
    avail = sum(1 for r in L if r['availability_365'] and int(r['availability_365']) > 90)
    active = sum(1 for r in L if r['number_of_reviews_ltm'] and int(r['number_of_reviews_ltm']) > 0)
    licensed = sum(1 for r in L if r['license'].strip())
    mins = [int(r['minimum_nights']) for r in L if r['minimum_nights']]
    city_rows.append({
        'city': c['city'], 'region': c['region'], 'country': c['country'], 'snapshot_date': c['snapshot_date'],
        'listings': n,
        'hosts': len({r['host_id'] for r in L}),
        'entire_homes': room['Entire home/apt'], 'private_rooms': room['Private room'],
        'shared_rooms': room['Shared room'], 'hotel_rooms': room['Hotel room'],
        'entire_home_percent': pct(room['Entire home/apt'], n),
        'multi_listing_host_percent': pct(multi, n),
        'available_over_90_days_percent': pct(avail, n),
        'reviewed_last_12_months_percent': pct(active, n),
        'with_licence_percent': pct(licensed, n),
        'median_minimum_nights': (lambda m: int(m) if m == int(m) else m)(statistics.median(mins)) if mins else '',
    })
    hoods = collections.defaultdict(list)
    for r in L:
        hoods[(r['neighbourhood_group'], r['neighbourhood'])].append(r)
    for (g, h), rs in sorted(hoods.items()):
        hood_rows.append({'city': c['city'], 'country': c['country'], 'neighbourhood_group': mend(g), 'neighbourhood': mend(h),
                          'listings': len(rs),
                          'entire_home_percent': pct(sum(1 for r in rs if r['room_type'] == 'Entire home/apt'), len(rs))})

city_rows.sort(key=lambda r: (-r['listings'], r['city']))
for path, rows in (('data/cities.csv', city_rows), ('data/neighbourhoods.csv', hood_rows)):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
print(len(city_rows), 'cities;', len(hood_rows), 'neighbourhoods;', sum(r['listings'] for r in city_rows), 'listings')
