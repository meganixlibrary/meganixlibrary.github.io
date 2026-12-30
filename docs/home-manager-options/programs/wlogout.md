---
title: "programs.wlogout"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/wlogout.html"
license: "MIT"
options: 11
---

# programs.wlogout

## `programs.wlogout.enable`

Whether to enable wlogout.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/wlogout.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/wlogout.nix)

## `programs.wlogout.package`

The wlogout package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.wlogout
```

**Declared in:** [home-manager/modules/programs/wlogout.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/wlogout.nix)

## `programs.wlogout.layout`

Layout configuration for wlogout, see <https://github.com/ArtsyMacaw/wlogout#config> for supported values.

**Type:** `list of (open submodule of (JSON value))`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    action = "systemctl poweroff";
    keybind = "s";
    label = "shutdown";
    text = "Shutdown";
  }
]
```

**Declared in:** [home-manager/modules/programs/wlogout.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/wlogout.nix)

## `programs.wlogout.layout.*.action`

Command to execute when clicked.

**Type:** `absolute path or string`

**Default:**

```nix
""
```

**Example:**

```nix
"systemctl poweroff"
```

**Declared in:** [home-manager/modules/programs/wlogout.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/wlogout.nix)

## `programs.wlogout.layout.*.circular`

Make button circular.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/wlogout.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/wlogout.nix)

## `programs.wlogout.layout.*.height`

Relative height of tile.

**Type:** `null or integer or floating point number between 0 and 1 (both inclusive)`

**Default:**

```nix
null
```

**Example:**

```nix
0.5
```

**Declared in:** [home-manager/modules/programs/wlogout.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/wlogout.nix)

## `programs.wlogout.layout.*.keybind`

Keyboard character to trigger this action.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"s"
```

**Declared in:** [home-manager/modules/programs/wlogout.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/wlogout.nix)

## `programs.wlogout.layout.*.label`

CSS label of button.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"shutdown"
```

**Declared in:** [home-manager/modules/programs/wlogout.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/wlogout.nix)

## `programs.wlogout.layout.*.text`

Text displayed on button.

**Type:** `string`

**Default:**

```nix
""
```

**Example:**

```nix
"Shutdown"
```

**Declared in:** [home-manager/modules/programs/wlogout.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/wlogout.nix)

## `programs.wlogout.layout.*.width`

Relative width of tile.

**Type:** `null or integer or floating point number between 0 and 1 (both inclusive)`

**Default:**

```nix
null
```

**Example:**

```nix
0.5
```

**Declared in:** [home-manager/modules/programs/wlogout.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/wlogout.nix)

## `programs.wlogout.style`

CSS style of the bar.

See <https://github.com/ArtsyMacaw/wlogout#style> for the documentation.

If the value is set to a path literal, then the path will be used as the css file.

**Type:** `null or absolute path or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Example:**

```nix
''
  window {
    background: #16191C;
  }
  
  button {
    color: #AAB2BF;
  }
''
```

**Declared in:** [home-manager/modules/programs/wlogout.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/wlogout.nix)
