---
title: "programs.rmpc"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/rmpc.html"
license: "MIT"
options: 4
---

# programs.rmpc

## `programs.rmpc.enable`

Whether to enable rmpc.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/rmpc.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rmpc.nix)

## `programs.rmpc.package`

The rmpc package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.rmpc
```

**Declared in:** [home-manager/modules/programs/rmpc.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rmpc.nix)

## `programs.rmpc.config`

Configuration settings for rmpc in the Rusty Object Notation format. All available options can be found in the official documentation at <https://rmpc.mierak.dev/configuration/>.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Example:**

```nix
''
  (
      address: "127.0.0.1:6600",
      password: None,
      theme: None,
      cache_dir: None,
      on_song_change: None,
      volume_step: 5,
      max_fps: 30,
      scrolloff: 0,
      wrap_navigation: false,
      enable_mouse: true,
      enable_config_hot_reload: true,
      status_update_interval_ms: 1000,
      select_current_song_on_change: false,
      browser_song_sort: [Disc, Track, Artist, Title],
  )
''
```

**Declared in:** [home-manager/modules/programs/rmpc.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rmpc.nix)

## `programs.rmpc.themes`

Theme configuration settings for rmpc in the Rusty Object Notation format. Every attribute gets its own theme file. All available options can be found in the official documentation at <https://rmpc.mierak.dev/configuration/theme>.

**Type:** `attribute set of strings concatenated with "\n"`

**Default:**

```nix
{ }
```

**Example:**

```nix
''
  (
      default_album_art_path: None,
      format_tag_separator: " | ",
      browser_column_widths: [20, 38, 42],
      background_color: None,
      symbols: (
          song: "S",
          dir: "D",
          playlist: "P",
          marker: "M",
          ellipsis: "...",
          song_style: None,
          dir_style: None,
          playlist_style: None,
      ),
  )
''
```

**Declared in:** [home-manager/modules/programs/rmpc.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/rmpc.nix)
