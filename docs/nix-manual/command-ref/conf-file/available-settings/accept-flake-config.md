---
title: "nix.conf: Available settings: accept-flake-config"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-accept-flake-config"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: accept-flake-config

> **Warning:** This setting is part of an [experimental feature](../../../development/experimental-features.md).
>
> To change this setting, make sure the [`flakes` experimental feature](../../../development/experimental-features.md#flakes) is enabled. For example, include the following in [`nix.conf`](../../conf-file.md):
>
> ```
> extra-experimental-features = flakes
> accept-flake-config = ...
> ```

Whether to accept Nix configuration settings from a flake without prompting.

**Default:** `false`
