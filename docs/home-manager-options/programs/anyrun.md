---
title: "programs.anyrun"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/anyrun.html"
license: "MIT"
options: 33
---

# programs.anyrun

## `programs.anyrun.enable`

Whether to enable anyrun.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/anyrun.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/anyrun.nix)

## `programs.anyrun.package`

The anyrun package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.anyrun
```

**Declared in:** [home-manager/modules/programs/anyrun.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/anyrun.nix)

## `programs.anyrun.config.closeOnClick`

Close window when a click outside the main box is received.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/anyrun.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/anyrun.nix)

## `programs.anyrun.config.extraConfig`

Extra lines to add inside the `Config()` object

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/anyrun.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/anyrun.nix)

## `programs.anyrun.config.height`

The minimum height of the runner, the runner will expand to fit all the entries.

This is a numeric option - pass either `{ absolute = int; };` or `{ fraction = float; };`. when using `absolute` it sets the absolute value in pixels, when using `fraction`, it sets a fraction of the width or height of the full screen (depends on exclusive zones and the settings related to them) window

**Type:** `submodule`

**Default:**

```nix
{
  absolute = 1;
}
```

**Example:**

```nix
''
  { absolute = 200; };
  or
  { fraction = 0.4; };
''
```

**Declared in:** [home-manager/modules/programs/anyrun.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/anyrun.nix)

## `programs.anyrun.config.height.absolute`

Absolute value in pixels.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/anyrun.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/anyrun.nix)

## `programs.anyrun.config.height.fraction`

Fraction of the screen.

**Type:** `null or floating point number`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/anyrun.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/anyrun.nix)

## `programs.anyrun.config.hideIcons`

Hide match and plugin info icons.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/anyrun.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/anyrun.nix)

## `programs.anyrun.config.hidePluginInfo`

Hide the plugin info panel.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/anyrun.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/anyrun.nix)

## `programs.anyrun.config.ignoreExclusiveZones`

Ignore exclusive zones, eg. Waybar.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/anyrun.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/anyrun.nix)

## `programs.anyrun.config.keybinds`

Navigation keybinds.

Setting this option to something else than `null` will remove the default keybinds.

**Type:** `null or (list of (submodule))`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/anyrun.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/anyrun.nix)

## `programs.anyrun.config.keybinds.*.action`

Action to trigger on keybind.

**Type:** `one of "close", "select", "up", "down"`

**Example:**

```nix
"close"
```

**Declared in:** [home-manager/modules/programs/anyrun.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/anyrun.nix)

## `programs.anyrun.config.keybinds.*.alt`

Require ALT to trigger the bind.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/anyrun.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/anyrun.nix)

## `programs.anyrun.config.keybinds.*.ctrl`

Require CTRL to trigger the bind.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/anyrun.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/anyrun.nix)

## `programs.anyrun.config.keybinds.*.key`

Name of the GDK keysym.

A list of possible values can be found at \[https://gitlab.gnome.org/GNOME/gtk/-/blob/main/gdk/gdkkeysyms.h\]

**Type:** `string`

**Example:**

```nix
"Escape"
```

**Declared in:** [home-manager/modules/programs/anyrun.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/anyrun.nix)

## `programs.anyrun.config.keybinds.*.shift`

Require SHIFT to trigger the bind.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/anyrun.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/anyrun.nix)

## `programs.anyrun.config.keyboardMode`

Layer shell keyboard mode

**Type:** `one of "Exclusive", "OnDemand"`

**Default:**

```nix
"Exclusive"
```

**Declared in:** [home-manager/modules/programs/anyrun.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/anyrun.nix)

## `programs.anyrun.config.layer`

Layer shell layer (background, bottom, top or overlay).

**Type:** `one of "background", "bottom", "top", "overlay"`

**Default:**

```nix
"overlay"
```

**Declared in:** [home-manager/modules/programs/anyrun.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/anyrun.nix)

## `programs.anyrun.config.maxEntries`

Limit amount of entries shown in total.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/anyrun.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/anyrun.nix)

## `programs.anyrun.config.plugins`

List of anyrun plugins to use. Can either be packages, absolute plugin paths, or strings.

**Type:** `null or (list of (package or string))`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/anyrun.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/anyrun.nix)

## `programs.anyrun.config.showResultsImmediately`

Show search results immediately when Anyrun starts.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/anyrun.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/anyrun.nix)

## `programs.anyrun.config.width`

The width of the runner.

This is a numeric option - pass either `{ absolute = int; };` or `{ fraction = float; };`. when using `absolute` it sets the absolute value in pixels, when using `fraction`, it sets a fraction of the width or height of the full screen (depends on exclusive zones and the settings related to them) window

**Type:** `submodule`

**Default:**

```nix
{
  absolute = 800;
}
```

**Example:**

```nix
''
  { absolute = 200; };
  or
  { fraction = 0.4; };
''
```

**Declared in:** [home-manager/modules/programs/anyrun.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/anyrun.nix)

## `programs.anyrun.config.width.absolute`

Absolute value in pixels.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/anyrun.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/anyrun.nix)

## `programs.anyrun.config.width.fraction`

Fraction of the screen.

**Type:** `null or floating point number`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/anyrun.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/anyrun.nix)

## `programs.anyrun.config.x`

The horizontal position, adjusted so that { relative = 0.5; } always centers the runner.

This is a numeric option - pass either `{ absolute = int; };` or `{ fraction = float; };`. when using `absolute` it sets the absolute value in pixels, when using `fraction`, it sets a fraction of the width or height of the full screen (depends on exclusive zones and the settings related to them) window

**Type:** `submodule`

**Default:**

```nix
{
  fraction = 0.5;
}
```

**Example:**

```nix
''
  { absolute = 200; };
  or
  { fraction = 0.4; };
''
```

**Declared in:** [home-manager/modules/programs/anyrun.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/anyrun.nix)

## `programs.anyrun.config.x.absolute`

Absolute value in pixels.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/anyrun.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/anyrun.nix)

## `programs.anyrun.config.x.fraction`

Fraction of the screen.

**Type:** `null or floating point number`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/anyrun.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/anyrun.nix)

## `programs.anyrun.config.y`

The vertical position, works the same as x.

This is a numeric option - pass either `{ absolute = int; };` or `{ fraction = float; };`. when using `absolute` it sets the absolute value in pixels, when using `fraction`, it sets a fraction of the width or height of the full screen (depends on exclusive zones and the settings related to them) window

**Type:** `submodule`

**Default:**

```nix
{
  fraction = 0.0;
}
```

**Example:**

```nix
''
  { absolute = 200; };
  or
  { fraction = 0.4; };
''
```

**Declared in:** [home-manager/modules/programs/anyrun.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/anyrun.nix)

## `programs.anyrun.config.y.absolute`

Absolute value in pixels.

**Type:** `null or signed integer`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/anyrun.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/anyrun.nix)

## `programs.anyrun.config.y.fraction`

Fraction of the screen.

**Type:** `null or floating point number`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/anyrun.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/anyrun.nix)

## `programs.anyrun.daemon.enable`

Enable running Anyrun as a daemon, allowing for faster startup speed.

This is required for the clipboard functionality

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/anyrun.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/anyrun.nix)

## `programs.anyrun.extraConfigFiles`

Extra files to put in `~/.config/anyrun`, a wrapper over [`xdg.configFile`](../xdg.md#xdgconfigfile).

**Type:** `attribute set`

**Default:**

```nix
{ }
```

**Example:**

```nix
''
  programs.anyrun.extraConfigFiles."plugin-name.ron".text = '''
    Config(
      some_option: true,
    )
  '''
''
```

**Declared in:** [home-manager/modules/programs/anyrun.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/anyrun.nix)

## `programs.anyrun.extraCss`

Extra CSS lines to add to `~/.config/anyrun/style.css`.

**Type:** `null or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/anyrun.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/anyrun.nix)
