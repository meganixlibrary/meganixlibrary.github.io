---
title: "services.systemd-lock-handler"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.systemd-lock-handler"
license: "MIT"
options: 2
---

# services.systemd-lock-handler

## `services.systemd-lock-handler.enable`

Whether to enable systemd-lock-handler.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/system/systemd-lock-handler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/systemd-lock-handler.nix)

## `services.systemd-lock-handler.package`

The systemd-lock-handler package to use.

**Type:** `package`

**Default:**

```nix
pkgs.systemd-lock-handler
```

**Declared in:** [nixos/modules/services/system/systemd-lock-handler.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/systemd-lock-handler.nix)
