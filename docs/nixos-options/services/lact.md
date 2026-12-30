---
title: "services.lact"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.lact"
license: "MIT"
options: 3
---

# services.lact

## `services.lact.enable`

Whether to enable LACT, a tool for monitoring, configuring and overclocking GPUs.

> **Note:** If you are on an AMD GPU, it is recommended to enable overdrive mode by using `hardware.amdgpu.overdrive.enable = true;` in your configuration. See [LACT wiki](https://github.com/ilya-zlobintsev/LACT/wiki/Overclocking-(AMD)) for more information.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/lact.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/lact.nix)

## `services.lact.package`

The lact package to use.

**Type:** `package`

**Default:**

```nix
pkgs.lact
```

**Declared in:** [nixos/modules/services/hardware/lact.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/lact.nix)

## `services.lact.settings`

Settings for LACT.

The easiest method of acquiring the settings is to delete `/etc/lact/config.yaml`, enter your settings and look at the file.

> **Note:** When `settings` is populated, the config file will be a symbolic link and thus LACT daemon will not be able to modify it through the GUI.

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/hardware/lact.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/lact.nix)
