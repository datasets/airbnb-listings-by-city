"""Downloads each city's latest summary listings.csv listed on Inside Airbnb's get-the-data page.
python3 scripts/fetch.py <download dir>

Reads archive/get-the-data.html (saved at retrieval) and writes archive/cities.csv: city, region,
country, snapshot date, URL, SHA-256 and rows of each file. The listing files themselves are not
kept: they hold host names, and only the city summaries are published.
"""
import csv, hashlib, io, os, re, sys, time, urllib.parse, urllib.request

UA = 'datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)'
out_dir = sys.argv[1]
html = open('archive/get-the-data.html', encoding='utf-8').read()
sections = re.split(r'<h3>', html)[1:]
rows = []
for sec in sections:
    title = sec.split('</h3>', 1)[0]
    m = re.search(r'https://data\.insideairbnb\.com/([^"]+)/(\d{4}-\d{2}-\d{2})/visualisations/listings\.csv', sec)
    if not m:
        continue
    parts = [p.strip() for p in title.split(',')]
    city, country = parts[0], parts[-1]
    region = ', '.join(parts[1:-1])
    url = m.group(0)
    slug = m.group(1).replace('/', '__')
    path = os.path.join(out_dir, slug + '.csv')
    if not os.path.exists(path):
        req = urllib.request.Request(urllib.parse.quote(url, safe=':/'), headers={'User-Agent': UA})
        with urllib.request.urlopen(req, timeout=120) as r, open(path, 'wb') as f:
            f.write(r.read())
        time.sleep(1.5)
    data = open(path, 'rb').read()
    n = sum(1 for _ in csv.reader(io.StringIO(data.decode('utf-8'), newline=''))) - 1
    rows.append({'city': city, 'region': region, 'country': country, 'snapshot_date': m.group(2), 'url': url,
                 'sha256': hashlib.sha256(data).hexdigest(), 'rows': n, 'file': slug + '.csv'})
    print(city, n, flush=True)
with open('archive/cities.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
print(len(rows), 'cities')
