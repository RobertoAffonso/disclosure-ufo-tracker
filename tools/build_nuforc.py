import csv, json, random, sys, re
from collections import Counter

src, out = sys.argv[1], sys.argv[2]
random.seed(51)
csv.field_size_limit(10**8)

US = {"AL":"Alabama","AK":"Alaska","AZ":"Arizona","AR":"Arkansas","CA":"California","CO":"Colorado","CT":"Connecticut","DE":"Delaware","DC":"District of Columbia","FL":"Florida","GA":"Georgia","HI":"Hawaii","ID":"Idaho","IL":"Illinois","IN":"Indiana","IA":"Iowa","KS":"Kansas","KY":"Kentucky","LA":"Louisiana","ME":"Maine","MD":"Maryland","MA":"Massachusetts","MI":"Michigan","MN":"Minnesota","MS":"Mississippi","MO":"Missouri","MT":"Montana","NE":"Nebraska","NV":"Nevada","NH":"New Hampshire","NJ":"New Jersey","NM":"New Mexico","NY":"New York","NC":"North Carolina","ND":"North Dakota","OH":"Ohio","OK":"Oklahoma","OR":"Oregon","PA":"Pennsylvania","RI":"Rhode Island","SC":"South Carolina","SD":"South Dakota","TN":"Tennessee","TX":"Texas","UT":"Utah","VT":"Vermont","VA":"Virginia","WA":"Washington","WV":"West Virginia","WI":"Wisconsin","WY":"Wyoming","PR":"Puerto Rico"}
CA = {"AB":"Alberta","BC":"British Columbia","MB":"Manitoba","NB":"New Brunswick","NL":"Newfoundland and Labrador","NS":"Nova Scotia","NT":"Northwest Territories","NU":"Nunavut","ON":"Ontario","PE":"Prince Edward Island","QC":"Quebec","SK":"Saskatchewan","YT":"Yukon"}

places = {}
with open(f"{src}/places.csv", encoding="utf-8", newline="") as f:
    for r in csv.DictReader(f):
        try:
            places[(r["city"], r["state"], r["country_code"])] = (float(r["longitude"]), float(r["latitude"]), r["country"])
        except ValueError:
            pass

def clean(s):
    s = (s or "").replace("Â", "").replace("\u0085", "").replace("…", "").strip()
    s = re.sub(r"\s+", " ", s)
    return "" if s == "NA" else s

rows = []
with open(f"{src}/ufo_sightings.csv", encoding="utf-8", newline="") as f:
    for r in csv.DictReader(f):
        p = places.get((r["city"], r["state"], r["country_code"]))
        summary = clean(r["summary"])
        if not p or len(summary) < 25:
            continue
        lon, lat, country = p
        cc, st = r["country_code"], r["state"]
        if cc == "US":
            region, country = US.get(st, st) + ", USA", "USA"
        elif cc == "CA":
            region = CA.get(st, st) + ", Canada"
        else:
            region = country
        dt = r["reported_date_time"][:16].replace("T", " ")
        shape = clean(r["shape"]).capitalize() or "Unknown"
        place = f"{r['city']}, {st}" if cc in ("US", "CA") else f"{r['city']}, {country}"
        rows.append([round(lon, 3), round(lat, 3), dt, place, region, shape, clean(r["reported_duration"])[:30], summary[:260], country, cc])

us = [r for r in rows if r[9] == "US" and r[2] >= "2005"]
intl = [r for r in rows if r[9] != "US" and r[2] >= "1995"]
sample = random.sample(us, min(2600, len(us))) + random.sample(intl, min(1400, len(intl)))
random.shuffle(sample)
for r in sample:
    r.pop()  # drop country code

with open(out, "w", encoding="utf-8") as f:
    json.dump(sample, f, ensure_ascii=False, separators=(",", ":"))

print("joined", len(rows), "us", len(us), "intl", len(intl), "sample", len(sample))
print("top regions in sample", Counter(r[4] for r in sample).most_common(8))
print("date range", min(r[2] for r in sample), max(r[2] for r in sample))
print(sample[0])
