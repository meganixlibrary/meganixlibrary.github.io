---
title: "programs.urxvt"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/urxvt.html"
license: "MIT"
options: 18
---

# programs.urxvt

## `programs.urxvt.enable`

Whether to enable rxvt-unicode terminal emulator.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/urxvt.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/urxvt.nix)

## `programs.urxvt.package`

The rxvt-unicode package to use.

**Type:** `package`

**Default:**

```nix
pkgs.rxvt-unicode
```

**Declared in:** [home-manager/modules/programs/urxvt.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/urxvt.nix)

## `programs.urxvt.extraConfig`

Additional configuration to add.

**Type:** `attribute set of anything`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  shading = 15;
}
```

**Declared in:** [home-manager/modules/programs/urxvt.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/urxvt.nix)

## `programs.urxvt.fonts`

List of fonts to be used.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "xft:Droid Sans Mono Nerd Font:size=9"
]
```

**Declared in:** [home-manager/modules/programs/urxvt.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/urxvt.nix)

## `programs.urxvt.iso14755`

ISO14755 support for viewing and entering unicode characters.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/urxvt.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/urxvt.nix)

## `programs.urxvt.keybindings`

Mapping of keybindings to actions

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  Shift-Control-C = "eval:selection_to_clipboard";
  Shift-Control-V = "eval:paste_clipboard";
}
```

**Declared in:** [home-manager/modules/programs/urxvt.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/urxvt.nix)

## `programs.urxvt.scroll.bar`

Scrollbar settings.

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/urxvt.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/urxvt.nix)

## `programs.urxvt.scroll.bar.enable`

Whether to enable the scrollbar

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/urxvt.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/urxvt.nix)

## `programs.urxvt.scroll.bar.align`

Scrollbar alignment.

**Type:** `one of "top", "bottom", "center"`

**Default:**

```nix
"center"
```

**Declared in:** [home-manager/modules/programs/urxvt.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/urxvt.nix)

## `programs.urxvt.scroll.bar.floating`

Whether to display an rxvt scrollbar without a trough.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/urxvt.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/urxvt.nix)

## `programs.urxvt.scroll.bar.position`

Scrollbar position.

**Type:** `one of "left", "right"`

**Default:**

```nix
"right"
```

**Declared in:** [home-manager/modules/programs/urxvt.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/urxvt.nix)

## `programs.urxvt.scroll.bar.style`

Scrollbar style.

**Type:** `one of "rxvt", "plain", "next", "xterm"`

**Default:**

```nix
"plain"
```

**Declared in:** [home-manager/modules/programs/urxvt.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/urxvt.nix)

## `programs.urxvt.scroll.keepPosition`

Whether to keep a scroll position when TTY receives new lines.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/urxvt.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/urxvt.nix)

## `programs.urxvt.scroll.lines`

Number of lines to save in the scrollback buffer.

**Type:** `unsigned integer, meaning >=0`

**Default:**

```nix
10000
```

**Declared in:** [home-manager/modules/programs/urxvt.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/urxvt.nix)

## `programs.urxvt.scroll.scrollOnKeystroke`

Whether to scroll to bottom on keyboard input.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/urxvt.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/urxvt.nix)

## `programs.urxvt.scroll.scrollOnOutput`

Whether to scroll to bottom on TTY output.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/urxvt.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/urxvt.nix)

## `programs.urxvt.shading`

Darken (0 to 99) or lighten (101 to 200) the transparent background.

**Type:** `integer between 0 and 200 (both inclusive)`

**Default:**

```nix
100
```

**Declared in:** [home-manager/modules/programs/urxvt.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/urxvt.nix)

## `programs.urxvt.transparent`

Whether to enable pseudo-transparency.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/urxvt.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/urxvt.nix)
