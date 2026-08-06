#!/usr/bin/env python3
"""Create the standard Mode G patient-flow task bundle."""

from __future__ import annotations

import argparse
import json
from datetime import date
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", required=True)
    parser.add_argument("--topic", required=True)
    parser.add_argument("--question", required=True)
    parser.add_argument("--assumptions", default="")
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()

    root = Path(args.output_dir).expanduser().resolve()
    if root.exists() and any(root.iterdir()) and not args.force:
        raise SystemExit(f"Refusing to overwrite non-empty bundle: {root}")

    for name in (
        "evidence/papers",
        "evidence/clinicaltrials",
        "evidence/guidelines",
        "evidence/pdfs",
        "evidence/parsed",
        "evidence/logs",
    ):
        (root / name).mkdir(parents=True, exist_ok=True)

    today = date.today().isoformat()
    (root / "patient_flow.md").write_text(
        f"# {args.topic} Patient Flow\n\n"
        "## 一句话主干\n\nWork in progress.\n\n"
        "## 逐框文字\n\nWork in progress.\n\n"
        "## 医生判断说明\n\nWork in progress.\n\n"
        "## 渗透率与市场数据\n\nWork in progress.\n\n"
        "## 构图说明\n\nWork in progress.\n\n"
        "## 来源与限制\n\nWork in progress.\n",
        encoding="utf-8",
    )
    (root / "evidence" / "request.md").write_text(
        f"# Research request\n\n- Topic: {args.topic}\n- Question: {args.question}\n"
        f"- Created: {today}\n- Assumptions: {args.assumptions or 'To be confirmed'}\n",
        encoding="utf-8",
    )
    (root / "evidence" / "evidence_table.md").write_text(
        "# Evidence table\n\n"
        "| node_id | node_text | population/denominator | time window | source | evidence label | image ready | limitation |\n"
        "|---|---|---|---|---|---|---|---|\n",
        encoding="utf-8",
    )
    (root / "evidence" / "query_plan.json").write_text("{}\n", encoding="utf-8")
    (root / "evidence" / "sources.csv").write_text(
        "source_type,title,url,identifier,access_status,retrieved_date,notes\n",
        encoding="utf-8",
    )
    metadata = {
        "topic": args.topic,
        "question": args.question,
        "assumptions": args.assumptions,
        "created_date": today,
        "bundle_version": "mode-g-1.0",
    }
    (root / "evidence" / "metadata.json").write_text(
        json.dumps(metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(root)


if __name__ == "__main__":
    main()
