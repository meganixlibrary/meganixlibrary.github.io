---
title: "nix.conf: Available settings: substituters"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-substituters"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: substituters

A list of [URLs of Nix stores](../../../store/types/index.md#store-url-format) to be used as substituters, separated by whitespace. A substituter is an additional [store](../../../glossary.md#store) from which Nix can obtain [store objects](../../../store/store-object.md) instead of building them.

Substituters are tried based on their priority value, which each substituter can set independently. Lower value means higher priority. The default is `https://cache.nixos.org`, which has a priority of 40.

At least one of the following conditions must be met for Nix to use a substituter:

- The substituter is in the [`trusted-substituters`](trusted-substituters.md) list
- The user calling Nix is in the [`trusted-users`](trusted-users.md) list

In addition, each store path should be trusted as described in [`trusted-public-keys`](trusted-public-keys.md)

**Default:** `https://cache.nixos.org/`

**Deprecated alias:** `binary-caches`
