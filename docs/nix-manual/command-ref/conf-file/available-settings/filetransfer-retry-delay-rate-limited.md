---
title: "nix.conf: Available settings: filetransfer-retry-delay-rate-limited"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-filetransfer-retry-delay-rate-limited"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: filetransfer-retry-delay-rate-limited

Initial delay in milliseconds before retrying a file transfer that failed with a rate-limit response (HTTP 429 or 503). The delay doubles with each subsequent attempt.

Servers may send a `Retry-After` header specifying a longer delay; when present, Nix respects the larger of the two values.

**Default:** `5000`
