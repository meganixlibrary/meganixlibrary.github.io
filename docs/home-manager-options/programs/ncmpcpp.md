---
title: "programs.ncmpcpp"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/ncmpcpp.html"
license: "MIT"
options: 7
---

# programs.ncmpcpp

## `programs.ncmpcpp.enable`

Whether to enable ncmpcpp - an ncurses Music Player Daemon (MPD) client.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/ncmpcpp.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ncmpcpp.nix)

## `programs.ncmpcpp.package`

The ncmpcpp package to use.

**Type:** `package`

**Default:**

```nix
pkgs.ncmpcpp
```

**Example:**

```nix
pkgs.ncmpcpp.override { visualizerSupport = true; }
```

**Declared in:** [home-manager/modules/programs/ncmpcpp.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ncmpcpp.nix)

## `programs.ncmpcpp.bindings`

List of keybindings.

**Type:** `list of (submodule)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    command = "scroll_down";
    key = "j";
  }
  {
    command = "scroll_up";
    key = "k";
  }
  {
    command = [
      "select_item"
      "scroll_down"
    ];
    key = "J";
  }
  {
    command = [
      "select_item"
      "scroll_up"
    ];
    key = "K";
  }
]
```

**Declared in:** [home-manager/modules/programs/ncmpcpp.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ncmpcpp.nix)

## `programs.ncmpcpp.bindings.*.command`

Command or sequence of commands to be executed.

**Type:** `string or list of string`

**Example:**

```nix
"scroll_down"
```

**Declared in:** [home-manager/modules/programs/ncmpcpp.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ncmpcpp.nix)

## `programs.ncmpcpp.bindings.*.key`

Key to bind.

**Type:** `string`

**Example:**

```nix
"j"
```

**Declared in:** [home-manager/modules/programs/ncmpcpp.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ncmpcpp.nix)

## `programs.ncmpcpp.mpdMusicDir`

Value of the `mpd_music_dir` setting. On Linux platforms the value of `services.mpd.musicDirectory` is used as the default if `services.mpd.enable` is `true`.

**Type:** `null or (string or absolute path convertible to it)`

**Default:**

```nix
if pkgs.stdenv.hostPlatform.isLinux && config.services.mpd.enable then
  config.services.mpd.musicDirectory
else
  null
```

**Example:**

```nix
"~/music"
```

**Declared in:** [home-manager/modules/programs/ncmpcpp.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ncmpcpp.nix)

## `programs.ncmpcpp.settings`

Attribute set from name of a setting to its value. For available options see `ncmpcpp(1)`.

**Type:** `attribute set of (boolean or signed integer or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  ncmpcpp_directory = "~/.local/share/ncmpcpp";
}
```

**Declared in:** [home-manager/modules/programs/ncmpcpp.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/ncmpcpp.nix)
