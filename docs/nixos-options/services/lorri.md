---
title: "services.lorri"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.lorri"
license: "MIT"
options: 2
---

# services.lorri

## `services.lorri.enable`

Enables the daemon for `lorri`, a nix-shell replacement for project development. The socket-activated daemon starts on the first request issued by the `lorri` command.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/development/lorri.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/lorri.nix)

## `services.lorri.package`

The lorri package to use.

**Type:** `package`

**Default:**

```nix
pkgs.lorri
```

**Declared in:** [nixos/modules/services/development/lorri.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/lorri.nix)
