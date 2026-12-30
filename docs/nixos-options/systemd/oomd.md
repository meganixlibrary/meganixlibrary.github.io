---
title: "systemd.oomd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=systemd.oomd"
license: "MIT"
options: 5
---

# systemd.oomd

## `systemd.oomd.enable`

Whether to enable the `systemd-oomd` OOM killer.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/systemd/oomd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/oomd.nix)

## `systemd.oomd.enableRootSlice`

Whether to enable oomd on the root slice (`-.slice`).

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/systemd/oomd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/oomd.nix)

## `systemd.oomd.enableSystemSlice`

Whether to enable oomd on the system slice (`system.slice`).

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/systemd/oomd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/oomd.nix)

## `systemd.oomd.enableUserSlices`

Whether to enable oomd on all user slices (`user@.slice`) and all user owned slices.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/systemd/oomd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/oomd.nix)

## `systemd.oomd.settings.OOM`

Settings option for systemd-oomd. See [`oomd.conf(5)`](https://www.freedesktop.org/software/systemd/man/oomd.conf.html) for available options.

**Type:** `open submodule of attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  DefaultMemoryPressureLimit = "60%";
}
```

**Declared in:** [nixos/modules/system/boot/systemd/oomd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/oomd.nix)
