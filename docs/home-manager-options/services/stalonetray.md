---
title: "services.stalonetray"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/stalonetray.html"
license: "MIT"
options: 4
---

# services.stalonetray

## `services.stalonetray.enable`

Whether to enable Stalonetray system tray.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/stalonetray.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/stalonetray.nix)

## `services.stalonetray.package`

The stalonetray package to use.

**Type:** `package`

**Default:**

```nix
pkgs.stalonetray
```

**Declared in:** [home-manager/modules/services/stalonetray.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/stalonetray.nix)

## `services.stalonetray.config`

Stalonetray configuration as a set of attributes.

**Type:** `attribute set of (null or string or boolean or signed integer)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  background = "#cccccc";
  decorations = null;
  geometry = "3x1-600+0";
  icon_size = 30;
  sticky = true;
}
```

**Declared in:** [home-manager/modules/services/stalonetray.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/stalonetray.nix)

## `services.stalonetray.extraConfig`

Additional configuration lines for stalonetrayrc.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  geometry 3x1-600+0
  decorations none
  icon_size 30
  sticky true
  background "#cccccc"
''
```

**Declared in:** [home-manager/modules/services/stalonetray.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/stalonetray.nix)
