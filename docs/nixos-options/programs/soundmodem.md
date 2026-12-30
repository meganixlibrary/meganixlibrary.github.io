---
title: "programs.soundmodem"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.soundmodem"
license: "MIT"
options: 2
---

# programs.soundmodem

## `programs.soundmodem.enable`

Whether to add Soundmodem to the global environment and configure a wrapper for 'soundmodemconfig' for users in the 'soundmodem' group.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/programs/soundmodem.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/soundmodem.nix)

## `programs.soundmodem.package`

The soundmodem package to use.

**Type:** `package`

**Default:**

```nix
pkgs.soundmodem
```

**Declared in:** [nixos/modules/programs/soundmodem.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/soundmodem.nix)
