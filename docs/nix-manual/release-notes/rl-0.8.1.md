---
title: "Release 0.8.1 (2005-04-13)"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/release-notes/rl-0.8.1.html"
license: "LGPL-2.1-or-later"
nav: "Releases > Release 0.8.1 (2005-04-13)"
---

# Release 0.8.1 (2005-04-13)

This is a bug fix release.

- Patch downloading was broken.

- The garbage collector would not delete paths that had references from invalid (but substitutable) paths.
