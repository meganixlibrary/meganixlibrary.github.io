---
title: "services.lldpd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.lldpd"
license: "MIT"
options: 2
---

# services.lldpd

## `services.lldpd.enable`

Whether to enable Link Layer Discovery Protocol Daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/lldpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/lldpd.nix)

## `services.lldpd.extraArgs`

List of command line parameters for lldpd

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-c"
  "-k"
  "-I eth0"
]
```

**Declared in:** [nixos/modules/services/networking/lldpd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/lldpd.nix)
