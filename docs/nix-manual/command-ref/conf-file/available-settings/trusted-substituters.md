---
title: "nix.conf: Available settings: trusted-substituters"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-trusted-substituters"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: trusted-substituters

A list of [Nix store URLs](../../../store/types/index.md#store-url-format), separated by whitespace. These are not used by default, but users of the Nix daemon can enable them by specifying [`substituters`](substituters.md).

Unprivileged users (those set in only [`allowed-users`](allowed-users.md) but not [`trusted-users`](trusted-users.md)) can pass as `substituters` only those URLs listed in `trusted-substituters`.

**Default:** *empty*

**Deprecated alias:** `trusted-binary-caches`
