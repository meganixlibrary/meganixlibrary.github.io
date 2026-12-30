---
title: "Nix32 Encoding"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/protocols/nix32.html"
license: "LGPL-2.1-or-later"
nav: "Formats and Protocols > Nix32 Encoding"
---

# Nix32 Encoding

Nix32 is Nix's variant of [Base32](https://en.wikipedia.org/wiki/Base32) encoding, used for [store path digests](store-path.md), hash output via [`nix hash`](../command-ref/new-cli/nix3-hash.md), and the [`outputHash`](../language/advanced-attributes.md#outputhash) derivation attribute.

## Alphabet

The Nix32 alphabet consists of these 32 characters:

```
0 1 2 3 4 5 6 7 8 9 a b c d f g h i j k l m n p q r s v w x y z
```

The letters `e`, `o`, `u`, and `t` are omitted.

## Byte Order

Nix32 encoding processes the hash bytes from the end (last byte first), while base-16 encoding processes from the beginning (first byte first).

Consequently, the string sort order is determined primarily by the first bytes for base-16, and by the last bytes for Nix32.
