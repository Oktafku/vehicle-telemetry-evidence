"""Convert this repo's evidence report (JSON) into a results file for Snoutfox.

Snoutfox (https://github.com/Oktafku/snoutfox) then judges the measured values together with the
JUnit results and maps each requirement to the clauses in requirements/telemetry_requirements.csv.
Usage: python tools/to_snoutfox.py reports/evidence-<week>.json reports/snoutfox-results.json
"""

import json
import sys
from pathlib import Path

from snoutfox.results import ResultsWriter


def convert(report_path: Path, out_path: Path) -> Path:
    report = json.loads(report_path.read_text(encoding="utf-8"))
    ctx = report["context"]
    release = ctx["current_window"].replace(" to ", "_")
    if ctx.get("fault"):
        release += f"-fault-{ctx['fault']}"
    writer = ResultsWriter(release=release, commit=ctx.get("commit"))
    for r in report["results"]:
        req = r["requirement"]
        writer.add(req["id"], req["metric"], r["measured"],
                   source=f"vehicle-telemetry-evidence {ctx.get('commit')}: {r['detail']}")
    return writer.write(out_path)


if __name__ == "__main__":
    print(f"wrote {convert(Path(sys.argv[1]), Path(sys.argv[2]))}")
