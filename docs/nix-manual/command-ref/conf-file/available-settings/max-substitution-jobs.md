---
title: "nix.conf: Available settings: max-substitution-jobs"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-max-substitution-jobs"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: max-substitution-jobs

This option defines the maximum number of substitution jobs that Nix tries to run in parallel. The default is `16`. The minimum value one can choose is `1` and lower values are interpreted as `1`.

**Default:** `16`

**Deprecated alias:** `substitution-max-jobs`
