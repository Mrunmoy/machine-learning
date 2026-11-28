#!/usr/bin/env bash
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Mrunmoy <mrunmoy@gmail.com>
set -euo pipefail
repo_root="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
if [[ "$(uname -s)" != Linux ]]; then
    printf '%s
' 'Validated platform: Linux. On Windows, use WSL2. macOS is not validated.' >&2
    exit 1
fi
if ! command -v nix >/dev/null 2>&1; then
    printf '%s
' \
        'Install Nix using the official instructions: https://nixos.org/download/' \
        'For standard Linux with systemd, the official multi-user installation command is:' \
        '  sh <(curl --proto "=https" --tlsv1.2 -L https://nixos.org/nix/install) --daemon' \
        'Then open a fresh terminal and rerun ./tools/bootstrap.sh.' \
        'This script does not modify system packages or run an installer automatically.' >&2
    exit 1
fi
if [[ ! -f "$repo_root/flake.lock" ]]; then
    printf '%s
' 'Missing flake.lock: restore the committed lockfile before bootstrapping.' >&2
    exit 1
fi
nix --extra-experimental-features 'nix-command flakes' develop "path:$repo_root" \
    --no-write-lock-file --command bash "$repo_root/tools/doctor.sh"
"$repo_root/tools/dev.sh" test
printf '%s
' 'Bootstrap complete. Next: ./tools/dev.sh verify'
