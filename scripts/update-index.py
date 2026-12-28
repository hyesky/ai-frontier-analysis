#!/usr/bin/env python3
"""Rebuild INDEX.md from reports/YYYY-MM-DD/README.md folders."""
from datetime import datetime
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "reports"
INDEX = ROOT / "INDEX.md"
START = "<!-- DAILY_REPORTS_START -->"
END = "<!-- DAILY_REPORTS_END -->"
DATE_RE = re.compile(r"^\\d{4}-\\d{2}-\\d{2}$")


def main() -> None:
    entries = []
    if REPORTS.exists():
        for folder in REPORTS.iterdir():
            if not folder.is_dir() or not DATE_RE.match(folder.name):
                continue
            try:
                datetime.strptime(folder.name, "%Y-%m-%d")
            except ValueError:
                continue
            report = folder / "README.md"
            if report.is_file():
                title = folder.name
                for line in report.read_text(encoding="utf-8").splitlines():
                    if line.startswith("# "):
                        title = line[2:].strip()
                        break
                entries.append((folder.name, title))

    entries.sort(key=lambda item: item[0], reverse=True)
    listing = "\\n".join(
        f"- [{date} — {title}](reports/{date}/README.md) · "
        f"[来源记录](reports/{date}/sources.md)"
        for date, title in entries
    ) or "暂无已归档日报。"

    current = INDEX.read_text(encoding="utf-8") if INDEX.exists() else (
        "# 每日研究简报索引\\n\\n"
        "> 日期以 America/Los_Angeles 时区为准，最新日期置顶。\\n\\n"
    )
    if START not in current or END not in current:
        raise SystemExit(f"INDEX.md must contain {START} and {END} markers")
    before, rest = current.split(START, 1)
    _, after = rest.split(END, 1)
    INDEX.write_text(
        before + START + "\\n" + listing + "\\n" + END + after,
        encoding="utf-8",
    )
    print(f"Indexed {len(entries)} report(s).")


if __name__ == "__main__":
    main()
