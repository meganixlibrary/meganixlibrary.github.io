---
title: "Dell Precision 5490"
source: "nixos-hardware"
url: "https://github.com/NixOS/nixos-hardware/blob/d53962be76d4a0852b24401eb6c65904cfb3b7fb/dell/precision/5490/README.md"
license: "CC0-1.0"
---

# Dell Precision 5490

Linux kernel versions prior to 6.7 may not function correctly with the internal monitor, as official support was introduced in version 6.7 (https://www.phoronix.com/news/Linux-6.7-Intel-Meteor-Lake-Gfx). You can enable experimental support by adding the following parameter:

```
boot.kernelParams = [ "i915.force_probe=7d55" ];
```

However, this may lead to some screen tearing.

If possible, you might benefit from a newer kernel, for example:
```
boot.kernelPackages = pkgs.linuxPackages_latest;
```
as it seems to work without any issues.
