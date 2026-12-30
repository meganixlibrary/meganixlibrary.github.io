---
title: "nix.conf: Available settings: compress-build-log"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-compress-build-log"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: compress-build-log

If set to `true` (the default), build logs written to `/nix/var/log/nix/drvs` are compressed on the fly using bzip2. Otherwise, they are not compressed.

**Default:** `true`

**Deprecated alias:** `build-compress-log`
