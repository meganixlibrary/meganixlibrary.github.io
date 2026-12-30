---
title: "Release 0.9.2 (2005-09-21)"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/release-notes/rl-0.9.2.html"
license: "LGPL-2.1-or-later"
nav: "Releases > Release 0.9.2 (2005-09-21)"
---

# Release 0.9.2 (2005-09-21)

This bug fix release fixes two problems on Mac OS X:

- If Nix was linked against statically linked versions of the ATerm or Berkeley DB library, there would be dynamic link errors at runtime.

- `nix-pull` and `nix-push` intermittently failed due to race conditions involving pipes and child processes with error messages such as `open2: open(GLOB(0x180b2e4), >&=9) failed: Bad file descriptor at /nix/bin/nix-pull line 77` (issue `NIX-14`).
