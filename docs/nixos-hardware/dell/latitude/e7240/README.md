---
title: "dell/latitude/e7240"
source: "nixos-hardware"
url: "https://github.com/NixOS/nixos-hardware/blob/d53962be76d4a0852b24401eb6c65904cfb3b7fb/dell/latitude/e7240/README.md"
license: "CC0-1.0"
---

# dell/latitude/e7240

On some kernel versions user ashgillman has experiences suspend issues
(see https://bugzilla.redhat.com/show_bug.cgi?id=1597481).

Try:

```nix
boot.kernelPackages = pkgs.linuxPackages_4_14;
```
