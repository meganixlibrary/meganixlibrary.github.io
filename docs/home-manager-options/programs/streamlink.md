---
title: "programs.streamlink"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/streamlink.html"
license: "MIT"
options: 6
---

# programs.streamlink

## `programs.streamlink.enable`

Whether to enable streamlink.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/streamlink.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/streamlink.nix)

## `programs.streamlink.package`

The streamlink package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.streamlink
```

**Declared in:** [home-manager/modules/programs/streamlink.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/streamlink.nix)

## `programs.streamlink.plugins`

Streamlink plugins.

If a source is set, the custom plugin will be linked to the data directory.

Additional configuration specific to the plugin, if defined, will be written to the config directory, and override global settings.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  custom_plugin = {
    src = ./custom_plugin.py;
    settings = {
      quiet = true;
    };
  };
}
```

**Declared in:** [home-manager/modules/programs/streamlink.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/streamlink.nix)

## `programs.streamlink.plugins.<name>.settings`

Configuration for the specific plugin, written to `$XDG_CONFIG_HOME/streamlink/config.<name>` (linux) or `Library/Application Support/streamlink/config.<name>` (darwin).

**Type:** `attribute set of (boolean or signed integer or floating point number or string or list of (signed integer or floating point number or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  quiet = true;
}
```

**Declared in:** [home-manager/modules/programs/streamlink.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/streamlink.nix)

## `programs.streamlink.plugins.<name>.src`

Source of the custom plugin. The value should be a path to the plugin file, or the text of the plugin code. Will be linked to `$XDG_DATA_HOME/streamlink/plugins/<name>.py` (linux) or `Library/Application Support/streamlink/plugins/<name>.py` (darwin).

**Type:** `null or absolute path or strings concatenated with "\n"`

**Default:**

```nix
null
```

**Example:**

```nix
./custom_plugin.py
```

**Declared in:** [home-manager/modules/programs/streamlink.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/streamlink.nix)

## `programs.streamlink.settings`

Global configuration options for streamlink. It will be written to `$XDG_CONFIG_HOME/streamlink/config` (linux) or `Library/Application Support/streamlink/config` (darwin).

**Type:** `attribute set of (boolean or signed integer or floating point number or string or list of (signed integer or floating point number or string))`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  player = "${pkgs.mpv}/bin/mpv";
  player-args = "--cache 2048";
  player-no-close = true;
}
```

**Declared in:** [home-manager/modules/programs/streamlink.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/streamlink.nix)
