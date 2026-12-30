---
title: "systemd.nspawn"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=systemd.nspawn"
license: "MIT"
options: 6
---

# systemd.nspawn

## `systemd.nspawn`

Definition of systemd-nspawn configurations.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/system/boot/systemd/nspawn.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/nspawn.nix)

## `systemd.nspawn.<name>.enable`

If set to false, this instance's configuration file will not be generated.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/systemd/nspawn.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/nspawn.nix)

## `systemd.nspawn.<name>.settings`

Settings for this nspawn instance, organized by section. See [`systemd.nspawn(5)`](https://www.freedesktop.org/software/systemd/man/systemd.nspawn.html) for available options.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/system/boot/systemd/nspawn.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/nspawn.nix)

## `systemd.nspawn.<name>.settings.Exec`

Options for the `[Exec]` section. See [`systemd.nspawn(5)`](https://www.freedesktop.org/software/systemd/man/systemd.nspawn.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Parameters = "/bin/sh";
}
```

**Declared in:** [nixos/modules/system/boot/systemd/nspawn.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/nspawn.nix)

## `systemd.nspawn.<name>.settings.Files`

Options for the `[Files]` section. See [`systemd.nspawn(5)`](https://www.freedesktop.org/software/systemd/man/systemd.nspawn.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Bind = [
    "/home/alice"
  ];
}
```

**Declared in:** [nixos/modules/system/boot/systemd/nspawn.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/nspawn.nix)

## `systemd.nspawn.<name>.settings.Network`

Options for the `[Network]` section. See [`systemd.nspawn(5)`](https://www.freedesktop.org/software/systemd/man/systemd.nspawn.html) for details.

**Type:** `attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Private = false;
}
```

**Declared in:** [nixos/modules/system/boot/systemd/nspawn.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/nspawn.nix)
