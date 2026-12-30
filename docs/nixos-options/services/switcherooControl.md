---
title: "services.switcherooControl"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.switcherooControl"
license: "MIT"
options: 2
---

# services.switcherooControl

## `services.switcherooControl.enable`

Whether to enable switcheroo-control, a D-Bus service to check the availability of dual-GPU.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/video/switcheroo-control.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/video/switcheroo-control.nix)

## `services.switcherooControl.package`

The switcheroo-control package to use.

**Type:** `package`

**Default:**

```nix
pkgs.switcheroo-control
```

**Declared in:** [nixos/modules/hardware/video/switcheroo-control.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/video/switcheroo-control.nix)
