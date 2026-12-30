---
title: "services.dictd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.dictd"
license: "MIT"
options: 2
---

# services.dictd

## `services.dictd.enable`

Whether to enable the DICT.org dictionary server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/dictd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/dictd.nix)

## `services.dictd.DBs`

List of databases to make available.

**Type:** `list of package`

**Default:**

```nix
with pkgs.dictdDBs; [ wiktionary wordnet ]
```

**Example:**

```nix
[ pkgs.dictdDBs.nld2eng ]
```

**Declared in:** [nixos/modules/services/misc/dictd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/dictd.nix)
