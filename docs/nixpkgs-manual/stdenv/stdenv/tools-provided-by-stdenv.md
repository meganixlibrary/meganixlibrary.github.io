---
title: "The Standard Environment: Tools provided by stdenv"
source: "nixpkgs-manual"
url: "https://nixos.org/manual/nixpkgs/stable/#sec-tools-of-stdenv"
license: "MIT"
part_of: "stdenv/stdenv.md"
---

# The Standard Environment: Tools provided by stdenv

The standard environment provides the following packages:

- The GNU C Compiler, configured with C and C++ support.
- GNU coreutils (contains a few dozen standard Unix commands).
- GNU findutils (contains `find`).
- GNU diffutils (contains `diff`, `cmp`).
- GNU `sed`.
- GNU `grep`.
- GNU `awk`.
- GNU `tar`.
- `gzip`, `bzip2` and `xz`.
- GNU Make.
- Bash. This is the shell used for all builders in the Nix Packages collection. Not using `/bin/sh` removes a large source of portability problems.
- The `patch` command.

On Linux, `stdenv` also includes the `patchelf` utility.
