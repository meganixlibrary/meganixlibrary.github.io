---
title: "services.sctd"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/sctd.html"
license: "MIT"
options: 3
---

# services.sctd

## `services.sctd.enable`

Whether to enable sctd.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/sctd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/sctd.nix)

## `services.sctd.package`

The sct package to use.

**Type:** `package`

**Default:**

```nix
pkgs.sct
```

**Declared in:** [home-manager/modules/services/sctd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/sctd.nix)

## `services.sctd.baseTemperature`

The base color temperature used by sctd, which should be between 2500 and 9000. See `sctd(1)` for more details.

**Type:** `integer between 2500 and 9000 (both inclusive)`

**Default:**

```nix
4500
```

**Declared in:** [home-manager/modules/services/sctd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/sctd.nix)
