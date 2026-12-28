"""Print a JSON follow-up plan for every lead in a CSV file.

Usage: python3 examples/build_sequence.py examples/leads.csv
CSV columns: name,email,last_service,months_dormant
"""

import csv
import json
import sys
from dataclasses import asdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from lead_reactivation import Lead, build_sequence  # noqa: E402


def main(path: str) -> None:
    with open(path, newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    plan = []
    for row in rows:
        lead = Lead(
            name=row["name"],
            email=row["email"],
            last_service=row["last_service"],
            months_dormant=int(row["months_dormant"]),
        )
        plan.append(
            {
                "lead": asdict(lead),
                "steps": [asdict(step) for step in build_sequence(lead, "Soopabox")],
            }
        )
    print(json.dumps(plan, indent=2))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "examples/leads.csv")
