---
title: "The Standard Environment: Purity in Nixpkgs"
source: "nixpkgs-manual"
url: "https://nixos.org/manual/nixpkgs/stable/#sec-purity-in-nixpkgs"
license: "MIT"
part_of: "stdenv/stdenv.md"
---

# The Standard Environment: Purity in Nixpkgs

*Measures taken to prevent dependencies on packages outside the store, and what you can do to prevent them.*

GCC doesn’t search in locations such as `/usr/include`. In fact, attempts to add such directories through the `-I` flag are filtered out. Likewise, the linker (from GNU binutils) doesn’t search in standard locations such as `/usr/lib`. Programs built on Linux are linked against a GNU C Library that likewise doesn’t search in the default system locations.
