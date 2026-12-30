---
title: "services.slimserver"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.slimserver"
license: "MIT"
options: 3
---

# services.slimserver

## `services.slimserver.enable`

Whether to enable slimserver.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/audio/slimserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/slimserver.nix)

## `services.slimserver.package`

The slimserver package to use.

**Type:** `package`

**Default:**

```nix
pkgs.slimserver
```

**Declared in:** [nixos/modules/services/audio/slimserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/slimserver.nix)

## `services.slimserver.dataDir`

The directory where slimserver stores its state, tag cache, playlists etc.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/slimserver"
```

**Declared in:** [nixos/modules/services/audio/slimserver.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/audio/slimserver.nix)
