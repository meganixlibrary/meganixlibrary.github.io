---
title: "services.xsuspender"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/xsuspender.html"
license: "MIT"
options: 4
---

# services.xsuspender

## `services.xsuspender.enable`

Whether to enable XSuspender.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/xsuspender.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/xsuspender.nix)

## `services.xsuspender.package`

The xsuspender package to use.

**Type:** `package`

**Default:**

```nix
pkgs.xsuspender
```

**Declared in:** [home-manager/modules/services/xsuspender.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/xsuspender.nix)

## `services.xsuspender.debug`

Whether to enable debug output.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/services/xsuspender.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/xsuspender.nix)

## `services.xsuspender.settings`

Configuration settings for XSuspender. No configuration file is managed when this is empty. The old `defaults` and `rules` options are aliases that retain their historical defaults at option-default priority. Ordinary settings assignments override those defaults. Sections configured only through settings use native defaults for omitted or null keys.

See <https://kernc.github.io/xsuspender/> for available settings.

**Type:** `attribute set of (open submodule of lazy attribute set of (INI atom (null, bool, int, float or string)))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Chromium = {
    match_wm_class_contains = "chromium-browser";
  };
  Default = {
    resume_every = 60;
    suspend_delay = 10;
  };
}
```

**Declared in:** [home-manager/modules/services/xsuspender.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/xsuspender.nix)
