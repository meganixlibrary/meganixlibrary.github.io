---
title: "systemd.coredump"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=systemd.coredump"
license: "MIT"
options: 2
---

# systemd.coredump

## `systemd.coredump.enable`

Whether core dumps should be processed by `systemd-coredump`. If disabled, core dumps appear in the current directory of the crashing process.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/systemd/coredump.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/coredump.nix)

## `systemd.coredump.settings.Coredump`

Settings for systemd-coredump. See [`coredump.conf(5)`](https://www.freedesktop.org/software/systemd/man/coredump.conf.html) for available options.

**Type:** `open submodule of attribute set of (systemd option)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Storage = "journal";
}
```

**Declared in:** [nixos/modules/system/boot/systemd/coredump.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/coredump.nix)
