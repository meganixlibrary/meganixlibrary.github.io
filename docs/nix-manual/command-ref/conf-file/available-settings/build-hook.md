---
title: "nix.conf: Available settings: build-hook"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-build-hook"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: build-hook

The path to the helper program that executes remote builds.

Nix communicates with the build hook over `stdio` using a custom protocol to request builds that cannot be performed directly by the Nix daemon. The default value is the internal Nix binary that implements remote building.

> **Important:** Change this setting only if you really know what you’re doing.

**Default:** `nix __build-remote`
