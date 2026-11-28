#!/usr/bin/env bash
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Mrunmoy <mrunmoy@gmail.com>
set -euo pipefail
repo_root="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
# Prefer Git's tracked source filter; retain source-archive/untracked bootstrap support.
flake_ref="path:$repo_root"
if command -v git >/dev/null 2>&1 && \
    git -C "$repo_root" ls-files --error-unmatch flake.nix flake.lock >/dev/null 2>&1; then
    flake_ref="$repo_root"
fi
if [[ "${ML_DEV_SHELL:-}" == 1 || "${ML_USE_SYSTEM_TOOLS:-}" == 1 ]]; then
    exec python3 "$repo_root/tools/dev.py" "$@"
fi
if ! command -v nix >/dev/null 2>&1; then
    printf '%s\n' 'Nix is missing. Run ./tools/bootstrap.sh for setup instructions.' >&2
    exit 1
fi
exec nix --extra-experimental-features 'nix-command flakes' develop "$flake_ref" \
    --no-write-lock-file --command python3 "$repo_root/tools/dev.py" "$@"
