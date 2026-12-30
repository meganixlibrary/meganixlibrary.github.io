---
title: "security.soteria"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=security.soteria"
license: "MIT"
options: 2
---

# security.soteria

## `security.soteria.enable`

Whether to enable Soteria, a Polkit authentication agent for any desktop environment.

> **Note:** You should only enable this if you are on a Desktop Environment that does not provide a graphical polkit authentication agent, or you are on a standalone window manager or Wayland compositor.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/security/soteria.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/soteria.nix)

## `security.soteria.package`

The soteria package to use.

**Type:** `package`

**Default:**

```nix
pkgs.soteria
```

**Declared in:** [nixos/modules/security/soteria.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/security/soteria.nix)
