How many homes in a city are on Airbnb, and how many of them are run like a business? This dataset counts the Airbnb listings in 124 cities and regions in 37 countries, 1.7 million listings in all, with the share that are whole homes, run by hosts with several listings, available on more than 90 days of the next year, recently reviewed and with a licence field filled in, and the count in each of 7,300 neighbourhoods. It summarises Inside Airbnb's latest snapshots, taken between September and November 2026.

## What stands out

- **London has the most listings, 92,000**, ahead of Paris (77,000), Sicily (57,000), New Zealand (53,000) and Puglia (48,000).
- **Most listings belong to hosts with more than one.** In 13 of the 15 biggest markets that share is over half, from 53% in New Zealand to 92% in Tokyo; Paris (36%) and Ireland (49%) are the exceptions. Across all 124 places it is over half in 103.
- **Most listings are whole homes**: three quarters or more in 80 of the 124 places. Hong Kong (38%) and Singapore (38%) are the exceptions, with mostly rooms.
- **Licence fields depend on local rules**: 96% of Amsterdam listings fill one in and 80% in Paris, but 17% in New York City and none in London, which has no registration scheme. The field includes exemptions and notices ("Exempt", mobility-lease notices in Paris), so it is not a measure of compliance.

## Data

- `data/cities.csv`: one row per city or region (124), with snapshot date, listings, hosts, listings by room type and the shares above.
- `data/neighbourhoods.csv`: listings and the share of whole homes in each neighbourhood (7,337 rows).

No listing-level data or host names are included: Inside Airbnb asks that its data not be republished, and its own site gives the context for each city. For listings, maps and city pages, see [Inside Airbnb](https://insideairbnb.com/).

## Caveats

- **Places are as Inside Airbnb draws them.** Most are cities, but some are regions or whole countries (Sicily, Hawaii, New Zealand, Ireland), so do not rank them as cities, and listings are not scaled by population. Some overlap (Dublin is inside Ireland), so do not add places up: the 1.7 million total counts about 6,700 listings twice.
- **A listing is not a home.** Listings include rooms, and not all are rented: the share reviewed in the last 12 months ranges from 28% in Singapore to 88% in Edinburgh (no recent review does not prove a listing is inactive). Availability is what the calendar shows, not nights actually booked.
- **Snapshots differ by place**, mostly September 2026, three in November 2026.
- **Multi-listing hosts** are counted from Airbnb's own count of each host's listings in the place; a management company running many flats counts as one host.

## Source and licence

[Inside Airbnb](https://insideairbnb.com/), a project of the Housing Justice Data Lab: the summary `listings.csv` for each place on [Get the data](https://insideairbnb.com/get-the-data/), latest snapshot as listed on 12 December 2026 (each place's date is in `snapshot_date`). Retrieved 12 December 2026; `archive/cities.csv` records each file's URL and SHA-256.

Licence: [Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/). Inside Airbnb's [data policies](https://insideairbnb.com/data-policies/): "Inside Airbnb's publicly downloadable datasets are currently made available under the Creative Commons Attribution 4.0 International (CC BY 4.0) licence". Credit: Inside Airbnb, Airbnb listings data, September to November 2026, https://insideairbnb.com/get-the-data/.

Changes made here: listings counted and summarised by place and neighbourhood; no listing-level records kept. Inside Airbnb has not reviewed these figures.

## Upkeep

Frozen snapshot, retrieved 12 December 2026. Inside Airbnb publishes new snapshots roughly quarterly and archives older ones; `scripts/fetch.py` and `scripts/build.py` rebuild the tables from the files listed in `archive/cities.csv`.
