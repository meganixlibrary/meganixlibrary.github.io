---
title: "nix.conf: Available settings: trace-import-from-derivation"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-trace-import-from-derivation"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: trace-import-from-derivation

By default, Nix allows [Import from Derivation](../../../language/import-from-derivation.md).

When this setting is `true`, Nix logs a warning indicating that it performed such an import. This option has no effect if `allow-import-from-derivation` is disabled.

**Default:** `false`
