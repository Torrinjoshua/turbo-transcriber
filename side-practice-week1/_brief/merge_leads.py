"""Merge category lead CSVs into one deduped, competitor-free, fit-sorted list."""
import csv, glob, os, re, sys
from urllib.parse import urlparse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PARTS = os.path.join(ROOT, "02-leads", "_parts")
OUT = os.path.join(ROOT, "02-leads", "cold-dtc-brands.csv")
COLS = ["brand","website","instagram","linkedin_company","est_category","country",
        "evidence_running_meta_ads","specific_detail_for_opener","founder_or_marketing_lead_name",
        "lead_role","public_contact_or_profile_url","fit_score_1to5","notes"]
BANNED = re.compile(r"water filt|filter jug|filtered water|shower filter|shower head|showerhead|"
                    r"water bottle|smart bottle|hydration bottle|water test|reverse osmosis|"
                    r"\bbrita\b|\bnozono\b|michael pepper|\bwater2", re.I)

def key(row):
    host = urlparse(row["website"] if "//" in row["website"] else "http://" + row["website"]).netloc
    host = host.lower().removeprefix("www.")
    return host or re.sub(r"\W", "", row["brand"].lower())

rows, seen, dropped = [], set(), []
files = sorted(glob.glob(os.path.join(PARTS, "*.csv")), key=lambda p: (not p.endswith("loom_brands.csv"), p))
for f in files:
    with open(f, newline="", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            r = {c: (r.get(c) or "").strip() for c in COLS}
            if not r["brand"]:
                continue
            blob = " ".join([r["brand"], r["website"], r["est_category"]])
            if BANNED.search(r["notes"]) and not BANNED.search(blob):
                print("  REVIEW (note mentions excluded term):", r["brand"], "|", r["est_category"])
            if BANNED.search(blob):
                dropped.append((r["brand"], "excluded category")); continue
            k = key(r)
            if k in seen:
                dropped.append((r["brand"], "duplicate")); continue
            seen.add(k)
            try: r["fit_score_1to5"] = str(max(1, min(5, int(float(r["fit_score_1to5"])))))
            except ValueError: r["fit_score_1to5"] = "3"
            rows.append(r)

rows.sort(key=lambda r: (-int(r["fit_score_1to5"]), r["specific_detail_for_opener"] == "", r["brand"].lower()))
with open(OUT, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=COLS, quoting=csv.QUOTE_MINIMAL)
    w.writeheader(); w.writerows(rows)

verified_ads = sum(1 for r in rows if r["evidence_running_meta_ads"] and not r["evidence_running_meta_ads"].lower().startswith("unverified"))
openers = sum(1 for r in rows if r["specific_detail_for_opener"])
print(f"rows={len(rows)} openers={openers} verified_ads={verified_ads} dropped={len(dropped)}")
for b, why in dropped: print("  dropped:", b, "-", why)
from collections import Counter
print(Counter(r["est_category"].split("/")[0].strip().lower()[:25] for r in rows).most_common(15))
