---
title: "services.flameshot"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/flameshot.html"
license: "MIT"
options: 3
---

# services.flameshot

## `services.flameshot.enable`

Whether to enable Flameshot.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/flameshot.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/flameshot.nix)

## `services.flameshot.package`

The flameshot package to use.

**Type:** `package`

**Default:**

```nix
pkgs.flameshot
```

**Declared in:** [home-manager/modules/services/flameshot.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/flameshot.nix)

## `services.flameshot.settings`

Configuration to use for Flameshot. See <https://github.com/flameshot-org/flameshot/blob/master/flameshot.example.ini> for available options.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  General = {
    disabledTrayIcon = true;
    showStartupLaunchMessage = false;
  };
}
```

**Declared in:** [home-manager/modules/services/flameshot.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/flameshot.nix)
