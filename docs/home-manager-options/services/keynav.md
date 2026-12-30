---
title: "services.keynav"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/keynav.html"
license: "MIT"
options: 3
---

# services.keynav

## `services.keynav.enable`

Whether to enable keynav.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/keynav.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/keynav.nix)

## `services.keynav.package`

The keynav package to use.

**Type:** `package`

**Default:**

```nix
pkgs.keynav
```

**Declared in:** [home-manager/modules/services/keynav.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/keynav.nix)

## `services.keynav.settings`

Configuration for keynav written to `$XDG_CONFIG_HOME/keynav/keynavrc`. Each attribute name is a key binding and the value is the action. See <https://github.com/jordansissel/keynav/blob/master/keynav.pod> for available bindings and actions.

**Type:** `attribute set of (atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "2" = "doubleclick,end";
  "4" = "click 4";
  "5" = "click 5";
}
```

**Declared in:** [home-manager/modules/services/keynav.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/keynav.nix)
