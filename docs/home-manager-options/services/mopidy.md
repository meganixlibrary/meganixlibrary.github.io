---
title: "services.mopidy"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/mopidy.html"
license: "MIT"
options: 4
---

# services.mopidy

## `services.mopidy.enable`

Whether to enable Mopidy music player daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/mopidy.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mopidy.nix)

## `services.mopidy.extensionPackages`

Mopidy extensions that should be loaded by the service.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
with pkgs; [ mopidy-spotify mopidy-mpd mopidy-mpris ]
```

**Declared in:** [home-manager/modules/services/mopidy.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mopidy.nix)

## `services.mopidy.extraConfigFiles`

Extra configuration files read by Mopidy when the service starts. Later files in the list override earlier configuration files and structured settings.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Declared in:** [home-manager/modules/services/mopidy.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mopidy.nix)

## `services.mopidy.settings`

Configuration written to `$XDG_CONFIG_HOME/mopidy/mopidy.conf`.

These settings are written to the world-readable Nix store, so avoid putting passwords or client secrets here. You can keep them in a separately managed file outside the Nix store and add its absolute path, as a string, to [`services.mopidy.extraConfigFiles`](#servicesmopidyextraconfigfiles).

See <https://docs.mopidy.com/en/latest/config/> for more details.

**Type:** `attribute set of attribute set of (Mopidy config value)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  file = {
    media_dirs = [
      "$XDG_MUSIC_DIR|Music"
      "~/library|Library"
    ];
    follow_symlinks = true;
    excluded_file_extensions = [
      ".html"
      ".zip"
      ".jpg"
      ".jpeg"
      ".png"
    ];
  };
}
```

**Declared in:** [home-manager/modules/services/mopidy.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mopidy.nix)
