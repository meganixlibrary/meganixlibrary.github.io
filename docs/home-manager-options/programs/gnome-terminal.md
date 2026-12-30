---
title: "programs.gnome-terminal"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/gnome-terminal.html"
license: "MIT"
options: 32
---

# programs.gnome-terminal

## `programs.gnome-terminal.enable`

Whether to enable Gnome Terminal.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/gnome-terminal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gnome-terminal.nix)

## `programs.gnome-terminal.package`

The gnome-terminal package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.gnome-terminal
```

**Declared in:** [home-manager/modules/programs/gnome-terminal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gnome-terminal.nix)

## `programs.gnome-terminal.profile`

A set of Gnome Terminal profiles. Note, the name of a profile must be a UUID. You can generate one, for example, using `uuidgen` (from `util-linux`).

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/gnome-terminal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gnome-terminal.nix)

## `programs.gnome-terminal.profile.<name>.allowBold`

If `true`, allow applications in the terminal to make text boldface.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/gnome-terminal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gnome-terminal.nix)

## `programs.gnome-terminal.profile.<name>.audibleBell`

Turn on/off the terminal's bell.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/gnome-terminal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gnome-terminal.nix)

## `programs.gnome-terminal.profile.<name>.backspaceBinding`

Which string the terminal should send to an application when the user presses the *Backspace* key.

- `auto`

  Attempt to determine the right value from the terminal's IO settings.

- `ascii-backspace`

  Send an ASCII backspace character (`0x08`).

- `ascii-delete`

  Send an ASCII delete character (`0x7F`).

- `delete-sequence`

  Send the `@7` control sequence.

- `tty`

  Send terminal's "erase" setting.

**Type:** `one of "auto", "ascii-backspace", "ascii-delete", "delete-sequence", "tty"`

**Default:**

```nix
"ascii-delete"
```

**Declared in:** [home-manager/modules/programs/gnome-terminal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gnome-terminal.nix)

## `programs.gnome-terminal.profile.<name>.boldIsBright`

Whether bold text is shown in bright colors.

**Type:** `null or boolean`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/gnome-terminal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gnome-terminal.nix)

## `programs.gnome-terminal.profile.<name>.colors`

The terminal colors, null to use system default.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/gnome-terminal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gnome-terminal.nix)

## `programs.gnome-terminal.profile.<name>.colors.backgroundColor`

The background color.

**Type:** `string`

**Declared in:** [home-manager/modules/programs/gnome-terminal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gnome-terminal.nix)

## `programs.gnome-terminal.profile.<name>.colors.boldColor`

The bold color, null to use same as foreground.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/gnome-terminal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gnome-terminal.nix)

## `programs.gnome-terminal.profile.<name>.colors.cursor`

The color for the terminal cursor.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/gnome-terminal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gnome-terminal.nix)

## `programs.gnome-terminal.profile.<name>.colors.cursor.background`

The background color.

**Type:** `string`

**Declared in:** [home-manager/modules/programs/gnome-terminal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gnome-terminal.nix)

## `programs.gnome-terminal.profile.<name>.colors.cursor.foreground`

The foreground color.

**Type:** `string`

**Declared in:** [home-manager/modules/programs/gnome-terminal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gnome-terminal.nix)

## `programs.gnome-terminal.profile.<name>.colors.foregroundColor`

The foreground color.

**Type:** `string`

**Declared in:** [home-manager/modules/programs/gnome-terminal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gnome-terminal.nix)

## `programs.gnome-terminal.profile.<name>.colors.highlight`

The colors for the terminal’s highlighted area.

**Type:** `null or (submodule)`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/gnome-terminal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gnome-terminal.nix)

## `programs.gnome-terminal.profile.<name>.colors.highlight.background`

The background color.

**Type:** `string`

**Declared in:** [home-manager/modules/programs/gnome-terminal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gnome-terminal.nix)

## `programs.gnome-terminal.profile.<name>.colors.highlight.foreground`

The foreground color.

**Type:** `string`

**Declared in:** [home-manager/modules/programs/gnome-terminal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gnome-terminal.nix)

## `programs.gnome-terminal.profile.<name>.colors.palette`

The terminal palette.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/programs/gnome-terminal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gnome-terminal.nix)

## `programs.gnome-terminal.profile.<name>.cursorBlinkMode`

The cursor blink mode.

**Type:** `one of "system", "on", "off"`

**Default:**

```nix
"system"
```

**Declared in:** [home-manager/modules/programs/gnome-terminal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gnome-terminal.nix)

## `programs.gnome-terminal.profile.<name>.cursorShape`

The cursor shape.

**Type:** `one of "block", "ibeam", "underline"`

**Default:**

```nix
"block"
```

**Declared in:** [home-manager/modules/programs/gnome-terminal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gnome-terminal.nix)

## `programs.gnome-terminal.profile.<name>.customCommand`

The command to use to start the shell, or null for default shell.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/gnome-terminal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gnome-terminal.nix)

## `programs.gnome-terminal.profile.<name>.default`

Whether this should be the default profile.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/gnome-terminal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gnome-terminal.nix)

## `programs.gnome-terminal.profile.<name>.deleteBinding`

Which string the terminal should send to an application when the user presses the *Delete* key.

- `auto`

  Send the `@7` control sequence.

- `ascii-backspace`

  Send an ASCII backspace character (`0x08`).

- `ascii-delete`

  Send an ASCII delete character (`0x7F`).

- `delete-sequence`

  Send the `@7` control sequence.

- `tty`

  Send terminal's "erase" setting.

**Type:** `one of "auto", "ascii-backspace", "ascii-delete", "delete-sequence", "tty"`

**Default:**

```nix
"delete-sequence"
```

**Declared in:** [home-manager/modules/programs/gnome-terminal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gnome-terminal.nix)

## `programs.gnome-terminal.profile.<name>.font`

The font name, null to use system default.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/gnome-terminal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gnome-terminal.nix)

## `programs.gnome-terminal.profile.<name>.loginShell`

Run command as a login shell.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/programs/gnome-terminal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gnome-terminal.nix)

## `programs.gnome-terminal.profile.<name>.scrollOnOutput`

Whether to scroll when output is written.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/gnome-terminal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gnome-terminal.nix)

## `programs.gnome-terminal.profile.<name>.scrollbackLines`

The number of scrollback lines to keep, null for infinite.

**Type:** `null or signed integer`

**Default:**

```nix
10000
```

**Declared in:** [home-manager/modules/programs/gnome-terminal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gnome-terminal.nix)

## `programs.gnome-terminal.profile.<name>.showScrollbar`

Whether the scroll bar should be visible.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/gnome-terminal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gnome-terminal.nix)

## `programs.gnome-terminal.profile.<name>.transparencyPercent`

Background transparency in percent.

**Type:** `null or integer between 0 and 100 (both inclusive)`

**Default:**

```nix
null
```

**Declared in:** [home-manager/modules/programs/gnome-terminal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gnome-terminal.nix)

## `programs.gnome-terminal.profile.<name>.visibleName`

The profile name.

**Type:** `string`

**Declared in:** [home-manager/modules/programs/gnome-terminal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gnome-terminal.nix)

## `programs.gnome-terminal.showMenubar`

Whether to show the menubar by default

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/gnome-terminal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gnome-terminal.nix)

## `programs.gnome-terminal.themeVariant`

The theme variation to request

**Type:** `one of "default", "light", "dark", "system"`

**Default:**

```nix
"default"
```

**Declared in:** [home-manager/modules/programs/gnome-terminal.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/gnome-terminal.nix)
