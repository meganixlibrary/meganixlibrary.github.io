---
title: "Store Path"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/protocols/json/store-path.html"
license: "LGPL-2.1-or-later"
nav: "Formats and Protocols > JSON Formats > Store Path"
---

# Store Path

**Title:** Store Path

|              |          |
|--------------|----------|
| **Type**     | `string` |
| **Required** | No       |

**Description:** A [store path](../../store/store-path.md) identifying a store object.

This schema describes the JSON representation of store paths as used in various Nix JSON APIs.

> **Warning:** This JSON format is currently [**experimental**](../../development/experimental-features.md#nix-command) and subject to change.

## Format

Store paths in JSON are represented as strings containing just the hash and name portion, without the store directory prefix.

For example: `"g1w7hy3qg1w7hy3qg1w7hy3qg1w7hy3q-foo.drv"`

(If the store dir is `/nix/store`, then this corresponds to the path `/nix/store/g1w7hy3qg1w7hy3qg1w7hy3qg1w7hy3q-foo.drv`.)

## Structure

The format follows this pattern: `${digest}-${name}`

- **hash**: Digest rendered in [Nix32](../nix32.md) (20 hash bytes become 32 ASCII characters)
- **name**: The package name and optional version/suffix information

| Restrictions |  |
|----|----|
| **Min length** | 34 |
| **Must match regular expression** | `^[0123456789abcdfghijklmnpqrsvwxyz]{32}-.+$` [Test](https://regex101.com/?regex=%5E%5B0123456789abcdfghijklmnpqrsvwxyz%5D%7B32%7D-.%2B%24) |

------------------------------------------------------------------------

## Examples

### Simple store path

```json
"g1w7hy3qg1w7hy3qg1w7hy3qg1w7hy3q-foo.drv"
```
