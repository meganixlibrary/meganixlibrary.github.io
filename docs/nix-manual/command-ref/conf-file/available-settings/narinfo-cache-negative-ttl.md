---
title: "nix.conf: Available settings: narinfo-cache-negative-ttl"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-narinfo-cache-negative-ttl"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: narinfo-cache-negative-ttl

The TTL in seconds for negative lookups. If a store path is queried from a [substituter](substituters.md) but was not found, a negative lookup is cached in the local disk cache database for the specified duration.

Set to `0` to force updating the lookup cache.

To wipe the lookup cache completely:

```shell-session
$ rm $HOME/.cache/nix/binary-cache-v*.sqlite*
# rm /root/.cache/nix/binary-cache-v*.sqlite*
```

**Default:** `3600`
