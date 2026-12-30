---
title: "nix.conf: Available settings: trusted-users"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-trusted-users"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: trusted-users

A list of user names, separated by whitespace. These users will have additional rights when connecting to the Nix daemon, such as the ability to specify additional [substituters](substituters.md), or to import unsigned realisations or unsigned input-addressed store objects.

You can also specify groups by prefixing names with `@`. For instance, `@wheel` means all users in the `wheel` group.

> **Warning:** Adding a user to `trusted-users` is essentially equivalent to giving that user root access to the system. For example, the user can access or replace store path contents that are critical for system security.

**Default:** `root`
