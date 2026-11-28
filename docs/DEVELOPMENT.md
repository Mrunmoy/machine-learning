# Development environment

## One supported setup path

Install Git and Nix, clone the repository, and run `./tools/bootstrap.sh`. The script
prints the official Nix installation command if Nix is absent. Complete that system
installation explicitly, open a new terminal, then rerun bootstrap. On Windows,
install a Linux distribution in WSL2 and run all commands inside that distribution.

The repository commits both `flake.nix` and `flake.lock`. The lock pins nixpkgs and
flake-utils; compiler, library and tool versions come from that pinned package set.
The original networking repository uses nixos-24.05; this project initially inherits
that package-set branch. Updating it is a separate reviewed dependency change.

The Nix shell provides GCC, Clang, clang-format, clang-tidy, ARM GCC, binutils, CMake,
Ninja, GoogleTest/GoogleMock, GDB, Python and gcovr. Python tooling uses only its
standard library. No pip installation or separate GoogleTest download is needed.
Tools and their transitive dependencies are downloaded into the Nix store, not Git.
A first setup requires network access; this is not an offline distribution.

| Dependency | Source / version authority |
|---|---|
| All compiler/build/test/analysis packages | nixpkgs revision in `flake.lock` |
| Shell composition helper | flake-utils revision in `flake.lock` |
| Package binaries and source hashes | The pinned nixpkgs package definitions |
| Initial Nix installation | https://nixos.org/download/ |
| Initial Git/Bash/curl | Host distribution packages |

## Commands and presets

Run `./tools/dev.sh help` for commands. Scripts resolve their own repository path,
so they also work when invoked from another current directory. They enter the pinned
shell automatically unless already inside it. They never silently use system tools.

To use an interactive shell:

```bash
nix --extra-experimental-features 'nix-command flakes' develop "path:$PWD" --no-write-lock-file
./tools/doctor.sh
cmake --preset host-debug
cmake --build --preset host-debug
ctest --preset host-debug
```

| Preset | Purpose |
|---|---|
| host-debug | GCC Debug and tests |
| host-clang | Clang Debug, tests and analysis compilation database |
| host-release | GCC Release and tests |
| host-sanitizers | GCC Debug with ASan/UBSan, excluding vptr because core disables RTTI |
| host-coverage | Separate GCC coverage instrumentation |
| host-minsize | MinSizeRel, host tests disabled |
| arm-cortex-m4 | ARM compile/link fixture, soft-float ABI, tests disabled |

Each preset has its own `build/<preset>` directory. Editor tooling can use the
corresponding `compile_commands.json`; launch the editor inside the Nix shell to
resolve the same headers and toolchain. No editor-specific configuration is required.

Experienced users may set `ML_USE_SYSTEM_TOOLS=1` to opt out of Nix, or invoke CMake
directly. They must supply CMake >= 3.21, Ninja, a C++20 GCC/Clang toolchain, Python 3.10+,
GoogleTest with GoogleMock and its CMake package, clang-format/clang-tidy compatible
with the checked-in configs, gcovr, binutils and ARM GCC for full verification.
This route is not the reproducible CI environment. The core has no Nix dependency.
GoogleTest must be discoverable through `CMAKE_PREFIX_PATH` for manual builds.

## Troubleshooting

- **Nix missing:** follow the installer link printed by bootstrap, then start a new shell.
- **Nix daemon/store permission error:** check the Nix installation and daemon; do not
  run project builds with sudo. Agent sandboxes may need explicit store access.
- **Download/proxy failure:** verify access to GitHub and the configured Nix binary
  cache (`cache.nixos.org` by default), then rerun bootstrap; downloads are cached.
- **Missing GoogleTest:** use `tools/dev.sh`, or configure your system CMake package path.
- **Wrong compiler in an existing build directory:** do not mix system and Nix tools
  in one build tree. Remove that generated `build/<preset>` directory and reconfigure.
- **Formatting differs:** use `./tools/dev.sh format-fix` to use the pinned formatter.
- **No production coverage yet:** N/A is expected during bootstrap; fixtures are excluded.
- **ARM executable will not run on the host:** this is an intentional compile/link
  check. Hardware execution needs a future board integration and startup/linker configuration.

`./tools/doctor.sh` reports current tool paths and versions. Bootstrap runs it inside
Nix, which is the relevant environment for reproducibility.

## Dependency maintenance

Update dependencies deliberately using `nix flake update` with flakes enabled, inspect
the `flake.lock` diff, run the full verification pipeline, and submit a dedicated PR.
Normal scripts use `--no-write-lock-file` and cannot silently update the lock.
Tracked checkouts use Nix's Git source filtering so ignored build output is not copied
into the Nix store. Source archives or initial untracked flakes fall back to a path
reference; in that fallback, clear unused generated build directories to limit copying.

## CI

GitHub-hosted Ubuntu runs the pinned Nix environment for a clean checkout. This avoids
assuming the reference project's private `charon` runner exists. Each workflow runs
bootstrap and the documented commands. Fork PRs receive the same unprivileged build
checks. No self-hosted credentials are exposed to fork code.

Coverage reports, ARM stack-usage output, and linker maps are uploaded as artifacts.
Branch protection must require the CI check in repository settings; a workflow file
cannot configure that server-side policy. Remote results must be recorded before
calling a milestone complete.

## Reviews

Bootstrap PR #1 is reviewed through the local CLI command below. GitHub cannot dispatch
the new workflow until it exists on the default branch; that branch initially contains
only the README. After bootstrap merges, the adapted Claude workflow is manually dispatched with a PR number and requires a
trusted self-hosted runner labeled `ml`, authenticated Claude CLI, Python and `gh`.
It checks out the default branch tooling and reviews the PR diff; it does not execute
the PR code. Do not trigger it on arbitrary self-hosted pull_request events.
The configured Claude account needs sufficient API credit or a working CLI subscription login.
An inherited `ANTHROPIC_API_KEY` takes precedence over an existing subscription login.
To deliberately use that login for a review, run:

```bash
python3 tools/claude_pr_review.py --repo Mrunmoy/machine-learning --pr 1 \
    --commit <current-pr-head-sha> --auth subscription
```

`--auth subscription` removes API-key/token overrides only from the Claude child process;
it does not modify your shell, credentials, or GitHub authentication. `--auth default`
preserves configured authentication. The manual workflow exposes the same choice.
Review generation has Claude tools disabled: it evaluates the supplied standard and diff.
Its script posts review comments to the selected PR. This capability needs explicit
review dispatch and is separate from the unprivileged build workflow.

Record up to three review rounds per chunk in the journal, including commit IDs,
findings, resolutions and validation. If mandatory findings remain after round three,
keep the chunk open and discuss scope rather than merging. An unavailable reviewer
is recorded as unavailable; it is never represented as a successful review.

Review execution is bounded to eight complete file batches, five minutes per Claude call,
and one minute per GitHub command. The workflow allows 60 minutes, including overhead.
Oversized reviews fail explicitly and should be split into smaller PRs. The coding
standard is required and loaded relative to the script regardless of caller directory.
