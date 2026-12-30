---
title: "nix.conf: Available settings: builders-use-substitutes"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-builders-use-substitutes"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: builders-use-substitutes

If set to `true`, Nix instructs [remote build machines](builders.md) to use their own [`substituters`](substituters.md) if available.

It means that remote build hosts fetch as many dependencies as possible from their own substituters (e.g, from `cache.nixos.org`) instead of waiting for the local machine to upload them all. This can drastically reduce build times if the network connection between the local machine and the remote build host is slow.

**Default:** `false`
