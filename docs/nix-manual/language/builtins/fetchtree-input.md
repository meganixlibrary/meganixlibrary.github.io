---
title: "Built-ins: fetchTree input"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/language/builtins.html#builtins-fetchTree"
license: "LGPL-2.1-or-later"
nav: "Nix Language > Built-ins"
part_of: "language/builtins.md"
---

# Built-ins: fetchTree input

> **Note:** This function is only available if the [`fetch-tree` experimental feature](../../development/experimental-features.md#fetch-tree) is enabled.
>
> For example, include the following in [`nix.conf`](../../command-ref/conf-file.md):
>
> ```
> extra-experimental-features = fetch-tree
> ```

Fetch a file system tree or a plain file using one of the supported backends and return an attribute set with:

- the resulting fixed-output [store path](../../store/store-path.md)
- the corresponding [NAR](../../store/file-system-object/content-address.md#nix-archive-nar) hash
- backend-specific metadata (currently not documented).

*input* must be an attribute set with the following attributes:

- `type` (String, required)

  One of the [supported source types](source-types.md). This determines other required and allowed input attributes.

- `narHash` (String, optional)

  The `narHash` parameter can be used to substitute the source of the tree. It also allows for verification of tree contents that may not be provided by the underlying transfer mechanism. If `narHash` is set, the source is first looked up is the Nix store and [substituters](../../command-ref/conf-file/available-settings/substituters.md), and only fetched if not available.

A subset of the output attributes of `fetchTree` can be re-used for subsequent calls to `fetchTree` to produce the same result again. That is, `fetchTree` is idempotent.

Downloads are cached in `$XDG_CACHE_HOME/nix`. The remote source is fetched from the network if both are true:

- A NAR hash is supplied and the corresponding store path is not [valid](../../glossary.md#validity), that is, not available in the store

  > **Note:** [Substituters](../../command-ref/conf-file/available-settings/substituters.md) are not used in fetching.

- There is no cache entry or the cache entry is older than [`tarball-ttl`](../../command-ref/conf-file/available-settings/tarball-ttl.md)
