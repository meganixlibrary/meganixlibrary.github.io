---
title: "programs.sioyek"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/sioyek.html"
license: "MIT"
options: 5
---

# programs.sioyek

## `programs.sioyek.enable`

Whether to enable Sioyek, a PDF viewer designed for reading research papers and technical books.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/sioyek.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sioyek.nix)

## `programs.sioyek.package`

The sioyek package to use.

**Type:** `package`

**Default:**

```nix
pkgs.sioyek
```

**Declared in:** [home-manager/modules/programs/sioyek.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sioyek.nix)

## `programs.sioyek.bindings`

Input configuration written to `$XDG_CONFIG_HOME/sioyek/keys_user.config`. See <https://github.com/ahrm/sioyek/blob/main/pdf_viewer/keys.config>.

Each attribute could also accept a list of strings to set multiple bindings of the same command.

**Type:** `attribute set of (string or list of string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  "move_up" = "k";
  "move_down" = "j";
  "move_left" = "h";
  "move_right" = "l";
  "screen_down" = [ "d" "<C-d>" ];
  "screen_up" = [ "u" "<C-u>" ];
}
```

**Declared in:** [home-manager/modules/programs/sioyek.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sioyek.nix)

## `programs.sioyek.config`

Input configuration written to `$XDG_CONFIG_HOME/sioyek/prefs_user.config`. See <https://github.com/ahrm/sioyek/blob/main/pdf_viewer/prefs.config>.

**Type:** `open submodule of attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  background_color = "1.0 1.0 1.0";
  startup_commands = [
    "toggle_visual_scroll"
    "toggle_dark_mode"
  ];
  text_highlight_color = "1.0 0.0 0.0";
}
```

**Declared in:** [home-manager/modules/programs/sioyek.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sioyek.nix)

## `programs.sioyek.config.startup_commands`

Commands to be run upon startup. Will be written to `$XDG_CONFIG_HOME/sioyek/prefs_user.config`. See <https://github.com/ahrm/sioyek/blob/a4ce95fd968804fbf6ff3befcbe0d9b972bd754c/pdf_viewer/prefs.config#L116>.

**Type:** `string or list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "toggle_visual_scroll"
  "toggle_dark_mode"
]
```

**Declared in:** [home-manager/modules/programs/sioyek.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/sioyek.nix)
