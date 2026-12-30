---
title: "nix.conf: Available settings: commit-lock-file-summary"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-commit-lock-file-summary"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: commit-lock-file-summary

> **Warning:** This setting is part of an [experimental feature](../../../development/experimental-features.md).
>
> To change this setting, make sure the [`flakes` experimental feature](../../../development/experimental-features.md#flakes) is enabled. For example, include the following in [`nix.conf`](../../conf-file.md):
>
> ```
> extra-experimental-features = flakes
> commit-lock-file-summary = ...
> ```

The commit summary to use when committing changed flake lock files. If empty, the summary is generated based on the action performed.

**Default:** *empty*

**Deprecated alias:** `commit-lockfile-summary`
