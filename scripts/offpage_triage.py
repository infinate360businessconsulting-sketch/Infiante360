"""Turn a pasted third-party directory list into an UNVETTED candidate pool (never a submission list).
Parses rows like '12<TAB>www.example.com<TAB>31', dedupes, flags obviously spam-pattern names, keeps the claimed DA as an unverified third-party figure.
Usage: python3 -I scripts/offpage_triage.py <list.txt> [out.csv]"""
import csv, os, re, sys

BAD = re.compile(r"escort|craigslist|backpage|backlink|seo|link|classified|guestbook|submit|webdir|adult|casino|bookmark", re.I)


def main(src, out):
    seen, rows = set(), []
    for ln in open(src, encoding="utf-8", errors="ignore"):
        m = re.match(r"^\s*(\d+)\s+(\S+\.[a-z.]{2,})\s+([\d/]+)\s*$", ln.rstrip("\n"), re.I)
        if not m:
            continue
        d = m.group(2).lower()
        d = re.sub(r"^https?://", "", d)
        d = re.sub(r"^www\.", "", d)
        if d in seen:
            continue
        seen.add(d)
        b = BAD.search(d)
        rows.append([d, m.group(3), "FutureGenApps list (third-party, 2026)", f"name pattern: {b.group(0)}" if b else "", "rejected_pattern" if b else "unvetted"])
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["domain", "claimed_da_unverified", "source", "auto_flag", "status"])
        w.writerows(rows)
    print(len(rows), "unique;", sum(1 for r in rows if r[4] == "unvetted"), "unvetted;", sum(1 for r in rows if r[4] != "unvetted"), "rejected by name pattern")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "offpage", "unvetted_candidates.csv"))
