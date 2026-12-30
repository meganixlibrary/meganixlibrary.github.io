---
title: "nix.conf: Available settings: experimental-features"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-experimental-features"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: experimental-features

Experimental features that are enabled.

Example:

```
experimental-features = nix-command flakes
```

The following experimental features are available:

- [`auto-allocate-uids`](../../../development/experimental-features.md#auto-allocate-uids)
- [`blake3-hashes`](../../../development/experimental-features.md#blake3-hashes)
- [`ca-derivations`](../../../development/experimental-features.md#ca-derivations)
- [`cgroups`](../../../development/experimental-features.md#cgroups)
- [`configurable-impure-env`](../../../development/experimental-features.md#configurable-impure-env)
- [`daemon-trust-override`](../../../development/experimental-features.md#daemon-trust-override)
- [`dynamic-derivations`](../../../development/experimental-features.md#dynamic-derivations)
- [`external-builders`](../../../development/experimental-features.md#external-builders)
- [`fetch-closure`](../../../development/experimental-features.md#fetch-closure)
- [`fetch-tree`](../../../development/experimental-features.md#fetch-tree)
- [`flakes`](../../../development/experimental-features.md#flakes)
- [`git-hashing`](../../../development/experimental-features.md#git-hashing)
- [`impure-derivations`](../../../development/experimental-features.md#impure-derivations)
- [`local-overlay-store`](../../../development/experimental-features.md#local-overlay-store)
- [`mounted-ssh-store`](../../../development/experimental-features.md#mounted-ssh-store)
- [`nix-command`](../../../development/experimental-features.md#nix-command)
- [`parse-toml-timestamps`](../../../development/experimental-features.md#parse-toml-timestamps)
- [`pipe-operators`](../../../development/experimental-features.md#pipe-operators)
- [`read-only-local-store`](../../../development/experimental-features.md#read-only-local-store)
- [`recursive-nix`](../../../development/experimental-features.md#recursive-nix)
- [`verified-fetches`](../../../development/experimental-features.md#verified-fetches)

Experimental features are [further documented in the manual](../../../development/experimental-features.md).

**Default:** *empty*
