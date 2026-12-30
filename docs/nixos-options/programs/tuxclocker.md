---
title: "programs.tuxclocker"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.tuxclocker"
license: "MIT"
options: 3
---

# programs.tuxclocker

## `programs.tuxclocker.enable`

Whether to enable TuxClocker, a hardware control and monitoring program .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/tuxclocker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tuxclocker.nix)

## `programs.tuxclocker.enabledNVIDIADevices`

Enable NVIDIA GPU controls for a device by index. Sets the `Coolbits` Xorg option to enable all TuxClocker controls.

**Type:** `list of signed integer`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  0
  1
]
```

**Declared in:** [nixos/modules/services/misc/tuxclocker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tuxclocker.nix)

## `programs.tuxclocker.useUnfree`

Whether to use components requiring unfree dependencies. Disabling this allows you to get everything from the binary cache.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/tuxclocker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/tuxclocker.nix)
