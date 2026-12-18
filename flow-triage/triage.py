"""Summarise synthetic connection starts by directed address pair."""
import csv
import sys
from collections import defaultdict
from datetime import datetime, timezone
from ipaddress import ip_address
from pathlib import Path


def analyse(rows):
    groups = defaultdict(set)
    for line, row in enumerate(rows, 2):
        try:
            pair = tuple(str(ip_address(row[k])) for k in ("src", "dst"))
            stamp = datetime.fromisoformat(row["time"])
            if stamp.tzinfo is None:
                raise ValueError("missing time zone")
            groups[pair].add(stamp.astimezone(timezone.utc))
        except (ValueError, TypeError, KeyError) as error:
            raise ValueError(f"CSV line {line}: {error}") from error
    for (src, dst), unique in sorted(groups.items()):
        times = sorted(unique)
        gaps = [(b-a).total_seconds() for a, b in zip(times, times[1:])]
        if len(gaps) >= 3 and max(gaps)-min(gaps) <= 2:
            yield f"{src} -> {dst} | {len(times)} starts | gaps {min(gaps):g}-{max(gaps):g} s"


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name("sample.csv")
    try:
        with path.open(encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream)
            if not {"time","src","dst"}.issubset(reader.fieldnames or []):
                raise ValueError("Expected time,src,dst columns")
            results = list(analyse(reader))
        print("\n".join(results) or "No pairs met the rule.")
    except (OSError, ValueError) as error:
        sys.exit(str(error))
