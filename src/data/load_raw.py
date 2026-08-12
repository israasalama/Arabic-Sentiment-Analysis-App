import json
from collections import Counter
from pathlib import Path

INPUT=Path("data/raw/msa_product_v1.json")
OUTPUT=Path("data/interim/msa_product_v1.jsonl")

def main():
    with INPUT.open(encoding="utf-8") as f:
        records = json.load(f)

    for record in records:
        record["split"] = "unassigned"

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)

    with OUTPUT.open("w", encoding="utf-8") as f:
        for record in records:
            f.write(json.dumps(record, ensure_ascii=False) + "\n")

    counts = Counter(record.get("label") for record in records)

    print(f"Wrote {len(records)} records to {OUTPUT}")
    print("Class counts:")
    for label, count in sorted(counts.items()):
        print(f"  {label}: {count}")

if __name__ == "__main__":
    main()