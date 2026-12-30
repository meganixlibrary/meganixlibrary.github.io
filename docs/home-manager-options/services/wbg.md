---
title: "services.wbg"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/wbg.html"
license: "MIT"
options: 4
---

# services.wbg

## `services.wbg.enable`

Whether to enable wbg, a super simple wallpaper application for Wayland compositors.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/wbg.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/wbg.nix)

## `services.wbg.package`

The wbg package to use.

**Type:** `package`

**Default:**

```nix
pkgs.wbg
```

**Declared in:** [home-manager/modules/services/wbg.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/wbg.nix)

## `services.wbg.extraArgs`

Extra command-line arguments to pass to wbg.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-s"
]
```

**Declared in:** [home-manager/modules/services/wbg.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/wbg.nix)

## `services.wbg.image`

Path to the wallpaper image.

**Type:** `absolute path or string`

**Declared in:** [home-manager/modules/services/wbg.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/wbg.nix)
