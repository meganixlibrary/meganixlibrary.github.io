---
title: "programs.nm-applet"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.nm-applet"
license: "MIT"
options: 3
---

# programs.nm-applet

## `programs.nm-applet.enable`

Whether to enable nm-applet, a NetworkManager control applet for GNOME.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/nm-applet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nm-applet.nix)

## `programs.nm-applet.package`

The networkmanagerapplet package to use.

**Type:** `package`

**Default:**

```nix
pkgs.networkmanagerapplet
```

**Declared in:** [nixos/modules/programs/nm-applet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nm-applet.nix)

## `programs.nm-applet.indicator`

Whether to use indicator instead of status icon. It is needed for Appindicator environments, like Enlightenment.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/programs/nm-applet.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nm-applet.nix)
