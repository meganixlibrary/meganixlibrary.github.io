---
title: "nix.conf: Available settings: secret-key-files"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-secret-key-files"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: secret-key-files

A whitespace-separated list of files containing secret (private) keys. These are used to sign locally-built paths. They can be generated using `nix-store --generate-binary-cache-key`. The corresponding public key can be distributed to other users, who can add it to `trusted-public-keys` in their `nix.conf`.

**Default:** *empty*
