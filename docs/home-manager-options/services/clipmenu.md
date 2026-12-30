---
title: "services.clipmenu"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/clipmenu.html"
license: "MIT"
options: 3
---

# services.clipmenu

## `services.clipmenu.enable`

Whether to enable clipmenu, the clipboard management daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/clipmenu.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/clipmenu.nix)

## `services.clipmenu.package`

The clipmenu package to use.

**Type:** `package`

**Default:**

```nix
pkgs.clipmenu
```

**Declared in:** [home-manager/modules/services/clipmenu.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/clipmenu.nix)

## `services.clipmenu.launcher`

Launcher command, if not set, `dmenu` will be used by default.

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"rofi"
```

**Declared in:** [home-manager/modules/services/clipmenu.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/clipmenu.nix)
