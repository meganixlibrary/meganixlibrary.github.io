---
title: "services.gpm"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.gpm"
license: "MIT"
options: 2
---

# services.gpm

## `services.gpm.enable`

Whether to enable GPM, the General Purpose Mouse daemon, which enables mouse support in virtual consoles.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/ttys/gpm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/ttys/gpm.nix)

## `services.gpm.protocol`

Mouse protocol to use.

**Type:** `string`

**Default:**

```nix
"ps/2"
```

**Declared in:** [nixos/modules/services/ttys/gpm.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/ttys/gpm.nix)
