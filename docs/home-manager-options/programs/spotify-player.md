---
title: "programs.spotify-player"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/spotify-player.html"
license: "MIT"
options: 6
---

# programs.spotify-player

## `programs.spotify-player.enable`

Whether to enable spotify-player.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/spotify-player.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/spotify-player.nix)

## `programs.spotify-player.package`

The spotify-player package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.spotify-player
```

**Declared in:** [home-manager/modules/programs/spotify-player.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/spotify-player.nix)

## `programs.spotify-player.actions`

Configuration written to the `actions` field of `$XDG_CONFIG_HOME/spotify-player/keymap.toml`.

See <https://github.com/aome510/spotify-player/blob/master/docs/config.md#actions> for the full list of options.

**Type:** `list of (TOML value)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    action = "GoToArtist";
    key_sequence = "g A";
  }
  {
    action = "GoToAlbum";
    key_sequence = "g B";
    target = "PlayingTrack";
  }
  {
    action = "ToggleLiked";
    key_sequence = "C-l";
  }
]
```

**Declared in:** [home-manager/modules/programs/spotify-player.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/spotify-player.nix)

## `programs.spotify-player.keymaps`

Configuration written to the `keymaps` field of `$XDG_CONFIG_HOME/spotify-player/keymap.toml`.

See <https://github.com/aome510/spotify-player/blob/master/docs/config.md#keymaps> for the full list of options.

**Type:** `list of (TOML value)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    command = "NextTrack";
    key_sequence = "g n";
  }
  {
    command = "PreviousTrack";
    key_sequence = "g p";
  }
  {
    command = "Search";
    key_sequence = "C-c C-x /";
  }
  {
    command = "ResumePause";
    key_sequence = "M-enter";
  }
  {
    command = "None";
    key_sequence = "q";
  }
]
```

**Declared in:** [home-manager/modules/programs/spotify-player.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/spotify-player.nix)

## `programs.spotify-player.settings`

Configuration written to `$XDG_CONFIG_HOME/spotify-player/app.toml`.

See <https://github.com/aome510/spotify-player/blob/master/docs/config.md#general> for the full list of options.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  copy_command = {
    args = [ ];
    command = "wl-copy";
  };
  device = {
    audio_cache = false;
    normalization = false;
  };
  playback_window_position = "Top";
  theme = "default";
}
```

**Declared in:** [home-manager/modules/programs/spotify-player.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/spotify-player.nix)

## `programs.spotify-player.themes`

Configuration written to the `themes` field of `$XDG_CONFIG_HOME/spotify-player/theme.toml`.

See <https://github.com/aome510/spotify-player/blob/master/docs/config.md#themes> for the full list of options.

**Type:** `list of (TOML value)`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  {
    component_style = {
      block_title = {
        fg = "Magenta";
      };
      border = { };
      current_playing = {
        fg = "Green";
        modifiers = [
          "Bold"
        ];
      };
      page_desc = {
        fg = "Cyan";
        modifiers = [
          "Bold"
        ];
      };
      playback_album = {
        fg = "Yellow";
      };
      playback_artists = {
        fg = "Cyan";
        modifiers = [
          "Bold"
        ];
      };
      playback_metadata = {
        fg = "BrightBlack";
      };
      playback_progress_bar = {
        bg = "BrightBlack";
        fg = "Green";
      };
      playback_track = {
        fg = "Cyan";
        modifiers = [
          "Bold"
        ];
      };
      selection = {
        modifiers = [
          "Bold"
          "Reversed"
        ];
      };
      table_header = {
        fg = "Blue";
      };
    };
    name = "default2";
    palette = {
      black = "black";
      blue = "blue";
      bright_black = "bright_black";
      bright_blue = "bright_blue";
      bright_cyan = "bright_cyan";
      bright_green = "bright_green";
      bright_magenta = "bright_magenta";
      bright_red = "bright_red";
      bright_white = "bright_white";
      bright_yellow = "bright_yellow";
      cyan = "cyan";
      green = "green";
      magenta = "magenta";
      red = "red";
      white = "white";
      yellow = "yellow";
    };
  }
]
```

**Declared in:** [home-manager/modules/programs/spotify-player.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/spotify-player.nix)
