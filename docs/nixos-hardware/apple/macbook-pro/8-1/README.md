---
title: "MacBook Pro 8,1"
source: "nixos-hardware"
url: "https://github.com/NixOS/nixos-hardware/blob/d53962be76d4a0852b24401eb6c65904cfb3b7fb/apple/macbook-pro/8-1/README.md"
license: "CC0-1.0"
---

# MacBook Pro 8,1

## Enable unfree packages in your nix config for b43-firmware (wifi driver) to work

### For b43-firmware only (Ideal)

```nix
{lib, ...}:

{
  nixpkgs.config.allowUnfreePredicate = pkg: builtins.elem (lib.getName pkg) [
    "b43-firmware"
  ];
}
```

### For all packages

```nix
{
  nixpkgs.config.allowUnfree = true;
}
```
