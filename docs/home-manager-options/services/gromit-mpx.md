---
title: "services.gromit-mpx"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/gromit-mpx.html"
license: "MIT"
options: 13
---

# services.gromit-mpx

## `services.gromit-mpx.enable`

Whether to enable Gromit-MPX annotation tool.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/gromit-mpx.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/gromit-mpx.nix)

## `services.gromit-mpx.package`

The gromit-mpx package to use.

**Type:** `package`

**Default:**

```nix
pkgs.gromit-mpx
```

**Declared in:** [home-manager/modules/services/gromit-mpx.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/gromit-mpx.nix)

## `services.gromit-mpx.extraConfig`

Extra configuration lines appended to `$XDG_CONFIG_HOME/gromit-mpx.cfg` after the declarations generated from [`services.gromit-mpx.tools`](#servicesgromit-mpxtools). Definition order is preserved. `HOTKEY` and `UNDOKEY` declarations here are overridden by the `hotKey` and `undoKey` command-line arguments. The file is written to the Nix store and must not contain secrets.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/services/gromit-mpx.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/gromit-mpx.nix)

## `services.gromit-mpx.hotKey`

A keysym or raw keycode that toggles the activation state of gromit-mpx. Set to `null` to disable the hotkey in which case you'll have to activate gromit-mpx manually using the command line.

**Type:** `null or string or (positive integer, meaning >0)`

**Default:**

```nix
"F9"
```

**Example:**

```nix
"Insert"
```

**Declared in:** [home-manager/modules/services/gromit-mpx.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/gromit-mpx.nix)

## `services.gromit-mpx.opacity`

Opacity of the drawing overlay.

**Type:** `float between 0.0 and 1.0 (inclusive)`

**Default:**

```nix
0.75
```

**Example:**

```nix
1.0
```

**Declared in:** [home-manager/modules/services/gromit-mpx.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/gromit-mpx.nix)

## `services.gromit-mpx.tools`

Tool definitions for gromit-mpx to use.

**Type:** `list of (submodule)`

**Default:**

```nix
[
  {
    color = "red";
    device = "default";
    size = 5;
    type = "pen";
  }
  {
    color = "blue";
    device = "default";
    modifiers = [
      "SHIFT"
    ];
    size = 5;
    type = "pen";
  }
  {
    color = "yellow";
    device = "default";
    modifiers = [
      "CONTROL"
    ];
    size = 5;
    type = "pen";
  }
  {
    arrowSize = 1;
    color = "green";
    device = "default";
    modifiers = [
      "2"
    ];
    size = 6;
    type = "pen";
  }
  {
    device = "default";
    modifiers = [
      "3"
    ];
    size = 75;
    type = "eraser";
  }
]
```

**Declared in:** [home-manager/modules/services/gromit-mpx.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/gromit-mpx.nix)

## `services.gromit-mpx.tools.*.arrowSize`

If not `null`, automatically draw an arrow at the end of a stroke with the given size.

**Type:** `null or (positive integer, meaning >0)`

**Default:**

```nix
null
```

**Example:**

```nix
2
```

**Declared in:** [home-manager/modules/services/gromit-mpx.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/gromit-mpx.nix)

## `services.gromit-mpx.tools.*.color`

The stroke (or recolor) color of the tool.

**Type:** `string`

**Default:**

```nix
"red"
```

**Example:**

```nix
"#ff00ff"
```

**Declared in:** [home-manager/modules/services/gromit-mpx.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/gromit-mpx.nix)

## `services.gromit-mpx.tools.*.device`

Use this tool with the given xinput device. The device with the name default works with any input.

**Type:** `string`

**Example:**

```nix
"default"
```

**Declared in:** [home-manager/modules/services/gromit-mpx.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/gromit-mpx.nix)

## `services.gromit-mpx.tools.*.modifiers`

Only activate this tool if the given modifiers are also active.

**Type:** `list of (one of "1", "2", "3", "4", "5", "SHIFT", "CONTROL", "ALT", "META")`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "SHIFT"
]
```

**Declared in:** [home-manager/modules/services/gromit-mpx.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/gromit-mpx.nix)

## `services.gromit-mpx.tools.*.size`

The tool size.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
5
```

**Example:**

```nix
3
```

**Declared in:** [home-manager/modules/services/gromit-mpx.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/gromit-mpx.nix)

## `services.gromit-mpx.tools.*.type`

Which type of tool this is.

**Type:** `one of "pen", "eraser", "recolor"`

**Default:**

```nix
"pen"
```

**Example:**

```nix
"eraser"
```

**Declared in:** [home-manager/modules/services/gromit-mpx.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/gromit-mpx.nix)

## `services.gromit-mpx.undoKey`

A keysym or raw keycode that causes gromit-mpx to undo the last stroke. Use this key along with the shift key to redo an undone stoke. Set to `null` to disable the undo hotkey.

**Type:** `null or string or (positive integer, meaning >0)`

**Default:**

```nix
"F10"
```

**Declared in:** [home-manager/modules/services/gromit-mpx.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/gromit-mpx.nix)
