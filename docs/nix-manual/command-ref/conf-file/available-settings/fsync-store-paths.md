---
title: "nix.conf: Available settings: fsync-store-paths"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-fsync-store-paths"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: fsync-store-paths

Whether to call `fsync()` on store paths before registering them, to flush them to disk. This improves robustness in case of system crashes, but reduces performance. The default is `false`.

**Default:** `false`
