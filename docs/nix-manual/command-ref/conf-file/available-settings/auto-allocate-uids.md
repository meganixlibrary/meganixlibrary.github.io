---
title: "nix.conf: Available settings: auto-allocate-uids"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-auto-allocate-uids"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: auto-allocate-uids

> **Warning:** This setting is part of an [experimental feature](../../../development/experimental-features.md).
>
> To change this setting, make sure the [`auto-allocate-uids` experimental feature](../../../development/experimental-features.md#auto-allocate-uids) is enabled. For example, include the following in [`nix.conf`](../../conf-file.md):
>
> ```
> extra-experimental-features = auto-allocate-uids
> auto-allocate-uids = ...
> ```

Whether to select UIDs for builds automatically, instead of using the users in `build-users-group`.

UIDs are allocated starting at 872415232 (0x34000000) on Linux and 56930 on macOS.

**Default:** `false`
