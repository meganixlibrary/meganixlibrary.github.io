---
title: "nix.conf: Available settings: filetransfer-retry-jitter"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-filetransfer-retry-jitter"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: filetransfer-retry-jitter

Whether to apply random jitter to retry delays. When enabled, each retry waits for a random duration between 0 and the computed delay ("full jitter"), which spreads out retry storms from many clients.

Disable for deterministic retry timing (primarily useful for tests).

**Default:** `true`
