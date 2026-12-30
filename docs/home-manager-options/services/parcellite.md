---
title: "services.parcellite"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/parcellite.html"
license: "MIT"
options: 3
---

# services.parcellite

## `services.parcellite.enable`

Whether to enable Parcellite.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/parcellite.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/parcellite.nix)

## `services.parcellite.package`

The parcellite package to use.

**Type:** `package`

**Default:**

```nix
pkgs.parcellite
```

**Example:**

```nix
pkgs.clipit
```

**Declared in:** [home-manager/modules/services/parcellite.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/parcellite.nix)

## `services.parcellite.extraOptions`

Command line arguments passed to Parcellite.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--no-icon"
]
```

**Declared in:** [home-manager/modules/services/parcellite.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/parcellite.nix)
