---
title: "services.wlock"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.wlock"
license: "MIT"
options: 2
---

# services.wlock

## `services.wlock.enable`

Whether to enable wlock, a Wayland sessionlocker using the ext-session-lock-v1 protocol.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/desktops/wlock.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/wlock.nix)

## `services.wlock.package`

The wlock package to use.

**Type:** `package`

**Default:**

```nix
pkgs.wlock
```

**Declared in:** [nixos/modules/services/desktops/wlock.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/desktops/wlock.nix)
