#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Mrunmoy <mrunmoy@gmail.com>
"""Run repository build profiles without duplicating their configuration."""

from pathlib import Path
import json
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def visible_profiles(document):
    return {preset["name"] for preset in document["configurePresets"] if not preset.get("hidden")}


PROFILES = visible_profiles(json.loads((ROOT / "CMakePresets.json").read_text()))


def run(command, timeout=1200):
    print("+ " + " ".join(str(arg) for arg in command), flush=True)
    subprocess.run(command, cwd=ROOT, check=True, timeout=timeout)


def production_files():
    return sorted(
        p
        for p in (ROOT / "src").rglob("*")
        if p.suffix in {".hpp", ".cpp"} and "tests" not in p.relative_to(ROOT / "src").parts
    )


def sources():
    return sorted(
        str(p.relative_to(ROOT))
        for folder in ("src", "tests", "examples")
        for p in (ROOT / folder).rglob("*")
        if p.suffix in {".hpp", ".cpp"}
    )


def build(profile):
    run(["cmake", "--preset", profile])
    run(["cmake", "--build", "--preset", profile])


def test(profile):
    if profile in {"host-minsize", "arm-cortex-m4"}:
        raise ValueError("This profile has no host tests; use build or embedded.")
    build(profile)
    run(["ctest", "--preset", profile])


def allocation(profile):
    run(
        [
            "cmake",
            "--build",
            "--preset",
            profile,
            "--target",
            "ml_verify_no_alloc",
            "ml_report_footprint",
        ]
    )


def coverage():
    if not production_files():
        print("Coverage: N/A — no production C++ code; infrastructure fixtures are excluded.")
        return
    test("host-coverage")
    run(
        [
            "gcovr",
            "--root",
            ".",
            "--filter",
            "src/",
            "--exclude",
            ".*/tests/.*",
            "--fail-under-line",
            "90",
            "--fail-under-branch",
            "90",
            "--print-summary",
            "--html-details",
            "build/host-coverage/coverage.html",
            "build/host-coverage",
        ]
    )


def analysis():
    build("host-clang")
    database = json.loads((ROOT / "build/host-clang/compile_commands.json").read_text())
    owned = {str((ROOT / source).resolve()) for source in sources()}
    compiled = {
        str((Path(entry.get("directory", ROOT)) / entry["file"]).resolve()) for entry in database
    }
    for source in sorted(compiled & owned):
        run(["clang-tidy", "-p", "build/host-clang", source])


def format_sources(fix=False):
    files = sources()
    for source in files:
        for line in (ROOT / source).read_text().splitlines():
            if line.lstrip().startswith("#include") and ".." in line:
                raise ValueError(f"Relative include prohibited: {source}: {line}")
    if files:
        run(["clang-format", *(["-i"] if fix else ["--dry-run", "--Werror"]), *files])


def embedded():
    build("arm-cortex-m4")
    allocation("arm-cortex-m4")


def tool_tests():
    run([sys.executable, "-m", "unittest", "discover", "-s", "tools/tests", "-v"])


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    command = args[0] if args else "help"
    profile = args[1] if len(args) > 1 else "host-debug"
    commands = {
        "build",
        "test",
        "format",
        "format-fix",
        "analysis",
        "coverage",
        "embedded",
        "verify",
        "tool-tests",
        "help",
    }
    if command not in commands or len(args) > 2 or profile not in PROFILES:
        print("Invalid command/profile. Run tools/dev.sh help.", file=sys.stderr)
        return 2
    if len(args) > 1 and command not in {"build", "test"}:
        print("Only build and test accept a profile.", file=sys.stderr)
        return 2
    try:
        if command == "build":
            build(profile)
        elif command == "test":
            test(profile)
        elif command in {"format", "format-fix"}:
            format_sources(command == "format-fix")
        elif command == "analysis":
            analysis()
        elif command == "coverage":
            coverage()
        elif command == "embedded":
            embedded()
        elif command == "tool-tests":
            tool_tests()
        elif command == "verify":
            tool_tests()
            format_sources()
            for name in ("host-debug", "host-clang", "host-release", "host-sanitizers"):
                test(name)
            build("host-minsize")
            allocation("host-minsize")
            analysis()
            coverage()
            embedded()
        else:
            print(
                "Usage: tools/dev.sh COMMAND [PROFILE]\n"
                "Commands: build, test, format, format-fix, analysis, coverage, "
                "embedded, tool-tests, verify\n"
                "Profiles: " + ", ".join(sorted(PROFILES))
            )
        return 0
    except subprocess.CalledProcessError as error:
        return error.returncode if error.returncode > 0 else 1
    except (OSError, ValueError, subprocess.TimeoutExpired) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
