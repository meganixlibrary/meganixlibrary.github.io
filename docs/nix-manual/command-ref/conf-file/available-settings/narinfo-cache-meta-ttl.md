---
title: "nix.conf: Available settings: narinfo-cache-meta-ttl"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-narinfo-cache-meta-ttl"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: narinfo-cache-meta-ttl

The TTL in seconds for caching binary cache metadata (i.e. `/nix-cache-info`). This determines how long information about a binary cache (such as its store directory, priority, and whether it wants mass queries) is considered valid before being refreshed.

**Default:** `604800`
