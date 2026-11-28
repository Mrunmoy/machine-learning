#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Mrunmoy <mrunmoy@gmail.com>
"""Verify that compiled ml library archives reference no heap allocation symbols."""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path


FORBIDDEN_SYMBOLS: frozenset[str] = frozenset(
    {
        "malloc",
        "calloc",
        "realloc",
        "free",
        "aligned_alloc",
        "posix_memalign",
        "strdup",
        "strndup",
        # Itanium C++ ABI allocating operator new / delete
        "_Znwm",
        "_Znwj",
        "_Znam",
        "_Znaj",
        "_ZnwmSt11align_val_t",
        "_ZnwjSt11align_val_t",
        "_ZnajSt11align_val_t",
        "_ZnwjRKSt9nothrow_t",
        "_ZnajRKSt9nothrow_t",
        "_ZdlPvj",
        "_ZdaPvj",
        "_ZnamSt11align_val_t",
        "_ZnwmRKSt9nothrow_t",
        "_ZnamRKSt9nothrow_t",
        "_ZdlPv",
        "_ZdlPvm",
        "_ZdaPv",
        "_ZdaPvm",
        "_ZdlPvSt11align_val_t",
        "_ZdaPvSt11align_val_t",
        # Exception / RTTI runtime hooks (must not appear in -fno-exceptions -fno-rtti libs)
        "__cxa_throw",
        "__cxa_allocate_exception",
        "__cxa_begin_catch",
        "__dynamic_cast",
        "__cxa_rethrow",
        "__cxa_end_catch",
        "__cxa_free_exception",
        "__gxx_personality_v0",
        "_Unwind_Resume",
    }
)


def check_archive(path: Path, nm: str = "nm") -> list[str]:
    proc = subprocess.run(
        [nm, "-u", str(path)],
        capture_output=True,
        text=True,
        check=True,
        timeout=30,
    )

    violations: list[str] = []
    current_obj = str(path.name)
    for line in proc.stdout.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.endswith(":"):
            current_obj = stripped[:-1]
            continue
        parts = stripped.split()
        sym = parts[-1]
        # Strip GLIBC version suffix (e.g., malloc@GLIBC_2.2.5)
        base_sym = sym.split("@", 1)[0]
        allocating_operator = re.fullmatch(
            r"_Zn[aw][mj](?:St11align_val_t)?(?:RKSt9nothrow_t)?"
            r"|_Zd[la]Pv(?:[mj])?(?:St11align_val_t)?(?:RKSt9nothrow_t)?",
            base_sym,
        )
        type_info = base_sym.startswith(("_ZTI", "_ZTVN10__cxxabiv1"))
        throw_helper = re.match(r"_ZSt\d+__throw_", base_sym)
        if base_sym in FORBIDDEN_SYMBOLS or allocating_operator or type_info or throw_helper:
            violations.append(f"{path.name}({current_obj}): forbidden undefined symbol '{sym}'")
    return violations


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--nm", default="nm")
    parser.add_argument("files", nargs="+")
    args = parser.parse_args(argv)
    files = args.files
    all_violations: list[str] = []
    for item in files:
        path = Path(item)
        if not path.exists():
            print(f"Missing target file: {path}", file=sys.stderr)
            return 2
        all_violations.extend(check_archive(path, args.nm))

    if all_violations:
        print("Dynamic allocation / exception / RTTI verification FAILED:", file=sys.stderr)
        for v in all_violations:
            print(f"  - {v}", file=sys.stderr)
        return 1

    print(
        "Verified zero dynamic allocation / exception / RTTI symbols "
        f"across {len(files)} archive(s)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
