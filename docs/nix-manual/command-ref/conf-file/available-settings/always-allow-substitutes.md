---
title: "nix.conf: Available settings: always-allow-substitutes"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-always-allow-substitutes"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: always-allow-substitutes

If set to `true`, Nix ignores the [`allowSubstitutes`](../../../language/advanced-attributes.md) attribute in derivations and always attempt to use [available substituters](substituters.md).

**Default:** `false`
