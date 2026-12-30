---
title: "nix.conf: Available settings: flake-registry"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-flake-registry"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: flake-registry

> **Warning:** This setting is part of an [experimental feature](../../../development/experimental-features.md).
>
> To change this setting, make sure the [`flakes` experimental feature](../../../development/experimental-features.md#flakes) is enabled. For example, include the following in [`nix.conf`](../../conf-file.md):
>
> ```
> extra-experimental-features = flakes
> flake-registry = ...
> ```

Path or URI of the global flake registry.

When empty, disables the global flake registry.

**Default:** `https://channels.nixos.org/flake-registry.json`
