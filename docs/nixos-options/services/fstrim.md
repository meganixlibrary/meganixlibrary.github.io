---
title: "services.fstrim"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.fstrim"
license: "MIT"
options: 2
---

# services.fstrim

## `services.fstrim.enable`

Whether to enable periodic SSD TRIM of mounted partitions in background.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/fstrim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/fstrim.nix)

## `services.fstrim.interval`

How often we run fstrim. For most desktop and server systems a sufficient trimming frequency is once a week.

The format is described in [`systemd.time(7)`](https://www.freedesktop.org/software/systemd/man/systemd.time.html).

**Type:** `string`

**Default:**

```nix
"weekly"
```

**Declared in:** [nixos/modules/services/misc/fstrim.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/fstrim.nix)
