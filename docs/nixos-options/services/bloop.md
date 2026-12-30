---
title: "services.bloop"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.bloop"
license: "MIT"
options: 2
---

# services.bloop

## `services.bloop.extraOptions`

Specifies additional command line argument to pass to bloop java process.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-J-Xmx2G"
  "-J-XX:MaxInlineLevel=20"
  "-J-XX:+UseParallelGC"
]
```

**Declared in:** [nixos/modules/services/development/bloop.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/bloop.nix)

## `services.bloop.install`

Whether to install a user service for the Bloop server.

The service must be manually started for each user with "systemctl --user start bloop".

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/development/bloop.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/development/bloop.nix)
