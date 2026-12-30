---
title: "networking.stevenblack"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=networking.stevenblack"
license: "MIT"
options: 4
---

# networking.stevenblack

## `networking.stevenblack.enable`

Whether to enable the stevenblack hosts file blocklist.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/config/stevenblack.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/stevenblack.nix)

## `networking.stevenblack.package`

The stevenblack-blocklist package to use.

**Type:** `package`

**Default:**

```nix
pkgs.stevenblack-blocklist
```

**Declared in:** [nixos/modules/config/stevenblack.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/stevenblack.nix)

## `networking.stevenblack.block`

Additional blocklist extensions.

**Type:** `list of (one of "fakenews", "gambling", "porn", "social")`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/config/stevenblack.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/stevenblack.nix)

## `networking.stevenblack.whitelist`

Domains to exclude from blocking.

**Type:** `list of string matching the pattern ^[a-zA-Z0-9_-]+([.][a-zA-Z0-9_-]+)+$`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "s.click.aliexpress.com"
]
```

**Declared in:** [nixos/modules/config/stevenblack.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/config/stevenblack.nix)
