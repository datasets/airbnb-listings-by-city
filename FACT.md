# Fact check: airbnb-listings-by-city

Claims: description, README lede and "What stands out", chart.

```sh
python3 - <<'PY'
import csv
C=list(csv.DictReader(open('data/cities.csv'))); print(len(C), len({c['country'] for c in C}), sum(int(c['listings']) for c in C))
print([(c['city'],c['listings']) for c in C[:5]], C[-1]['city'], C[-1]['listings'])
big=[c for c in C if int(c['listings'])>=30000]; print(len(big), sum(float(c['multi_listing_host_percent'])>50 for c in big))
print(sum(float(c['multi_listing_host_percent'])>50 for c in C), sum(float(c['entire_home_percent'])>=75 for c in C))
PY
```

Cross-check against the source: each URL in archive/cities.csv (e.g. London's listings.csv: count rows; room_type; calculated_host_listings_count >= 2), or Inside Airbnb's own city pages (insideairbnb.com/london) which show the same counts.
