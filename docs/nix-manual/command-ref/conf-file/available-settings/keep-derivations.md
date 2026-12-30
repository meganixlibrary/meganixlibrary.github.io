---
title: "nix.conf: Available settings: keep-derivations"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-keep-derivations"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: keep-derivations

If `true` (default), the garbage collector keeps the derivations from which non-garbage store paths were built. If `false`, they are deleted unless explicitly registered as a root (or reachable from other roots).

Keeping derivation around is useful for querying and traceability (e.g., it allows you to ask with what dependencies or options a store path was built), so by default this option is on. Turn it off to save a bit of disk space (or a lot if `keep-outputs` is also turned on).

This option only applies to garbage collection of the whole store and does not affect deleting explicit paths.

**Default:** `true`

**Deprecated alias:** `gc-keep-derivations`
