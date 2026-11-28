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
if [[ "$(uname -s)" != Linux ]]; then
    printf '%s\n' 'Validated platform: Linux. On Windows, use WSL2. macOS is not validated.' >&2
    exit 1
fi
if ! command -v nix >/dev/null 2>&1; then
    printf '%s\n' \
        'Install Nix using the official instructions: https://nixos.org/download/' \
        'For standard Linux with systemd, the official multi-user installation command is:' \
        '  sh <(curl --proto "=https" --tlsv1.2 -L https://nixos.org/nix/install) --daemon' \
        'Then open a fresh terminal and rerun ./tools/bootstrap.sh.' \
        'This script does not modify system packages or run an installer automatically.' >&2
    exit 1
fi
if [[ ! -f "$repo_root/flake.lock" ]]; then
    printf '%s\n' 'Missing flake.lock: restore the committed lockfile before bootstrapping.' >&2
    exit 1
fi
nix --extra-experimental-features 'nix-command flakes' develop "$flake_ref" \
    --no-write-lock-file --command bash "$repo_root/tools/doctor.sh"
"$repo_root/tools/dev.sh" test
printf '%s\n' 'Bootstrap complete. Next: ./tools/dev.sh verify'
