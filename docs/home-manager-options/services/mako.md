---
title: "services.mako"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/mako.html"
license: "MIT"
options: 4
---

# services.mako

## `services.mako.enable`

Whether to enable mako.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/mako.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mako.nix)

## `services.mako.package`

The mako package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.mako
```

**Declared in:** [home-manager/modules/services/mako.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mako.nix)

## `services.mako.extraConfig`

Additional configuration lines to inject directly into the generated config file.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
[urgency=low]
border-color=#b8bb26
```

**Declared in:** [home-manager/modules/services/mako.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mako.nix)

## `services.mako.settings`

Configuration settings for mako. Can include both global settings and sections. All available options can be found here: <https://github.com/emersion/mako/blob/master/doc/mako.5.scd>.

**Type:** `attribute set of (INI atom (null, bool, int, float or string) or attribute set of (INI atom (null, bool, int, float or string)))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "actionable=true" = {
    anchor = "top-left";
  };
  actions = true;
  anchor = "top-right";
  background-color = "#000000";
  border-color = "#FFFFFF";
  border-radius = 0;
  default-timeout = 0;
  font = "monospace 10";
  height = 100;
  icons = true;
  ignore-timeout = false;
  layer = "top";
  margin = 10;
  markup = true;
  width = 300;
}
```

**Declared in:** [home-manager/modules/services/mako.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mako.nix)
