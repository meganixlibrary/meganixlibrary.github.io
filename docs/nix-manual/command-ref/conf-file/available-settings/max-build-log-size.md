---
title: "nix.conf: Available settings: max-build-log-size"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-max-build-log-size"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: max-build-log-size

This option defines the maximum number of bytes that a builder can write to its stdout/stderr. If the builder exceeds this limit, it's killed. A value of `0` (the default) means that there is no limit.

**Default:** `0`

**Deprecated alias:** `build-max-log-size`
