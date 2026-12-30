---
title: "services.urxvtd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.urxvtd"
license: "MIT"
options: 2
---

# services.urxvtd

## `services.urxvtd.enable`

Enable urxvtd, the urxvt terminal daemon. To use urxvtd, run "urxvtc".

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/x11/urxvtd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/urxvtd.nix)

## `services.urxvtd.package`

The rxvt-unicode package to use.

**Type:** `package`

**Default:**

```nix
pkgs.rxvt-unicode
```

**Declared in:** [nixos/modules/services/x11/urxvtd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/x11/urxvtd.nix)
