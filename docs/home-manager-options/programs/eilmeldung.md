---
title: "programs.eilmeldung"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/eilmeldung.html"
license: "MIT"
options: 3
---

# programs.eilmeldung

## `programs.eilmeldung.enable`

Whether to enable eilmeldung, a TUI news feed reader.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/eilmeldung.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/eilmeldung.nix)

## `programs.eilmeldung.package`

The eilmeldung package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.eilmeldung
```

**Declared in:** [home-manager/modules/programs/eilmeldung.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/eilmeldung.nix)

## `programs.eilmeldung.settings`

Configuration written to `$XDG_CONFIG_HOME/eilmeldung/config.toml`.

See <https://github.com/christo-auer/eilmeldung/blob/main/docs/configuration.md> for the full list of options.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  after_sync_commands = [
    "query lastsync"
    "tag rust title:\"rust\""
    "read title:/^Advertisement/"
    "refresh"
  ];
  audio_enclosure_command = "mpv --no-audio {url}";
  feed_list = [
    "query: \"Marked\" marked"
    "query: \"Reviews\" #reviews"
    "feeds"
    "* categories"
    "tags"
  ];
  input_config = {
    mappings = {
      "; i" = [
        "cmd hintshare feh"
      ];
      y = [
        "confirm in articles read all"
        "nextunread"
      ];
    };
  };
  mouse_support = true;
  share_targets = [
    "clipboard"
    "feh feh \"{url}\""
  ];
  startup_commands = [
    "sync"
  ];
  video_enclosure_command = "mpv {url}";
}
```

**Declared in:** [home-manager/modules/programs/eilmeldung.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/eilmeldung.nix)
