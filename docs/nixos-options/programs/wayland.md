---
title: "programs.wayland"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.wayland"
license: "MIT"
options: 1
---

# programs.wayland

## `programs.wayland.miracle-wm.enable`

Whether to enable miracle-wm, a tiling Mir based Wayland compositor. You can manually launch miracle-wm by executing "exec miracle-wm" on a TTY, or launch it from a display manager. Consult the USERGUIDE.md at <https://github.com/mattkae/miracle-wm> for information on how to use & configure it .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/wayland/miracle-wm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/wayland/miracle-wm.nix)
