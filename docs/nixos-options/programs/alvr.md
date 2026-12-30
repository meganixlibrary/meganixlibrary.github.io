---
title: "programs.alvr"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.alvr"
license: "MIT"
options: 3
---

# programs.alvr

## `programs.alvr.enable`

Whether to enable ALVR, the VR desktop streamer.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/alvr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/alvr.nix)

## `programs.alvr.package`

The alvr package to use.

**Type:** `package`

**Default:**

```nix
pkgs.alvr
```

**Declared in:** [nixos/modules/programs/alvr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/alvr.nix)

## `programs.alvr.openFirewall`

Whether to open the default ports in the firewall for the ALVR server.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/alvr.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/alvr.nix)
