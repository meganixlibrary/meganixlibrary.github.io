---
title: "nix.conf: Available settings: eval-profiler"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-eval-profiler"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: eval-profiler

Enables evaluation profiling. The following modes are supported:

- `flamegraph` stack sampling profiler. Outputs folded format, one line per stack (suitable for `flamegraph.pl` and compatible tools).

Use [`eval-profile-file`](eval-profile-file.md) to specify where the profile is saved.

See [Using the `eval-profiler`](../../../advanced-topics/eval-profiler.md).

**Default:** `disabled`
