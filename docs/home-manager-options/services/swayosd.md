---
title: "services.swayosd"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/swayosd.html"
license: "MIT"
options: 4
---

# services.swayosd

## `services.swayosd.enable`

Whether to enable swayosd, a GTK based on screen display for keyboard shortcuts like caps-lock and volume.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/swayosd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/swayosd.nix)

## `services.swayosd.package`

The swayosd package to use.

**Type:** `package`

**Default:**

```nix
pkgs.swayosd
```

**Declared in:** [home-manager/modules/services/swayosd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/swayosd.nix)

## `services.swayosd.stylePath`

Use a custom Stylesheet file instead of looking for one.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/etc/xdg/swayosd/style.css"
```

**Declared in:** [home-manager/modules/services/swayosd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/swayosd.nix)

## `services.swayosd.topMargin`

OSD margin from top edge (0.5 would be screen center).

**Type:** `null or float between 0.0 and 1.0 (inclusive)`

**Default:**

```nix
null
```

**Example:**

```nix
1.0
```

**Declared in:** [home-manager/modules/services/swayosd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/swayosd.nix)
