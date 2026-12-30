---
title: "services.g810-led"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.g810-led"
license: "MIT"
options: 4
---

# services.g810-led

## `services.g810-led.enable`

Whether to enable g810-led, a Linux LED controller for some Logitech G Keyboards.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/g810-led.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/g810-led.nix)

## `services.g810-led.package`

The g810-led package to use.

**Type:** `package`

**Default:**

```nix
pkgs.g810-led
```

**Declared in:** [nixos/modules/services/hardware/g810-led.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/g810-led.nix)

## `services.g810-led.earlySetup`

Whether to enable g810-led in early stage initrd.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/hardware/g810-led.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/g810-led.nix)

## `services.g810-led.profile`

Keyboard profile to apply at boot time.

The upstream repository provides [example configurations](https://github.com/MatMoul/g810-led/tree/master/sample_profiles).

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Example:**

```nix
''
  # G810-LED Profile (turn all keys on)
  
  # Set all keys on
  a ffffff
  
  # Commit changes
  c
''
```

**Declared in:** [nixos/modules/services/hardware/g810-led.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/hardware/g810-led.nix)
