---
title: "Store: Format"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/protocols/json/store.html#format-1"
license: "LGPL-2.1-or-later"
nav: "Formats and Protocols > JSON Formats > Store"
part_of: "protocols/json/store.md"
---

# Store: Format

Store paths in JSON are represented as strings containing just the hash and name portion, without the store directory prefix.

For example: `"g1w7hy3qg1w7hy3qg1w7hy3qg1w7hy3q-foo.drv"`

(If the store dir is `/nix/store`, then this corresponds to the path `/nix/store/g1w7hy3qg1w7hy3qg1w7hy3qg1w7hy3q-foo.drv`.)
