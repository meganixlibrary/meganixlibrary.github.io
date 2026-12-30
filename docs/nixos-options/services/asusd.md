---
title: "services.asusd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.asusd"
license: "MIT"
options: 20
---

# services.asusd

## `services.asusd.enable`

Whether to enable the asusd service for ASUS ROG laptops.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/asusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/asusd.nix)

## `services.asusd.package`

The asusctl package to use.

**Type:** `package`

**Default:**

```nix
pkgs.asusctl
```

**Declared in:** [nixos/modules/services/hardware/asusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/asusd.nix)

## `services.asusd.animeConfig`

The content of /etc/asusd/anime.ron. See <https://asus-linux.org/manual/asusctl-manual/#anime-control>.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/hardware/asusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/asusd.nix)

## `services.asusd.animeConfig.source`

Path of the source file.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/hardware/asusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/asusd.nix)

## `services.asusd.animeConfig.text`

Text of the file.

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/hardware/asusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/asusd.nix)

## `services.asusd.asusdConfig`

The content of /etc/asusd/asusd.ron. See <https://asus-linux.org/manual/asusctl-manual/>.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/hardware/asusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/asusd.nix)

## `services.asusd.asusdConfig.source`

Path of the source file.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/hardware/asusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/asusd.nix)

## `services.asusd.asusdConfig.text`

Text of the file.

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/hardware/asusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/asusd.nix)

## `services.asusd.auraConfigs`

The content of /etc/asusd/aura\_\<name>.ron. See <https://asus-linux.org/manual/asusctl-manual/#led-keyboard-control>.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/hardware/asusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/asusd.nix)

## `services.asusd.auraConfigs.<name>.source`

Path of the source file.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/hardware/asusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/asusd.nix)

## `services.asusd.auraConfigs.<name>.text`

Text of the file.

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/hardware/asusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/asusd.nix)

## `services.asusd.fanCurvesConfig`

The content of /etc/asusd/fan_curves.ron. See <https://asus-linux.org/manual/asusctl-manual/#fan-curves>.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/hardware/asusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/asusd.nix)

## `services.asusd.fanCurvesConfig.source`

Path of the source file.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/hardware/asusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/asusd.nix)

## `services.asusd.fanCurvesConfig.text`

Text of the file.

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/hardware/asusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/asusd.nix)

## `services.asusd.profileConfig`

The content of /etc/asusd/profile.ron. See <https://asus-linux.org/manual/asusctl-manual/#profiles>.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/hardware/asusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/asusd.nix)

## `services.asusd.profileConfig.source`

Path of the source file.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/hardware/asusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/asusd.nix)

## `services.asusd.profileConfig.text`

Text of the file.

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/hardware/asusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/asusd.nix)

## `services.asusd.userLedModesConfig`

The content of /etc/asusd/asusd-user-ledmodes.ron. See <https://asus-linux.org/manual/asusctl-manual/#led-keyboard-control>.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/hardware/asusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/asusd.nix)

## `services.asusd.userLedModesConfig.source`

Path of the source file.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/hardware/asusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/asusd.nix)

## `services.asusd.userLedModesConfig.text`

Text of the file.

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/hardware/asusd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/asusd.nix)
