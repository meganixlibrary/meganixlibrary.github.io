---
title: "nix.conf: Available settings: filetransfer-retry-attempts"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-filetransfer-retry-attempts"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: filetransfer-retry-attempts

The number of times Nix attempts a file transfer (download or upload) before giving up. Retries apply to transient failures: connection-level errors, HTTP 408, 429, and most 5xx responses. Authentication failures (401/403/407), 404/410, and other 4xx responses are not retried.

**Default:** `5`

**Deprecated alias:** `download-attempts`
