---
title: "nix.conf: Available settings: store"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-store"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: store

The [URL of the Nix store](../../../store/types/index.md#store-url-format) to use for most operations.

See the [Store Types](../../../store/types/index.md) section of the manual for supported store types and settings.

Can be overridden by the [`NIX_REMOTE`](../../env-common.md#nix_remote) environment variable.

The default value is [`auto`](../../../store/types/index.md#auto-special-url).

**Default:** `auto`
