---
title: "nix.conf: Available settings: filetransfer-retry-delay"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-filetransfer-retry-delay"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: filetransfer-retry-delay

Initial delay in milliseconds before retrying a failed file transfer (download or upload). The delay doubles with each subsequent attempt (exponential backoff) and is subject to random jitter (see `filetransfer-retry-jitter`).

**Default:** `100`
