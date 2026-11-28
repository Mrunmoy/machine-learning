#!/usr/bin/env bash
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Mrunmoy <mrunmoy@gmail.com>
set -euo pipefail
repo_root="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
if [[ "${ML_DEV_SHELL:-}" == 1 || "${ML_USE_SYSTEM_TOOLS:-}" == 1 ]]; then
    exec python3 "$repo_root/tools/dev.py" "$@"
fi
if ! command -v nix >/dev/null 2>&1; then
    printf '%s\n' 'Nix is missing. Run ./tools/bootstrap.sh for setup instructions.' >&2
    exit 1
fi
exec nix --extra-experimental-features 'nix-command flakes' develop "path:$repo_root" \
    --no-write-lock-file --command python3 "$repo_root/tools/dev.py" "$@"
