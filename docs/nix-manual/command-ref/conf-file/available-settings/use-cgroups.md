---
title: "nix.conf: Available settings: use-cgroups"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-use-cgroups"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: use-cgroups

Whether to execute builds inside cgroups. This is only supported on Linux.

Cgroups are required and enabled automatically for derivations that require the `uid-range` system feature.

**Default:** `false`
