---
title: "Dummy Store"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/store/types/dummy-store.html"
license: "LGPL-2.1-or-later"
nav: "Nix Store > Store Types > Dummy Store"
---

# Dummy Store

**Store URL format**: `dummy://`

This store type represents a store in memory. Store objects can be read and written, but only so long as the store is open. Once the store is closed, all data will be discarded.

It's useful when you want to use the Nix evaluator when no actual Nix store exists, e.g.

```console
# nix eval --store dummy:// --expr '1 + 2'
```

## Settings

### `path-info-cache-size`

Size of the in-memory store path metadata cache.

**Default:** `65536`

### `priority`

Priority of this store when used as a [substituter](../../command-ref/conf-file/available-settings/substituters.md). A lower value means a higher priority.

**Default:** `0`

### `read-only`

Make any sort of write fail instead of succeeding. No additional memory will be used, because no information needs to be stored.

**Default:** `true`

### `store`

Logical location of the Nix store, usually `/nix/store`.

Defaults to [`NIX_STORE_DIR`](../../command-ref/env-common.md#nix_store_dir) if unset.

Note that you can only copy store paths between stores if they have the same `store` setting.

**Default:** `/nix/store`

### `system-features`

Optional [system features](../../command-ref/conf-file/available-settings/system-features.md) available on the system this store uses to build derivations.

Example: `"kvm"`

**Default:** *machine-specific*

### `trusted`

Whether paths from this store can be used as substitutes even if they are not signed by a key listed in the [`trusted-public-keys`](../../command-ref/conf-file/available-settings/trusted-public-keys.md) setting.

**Default:** `false`

### `want-mass-query`

Whether this store can be queried efficiently for path validity when used as a [substituter](../../command-ref/conf-file/available-settings/substituters.md).

**Default:** `false`
