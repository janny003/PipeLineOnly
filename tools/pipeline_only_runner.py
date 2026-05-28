from __future__ import annotations

import argparse
import subprocess
import sys
from datetime import datetime
from pathlib import Path


def _emit(state: str, detail: str) -> None:
    print(f"[PIPELINE] {state} | {detail}", flush=True)


def _run(cmd: list[str]) -> int:
    print("[RUN] " + " ".join(cmd), flush=True)
    proc = subprocess.run(cmd)
    return int(proc.returncode)


def _default_python() -> str:
    return sys.executable


def main() -> int:
    ap = argparse.ArgumentParser(description="JAN Pipeline Only runner: ML/report pipeline without agent review or interview gate.")
    ap.add_argument("--python", default=_default_python(), help="Python executable used for child pipeline scripts")
    ap.add_argument("--project-root", required=True)
    ap.add_argument("--log-root", required=True)
    ap.add_argument("--out-doc", required=True)
    ap.add_argument("--out-json", default="")
    ap.add_argument("--focus-log", default="")
    ap.add_argument("--operator-feedback", default="")
    ap.add_argument("--memory-json", default="")
    ap.add_argument("--fault-exclusion-csv", default="")
    args = ap.parse_args()

    project_root = Path(args.project_root)
    report_script = project_root / "tools" / "generate_maintenance_report.py"
    if not report_script.exists():
        print(f"[ERROR] report script not found: {report_script}", flush=True)
        return 2

    out_doc = Path(args.out_doc)
    out_json = Path(args.out_json) if args.out_json else out_doc.with_suffix(".json")
    fault_csv = Path(args.fault_exclusion_csv) if args.fault_exclusion_csv else project_root / "data" / "fault_exclusion_master_map.csv"
    memory_json = Path(args.memory_json) if args.memory_json else project_root / "out" / "pipeline_only_memory.json"

    _emit("start", "Pipeline Only execution started")
    _emit("input", f"log_root={args.log_root}")
    if args.focus_log:
        _emit("focus", f"focus_log={args.focus_log}")
    _emit("analysis", "IsolationForest baseline / cause classification / maintenance report generation")

    cmd = [
        args.python,
        str(report_script),
        "--project-root",
        str(project_root),
        "--log-root",
        args.log_root,
        "--out-doc",
        str(out_doc),
        "--out-json",
        str(out_json),
        "--memory-json",
        str(memory_json),
        "--fault-exclusion-csv",
        str(fault_csv),
    ]
    if args.focus_log:
        cmd.extend(["--focus-log", args.focus_log])
    if args.operator_feedback:
        cmd.extend(["--operator-feedback", args.operator_feedback])

    rc = _run(cmd)
    if rc != 0:
        _emit("error", f"generate_maintenance_report.py failed rc={rc}")
        return rc

    _emit("output", f"docx={out_doc}")
    _emit("output", f"json={out_json}")
    _emit("done", f"Pipeline Only completed at {datetime.now().isoformat(timespec='seconds')}")
    print(f"[DONE] Pipeline Only report generated: {out_doc}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
