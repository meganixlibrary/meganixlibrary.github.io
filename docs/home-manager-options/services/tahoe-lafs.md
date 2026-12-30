---
title: "services.tahoe-lafs"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/tahoe-lafs.html"
license: "MIT"
options: 2
---

# services.tahoe-lafs

## `services.tahoe-lafs.enable`

Whether to enable Tahoe-LAFS.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/tahoe-lafs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/tahoe-lafs.nix)

## `services.tahoe-lafs.package`

The tahoe-lafs package to use.

**Type:** `package`

**Default:**

```nix
pkgs.tahoe-lafs
```

**Declared in:** [home-manager/modules/services/tahoe-lafs.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/tahoe-lafs.nix)
