---
title: "hardware.pcmcia"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=hardware.pcmcia"
license: "MIT"
options: 3
---

# hardware.pcmcia

## `hardware.pcmcia.enable`

Enable this option to support PCMCIA card.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/hardware/pcmcia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/pcmcia.nix)

## `hardware.pcmcia.config`

Path to the configuration file which maps the memory, IRQs and ports used by the PCMCIA hardware.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/hardware/pcmcia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/pcmcia.nix)

## `hardware.pcmcia.firmware`

List of firmware used to handle specific PCMCIA card.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/hardware/pcmcia.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/pcmcia.nix)
