import argparse, csv, re, statistics
from collections import Counter
from datetime import date, datetime
from pathlib import Path

EMAIL=re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$"); PHONE=re.compile(r"^\+?[\d ()-]{8,}$")
ISO_DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
ISO_DATETIME = re.compile(
    ISO_DATE.pattern + r"[T ][0-9]{2}:[0-9]{2}(?::[0-9]{2}(?:\.[0-9]+)?)?"
    r"(?:Z|[+-](?:[01][0-9]|2[0-3]):[0-5][0-9])?"
)


def iso_type(value):
    try:
        if ISO_DATE.fullmatch(value):
            date.fromisoformat(value)
            return "date"
        if ISO_DATETIME.fullmatch(value):
            datetime.fromisoformat(value)
            return "datetime"
    except ValueError:
        pass
    return None


def infer(values):
    clean=[v for v in values if v.strip()]
    if not clean: return "empty"
    try: [int(v) for v in clean]; return "integer"
    except ValueError: pass
    try: [float(v) for v in clean]; return "number"
    except ValueError: pass
    kinds = {iso_type(v.strip()) for v in clean}
    if len(kinds) == 1 and None not in kinds:
        return kinds.pop()
    # ISO-shaped dates also match PHONE, even when the calendar date is invalid.
    if sum(bool(EMAIL.match(v)) for v in clean) > len(clean) / 2:
        return "email"
    phones = sum(1 for v in clean if PHONE.match(v) and not ISO_DATE.fullmatch(v.strip()))
    return "phone" if phones > len(clean) / 2 else "text"
def profile(path):
    rows=list(csv.DictReader(Path(path).read_text().splitlines())); fields=list(rows[0]) if rows else []
    columns=[]
    for field in fields:
        values=[r.get(field,"") for r in rows]; kind=infer(values); item={"name":field,"type":kind,"missing":sum(not v.strip() for v in values),"unique":len(set(values))}
        if kind in ("integer","number"):
            nums=[float(v) for v in values if v.strip()]; med=statistics.median(nums); mad=statistics.median(abs(v-med) for v in nums) if nums else 0
            item["outliers"]=sum(abs(v-med)>max(3*mad,abs(med)*2) for v in nums)
        item["pii_hint"]=kind in ("email","phone"); columns.append(item)
    duplicates=len(rows)-len({tuple(sorted(r.items())) for r in rows})
    return {"rows":len(rows),"duplicate_rows":duplicates,"columns":columns}
def markdown(p):
    lines=["# CSV Lens Profile",f"\nRows: **{p['rows']}** · duplicate rows: **{p['duplicate_rows']}**\n","| Column | Type | Missing | Unique | Outliers | PII hint |","|---|---|---:|---:|---:|---|"]
    lines += [f"| {c['name']} | {c['type']} | {c['missing']} | {c['unique']} | {c.get('outliers','—')} | {'yes' if c['pii_hint'] else 'no'} |" for c in p["columns"]]
    return "\n".join(lines)+"\n"
def main(argv=None):
    p=argparse.ArgumentParser(description="Profile CSV quality and privacy risks locally"); p.add_argument("csv"); p.add_argument("--output","-o")
    a=p.parse_args(argv); text=markdown(profile(a.csv)); Path(a.output).write_text(text) if a.output else print(text)
if __name__ == "__main__": main()
