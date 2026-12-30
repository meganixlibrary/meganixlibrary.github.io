---
title: "nix.conf: Available settings: allow-dirty-locks"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-allow-dirty-locks"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: allow-dirty-locks

> **Warning:** This setting is part of an [experimental feature](../../../development/experimental-features.md).
>
> To change this setting, make sure the [`flakes` experimental feature](../../../development/experimental-features.md#flakes) is enabled. For example, include the following in [`nix.conf`](../../conf-file.md):
>
> ```
> extra-experimental-features = flakes
> allow-dirty-locks = ...
> ```

Whether to allow dirty inputs (such as dirty Git workdirs) to be locked via their NAR hash. This is generally bad practice since Nix has no way to obtain such inputs if they are subsequently modified. Therefore lock files with dirty locks should generally only be used for local testing, and should not be pushed to other users.

**Default:** `false`
