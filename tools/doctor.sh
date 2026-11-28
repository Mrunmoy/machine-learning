#!/usr/bin/env bash
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Mrunmoy <mrunmoy@gmail.com>
set -euo pipefail
missing=0
for tool in g++ clang++ cmake ninja clang-format clang-tidy gcovr python3 arm-none-eabi-g++ \
    arm-none-eabi-nm arm-none-eabi-size nm size; do
    if command -v "$tool" >/dev/null 2>&1; then
        printf '%s: %s\n' "$tool" "$(command -v "$tool")"
        "$tool" --version | head -n 1 || true
    else
        printf 'Missing tool: %s\n' "$tool" >&2
        missing=1
    fi
done
if [[ "${ML_DEV_SHELL:-}" != 1 ]]; then
    printf '%s\n' 'Outside the pinned environment. Run ./tools/bootstrap.sh to check Nix tools.'
fi
if [[ "$missing" == 1 ]]; then
    printf '%s\n' 'Run ./tools/bootstrap.sh; see docs/DEVELOPMENT.md for troubleshooting.' >&2
fi
exit "$missing"
