---
title: "nix.conf: Available settings: allowed-users"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-allowed-users"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: allowed-users

A list of user names, separated by whitespace. These users are allowed to connect to the Nix daemon.

You can specify groups by prefixing names with `@`. For instance, `@wheel` means all users in the `wheel` group. Also, you can allow all users by specifying `*`.

> **Note:** Trusted users (set in [`trusted-users`](trusted-users.md)) can always connect to the Nix daemon.

**Default:** `*`
