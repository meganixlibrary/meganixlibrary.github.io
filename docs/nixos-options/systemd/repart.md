---
title: "systemd.repart"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=systemd.repart"
license: "MIT"
options: 2
---

# systemd.repart

## `systemd.repart.enable`

Grow and add partitions to a partition table. systemd-repart only works with GPT partition tables.

To run systemd-repart while in the initrd, see `options.boot.initrd.systemd.repart.enable`.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/systemd/repart.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/repart.nix)

## `systemd.repart.partitions`

Specify partitions as a set of the names of the definition files as the key and the partition configuration as its value. The partition configuration can use all upstream options. See [`repart.d(5)`](https://www.freedesktop.org/software/systemd/man/repart.d.html) for all available options.

**Type:** `attribute set of attribute set of (string or signed integer or boolean or list of string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "10-root" = {
    Type = "root";
  };
  "20-home" = {
    SizeMaxBytes = "2G";
    SizeMinBytes = "512M";
    Type = "home";
  };
}
```

**Declared in:** [nixos/modules/system/boot/systemd/repart.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/systemd/repart.nix)
