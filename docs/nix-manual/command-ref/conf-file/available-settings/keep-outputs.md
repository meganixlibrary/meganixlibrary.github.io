---
title: "nix.conf: Available settings: keep-outputs"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-keep-outputs"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: keep-outputs

If `true`, the garbage collector keeps the outputs of non-garbage derivations. If `false` (default), outputs are deleted unless they are GC roots themselves (or reachable from other roots).

In general, outputs must be registered as roots separately. However, even if the output of a derivation is registered as a root, the collector still deletes store paths that are used only at build time (e.g., the C compiler, or source tarballs downloaded from the network). To prevent it from doing so, set this option to `true`.

This option only applies to garbage collection of the whole store and does not affect deleting explicit paths.

**Default:** `false`

**Deprecated alias:** `gc-keep-outputs`
