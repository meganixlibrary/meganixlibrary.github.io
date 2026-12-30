---
title: "services.xscreensaver"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/xscreensaver.html"
license: "MIT"
options: 3
---

# services.xscreensaver

## `services.xscreensaver.enable`

Whether to enable XScreenSaver.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/xscreensaver.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/xscreensaver.nix)

## `services.xscreensaver.package`

The xscreensaver package to use.

**Type:** `package`

**Default:**

```nix
pkgs.xscreensaver
```

**Declared in:** [home-manager/modules/services/xscreensaver.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/xscreensaver.nix)

## `services.xscreensaver.settings`

The settings to use for XScreenSaver.

**Type:** `attribute set of (boolean or signed integer or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  fadeTicks = 20;
  lock = false;
  mode = "blank";
}
```

**Declared in:** [home-manager/modules/services/xscreensaver.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/xscreensaver.nix)
