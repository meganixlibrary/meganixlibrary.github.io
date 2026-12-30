---
title: "nix.conf: Available settings: max-jobs"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-max-jobs"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: max-jobs

Maximum number of jobs that Nix tries to build locally in parallel.

The special value `auto` causes Nix to use the number of CPUs in your system. Use `0` to disable local builds and directly use the remote machines specified in [`builders`](builders.md). This doesn't affect derivations that have [`preferLocalBuild = true`](../../../language/advanced-attributes.md#preferlocalbuild), which are always built locally.

> **Note:** The number of CPU cores to use for each build job is independently determined by the [`cores`](cores.md) setting.

The setting can be overridden using the `--max-jobs` (`-j`) command line switch.

**Default:** `1`

**Deprecated alias:** `build-max-jobs`
