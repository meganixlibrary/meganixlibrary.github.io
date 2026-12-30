---
title: "nix.conf: Available settings: filetransfer-retry-max-delay"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-filetransfer-retry-max-delay"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: filetransfer-retry-max-delay

Ceiling on the exponential backoff delay in milliseconds. This does not cap server-provided `Retry-After` values, which are honored as-is.

**Default:** `60000`
