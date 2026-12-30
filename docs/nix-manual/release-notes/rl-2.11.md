---
title: "Release 2.11 (2022-08-24)"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/release-notes/rl-2.11.html"
license: "LGPL-2.1-or-later"
nav: "Releases > Release 2.11 (2022-08-25)"
---

# Release 2.11 (2022-08-24)

- `nix copy` now copies the store paths in parallel as much as possible (again). This doesn't apply for the `daemon` and `ssh-ng` stores which copy everything in one batch to avoid latencies issues.
