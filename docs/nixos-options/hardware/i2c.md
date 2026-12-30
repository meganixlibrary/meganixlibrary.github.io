---
title: "hardware.i2c"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=hardware.i2c"
license: "MIT"
options: 2
---

# hardware.i2c

## `hardware.i2c.enable`

Whether to enable i2c devices support. By default access is granted to users in the "i2c" group (will be created if non-existent) and any user with a seat, meaning logged on the computer locally .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/hardware/i2c.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/i2c.nix)

## `hardware.i2c.group`

Grant access to i2c devices (/dev/i2c-\*) to users in this group.

**Type:** `string`

**Default:**

```nix
"i2c"
```

**Declared in:** [nixos/modules/hardware/i2c.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/hardware/i2c.nix)
