---
title: "services.homed"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.homed"
license: "MIT"
options: 3
---

# services.homed

## `services.homed.enable`

Whether to enable systemd home area/user account manager.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/systemd/homed.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/homed.nix)

## `services.homed.promptOnFirstBoot`

Whether to enable interactively prompting for user creation on first boot .

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/systemd/homed.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/homed.nix)

## `services.homed.settings.Home`

Options for systemd-homed. See [`homed.conf(5)`](https://www.freedesktop.org/software/systemd/man/homed.conf.html) man page for available options.

**Type:** `open submodule of attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  DefaultFileSystemType = "btrfs";
  DefaultStorage = "luks";
}
```

**Declared in:** [nixos/modules/system/boot/systemd/homed.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/homed.nix)
