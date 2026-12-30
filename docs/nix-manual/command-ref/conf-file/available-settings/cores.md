---
title: "nix.conf: Available settings: cores"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-cores"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: cores

Sets the value of the `NIX_BUILD_CORES` environment variable in the [invocation of the `builder` executable](../../../store/building.md#environment-variables) of a derivation. The `builder` executable can use this variable to control its own maximum amount of parallelism.

For instance, in Nixpkgs, if the attribute `enableParallelBuilding` for the `mkDerivation` build helper is set to `true`, it passes the `-j${NIX_BUILD_CORES}` flag to GNU Make.

If set to `0`, nix will detect the number of CPU cores and pass this number via `NIX_BUILD_CORES`.

> **Note:** The number of parallel local Nix build jobs is independently controlled with the [`max-jobs`](max-jobs.md) setting.

**Default:** `0`

**Deprecated alias:** `build-cores`
