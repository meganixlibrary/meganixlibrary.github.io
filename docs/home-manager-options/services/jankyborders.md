---
title: "services.jankyborders"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/jankyborders.html"
license: "MIT"
options: 5
---

# services.jankyborders

## `services.jankyborders.enable`

Whether to enable jankyborders.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/jankyborders.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/jankyborders.nix)

## `services.jankyborders.package`

The jankyborders package to use.

**Type:** `package`

**Default:**

```nix
pkgs.jankyborders
```

**Declared in:** [home-manager/modules/services/jankyborders.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/jankyborders.nix)

## `services.jankyborders.errorLogFile`

Absolute path to log all stderr output.

**Type:** `null or absolute path or string`

**Default:**

```nix
${config.home.homeDirectory}/Library/Logs/jankyborders/err.log
```

**Example:**

```nix
"/Users/khaneliman/Library/Logs/jankyborders.log"
```

**Declared in:** [home-manager/modules/services/jankyborders.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/jankyborders.nix)

## `services.jankyborders.outLogFile`

Absolute path to log all stdout output.

**Type:** `null or absolute path or string`

**Default:**

```nix
${config.home.homeDirectory}/Library/Logs/jankyborders/out.log
```

**Example:**

```nix
"/Users/khaneliman/Library/Logs/jankyborders.log"
```

**Declared in:** [home-manager/modules/services/jankyborders.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/jankyborders.nix)

## `services.jankyborders.settings`

Configuration settings to passed to `borders` in `$XDG_CONFIG_HOME/borders/bordersc`. See <https://github.com/FelixKratz/JankyBorders> for the documentation.

**Type:** `attribute set of anything`

**Default:**

```nix
{ }
```

**Example:**

```nix
        {
          style=round;
	        width=6.0;
	        hidpi="off";
	        active_color="0xffe2e2e3";
	        inactive_color="0xff414550";
        }
```

**Declared in:** [home-manager/modules/services/jankyborders.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/jankyborders.nix)
