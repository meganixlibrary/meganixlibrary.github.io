---
title: "services.walker"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/walker.html"
license: "MIT"
options: 9
---

# services.walker

## `services.walker.enable`

Whether to enable walker.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/walker.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/walker.nix)

## `services.walker.enableElephantIntegration`

Whether to make Walker's systemd service depend on `services.elephant`.

**Type:** `boolean`

**Default:**

```nix
config.services.elephant.enable
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/walker.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/walker.nix)

## `services.walker.package`

The walker package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.walker
```

**Declared in:** [home-manager/modules/services/walker.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/walker.nix)

## `services.walker.settings`

Configuration settings for walker. All the available options can be found here: <https://github.com/abenz1267/walker/blob/master/resources/config.toml>

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  app_launch_prefix = "";
  as_window = false;
  close_when_open = false;
  disable_click_to_close = false;
  force_keyboard_focus = false;
  hotreload_theme = false;
  locale = "";
  monitor = "";
  terminal_title_flag = "";
  theme = "default";
  timeout = 0;
}
```

**Declared in:** [home-manager/modules/services/walker.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/walker.nix)

## `services.walker.systemd.enable`

Whatever to enable Walker's Systemd Unit.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/walker.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/walker.nix)

## `services.walker.theme`

The custom theme used by walker. Setting this option overrides `settings.theme`.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/services/walker.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/walker.nix)

## `services.walker.theme.layout`

The GTK XML layout used. See the default layout for the correct structure: <https://github.com/abenz1267/walker/tree/master/resources/themes/default>

**Type:** `attribute set of (absolute path or strings concatenated with "\n")`

**Default:**

```nix
{ }
```

**Example:**

```nix
{ "item" = ./myfile.xml; };
```

**Declared in:** [home-manager/modules/services/walker.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/walker.nix)

## `services.walker.theme.name`

The theme name.

**Type:** `string`

**Default:**

```nix
"nixos"
```

**Declared in:** [home-manager/modules/services/walker.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/walker.nix)

## `services.walker.theme.style`

The styling of the theme, written in GTK CSS.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/services/walker.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/walker.nix)
