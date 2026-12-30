---
title: "services.hyprsunset"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/hyprsunset.html"
license: "MIT"
options: 6
---

# services.hyprsunset

## `services.hyprsunset.enable`

Whether to enable Hyprsunset, Hyprland's blue-light filter.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/hyprsunset.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/hyprsunset.nix)

## `services.hyprsunset.package`

The hyprsunset package to use.

**Type:** `package`

**Default:**

```nix
pkgs.hyprsunset
```

**Declared in:** [home-manager/modules/services/hyprsunset.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/hyprsunset.nix)

## `services.hyprsunset.extraArgs`

Additional command-line arguments to pass to `hyprsunset`.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--verbose"
]
```

**Declared in:** [home-manager/modules/services/hyprsunset.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/hyprsunset.nix)

## `services.hyprsunset.importantPrefixes`

List of prefix of attributes to source at the top of the config.

**Type:** `list of string`

**Default:**

```nix
[
  "$"
]
```

**Example:**

```nix
[
  "$"
]
```

**Declared in:** [home-manager/modules/services/hyprsunset.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/hyprsunset.nix)

## `services.hyprsunset.settings`

Hyprsunset configuration written in Nix. Entries with the same key should be written as lists. Variables' and colors' names should be quoted. See <https://wiki.hypr.land/Hypr-Ecosystem/hyprsunset/> for more examples.

**Type:** `Hyprsunset configuration value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  max-gamma = 150;

  profile = [
    {
      time = "7:30";
      identity = true;
    }
    {
      time = "21:00";
      temperature = 5000;
      gamma = 0.8;
    }
  ];
};
```

**Declared in:** [home-manager/modules/services/hyprsunset.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/hyprsunset.nix)

## `services.hyprsunset.systemdTarget`

Systemd target to bind to.

**Type:** `string`

**Default:**

```nix
config.wayland.systemd.target
```

**Example:**

```nix
"hyprland-session.target"
```

**Declared in:** [home-manager/modules/services/hyprsunset.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/hyprsunset.nix)
