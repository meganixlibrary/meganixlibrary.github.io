---
title: "nix.conf: Available settings: allow-import-from-derivation"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-allow-import-from-derivation"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: allow-import-from-derivation

By default, Nix allows [Import from Derivation](../../../language/import-from-derivation.md).

With this option set to `false`, Nix throws an error when evaluating an expression that uses this feature, even when the required store object is readily available. This ensures that evaluation doesn't require any builds to take place, regardless of the state of the store.

**Default:** `true`
