---
title: "boot.kexec"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=boot.kexec"
license: "MIT"
options: 1
---

# boot.kexec

## `boot.kexec.enable`

Whether to enable kexec.

**Type:** `boolean`

**Default:**

```nix
lib.meta.availableOn pkgs.stdenv.hostPlatform pkgs.kexec-tools
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/system/boot/kexec.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/system/boot/kexec.nix)
