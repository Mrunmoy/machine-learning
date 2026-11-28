#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Mrunmoy <mrunmoy@gmail.com>
"""Report static code (text) and RAM (data + bss) footprint for ml archives."""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path


def archive_sizes(path: Path, size_tool: str = "size") -> tuple[int, int, int]:
    """Return (text, data, bss) totals in bytes across all objects in an archive."""
    proc = subprocess.run(
        [size_tool, "--format=berkeley", str(path)],
        capture_output=True,
        text=True,
        check=True,
        timeout=30,
    )
    totals = [0, 0, 0]
    rows = 0
    for line in proc.stdout.splitlines():
        parts = line.split()
        if not parts or parts == ["text", "data", "bss", "dec", "hex", "filename"]:
            continue
        if len(parts) < 6:
            raise ValueError(f"Unrecognized size output for {path}: {line}")
        try:
            values = [int(value) for value in parts[:3]]
        except ValueError as error:
            raise ValueError(f"Invalid size row for {path}: {line}") from error
        if any(value < 0 for value in values):
            raise ValueError(f"Negative section size for {path}: {line}")
        totals = [total + value for total, value in zip(totals, values)]
        rows += 1
    if rows == 0:
        raise ValueError(f"No object sizes reported for {path}")
    return totals[0], totals[1], totals[2]


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--size", default="size")
    parser.add_argument("files", nargs="+")
    args = parser.parse_args(argv)
    rows: list[tuple[str, int, int, int]] = []
    tot_text = 0
    tot_data = 0
    tot_bss = 0

    for item in args.files:
        path = Path(item)
        if not path.exists():
            print(f"Missing archive: {path}", file=sys.stderr)
            return 2
        try:
            t, d, b = archive_sizes(path, args.size)
        except (OSError, ValueError, subprocess.SubprocessError) as error:
            print(f"Footprint error for {path}: {error}", file=sys.stderr)
            return 2
        rows.append((path.name, t, d, b))
        tot_text += t
        tot_data += d
        tot_bss += b

    lines = [
        "### Machine Learning Static Footprint",
        "",
        "| Archive | Code (`.text`) | Init Data (`.data`) | Zero RAM (`.bss`) | "
        "Flash (`.text+.data`) | Static RAM (`.data+.bss`) |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for name, t, d, b in rows:
        lines.append(f"| `{name}` | {t} B | {d} B | {b} B | {t + d} B | {d + b} B |")
    lines.append(
        f"| **Total** | **{tot_text} B** | **{tot_data} B** | **{tot_bss} B** "
        f"| **{tot_text + tot_data} B** | **{tot_data + tot_bss} B** |"
    )
    lines.append("")

    report = "\n".join(lines)
    print(report)

    summary_path = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary_path:
        with Path(summary_path).open("a", encoding="utf-8") as f:
            f.write(report + "\n")

    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
