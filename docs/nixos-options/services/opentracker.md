---
title: "services.opentracker"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.opentracker"
license: "MIT"
options: 3
---

# services.opentracker

## `services.opentracker.enable`

Whether to enable opentracker.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/torrent/opentracker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/opentracker.nix)

## `services.opentracker.package`

The opentracker package to use.

**Type:** `package`

**Default:**

```nix
pkgs.opentracker
```

**Declared in:** [nixos/modules/services/torrent/opentracker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/opentracker.nix)

## `services.opentracker.extraOptions`

Configuration Arguments for opentracker See <https://erdgeist.org/arts/software/opentracker/> for all params

**Type:** `strings concatenated with " "`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/torrent/opentracker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/opentracker.nix)
