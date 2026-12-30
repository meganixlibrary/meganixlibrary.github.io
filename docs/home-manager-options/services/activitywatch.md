---
title: "services.activitywatch"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/activitywatch.html"
license: "MIT"
options: 11
---

# services.activitywatch

## `services.activitywatch.enable`

Whether to enable ActivityWatch, an automated time tracker.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/services/activitywatch.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/activitywatch.nix)

## `services.activitywatch.package`

The activitywatch package to use. Specifically, this should be a package containing [the Rust implementation of ActivityWatch server](https://github.com/ActivityWatch/aw-server-rust).

**Type:** `package`

**Default:**

```nix
pkgs.activitywatch
```

**Example:**

```nix
pkgs.aw-server-rust
```

**Declared in:** [home-manager/modules/services/activitywatch.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/activitywatch.nix)

## `services.activitywatch.extraOptions`

Additional arguments to be passed on to the ActivityWatch server.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--port"
  "5999"
]
```

**Declared in:** [home-manager/modules/services/activitywatch.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/activitywatch.nix)

## `services.activitywatch.settings`

Configuration for `aw-server-rust` to be generated at `$XDG_CONFIG_HOME/activitywatch/aw-server-rust/config.toml`.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  port = 3012;

  custom_static = {
    my-custom-watcher = "${pkgs.my-custom-watcher}/share/my-custom-watcher/static";
    aw-keywatcher = "${pkgs.aw-keywatcher}/share/aw-keywatcher/static";
  };
}
```

**Declared in:** [home-manager/modules/services/activitywatch.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/activitywatch.nix)

## `services.activitywatch.watchers`

Watchers to be included with the service alongside with their configuration.

Check with `systemctl --user status "*aw*"`

If a configuration is set, a file will be generated in `$XDG_CONFIG_HOME/activitywatch/$WATCHER_NAME/$WATCHER_SETTINGS_FILENAME`.

> **Note:** The watchers are run with the service manager and the settings format of the configuration is only assumed to be in TOML. Furthermore, it assumes the watcher program is using the official client libraries which has functions to store it in the appropriate location.

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  aw-watcher-afk = {
    package = pkgs.activitywatch;
    settings = {
      timeout = 300;
      poll_time = 2;
    };
  };

  aw-watcher-window = {
    package = pkgs.activitywatch;
    settings = {
      poll_time = 1;
      exclude_title = true;
    };
  };

  my-custom-watcher = {
    package = pkgs.my-custom-watcher;
    executable = "mcw";
    settings = {
      hello = "there";
      enable_greetings = true;
      poll_time = 5;
    };
    settingsFilename = "config.toml";
  };
}
```

**Declared in:** [home-manager/modules/services/activitywatch.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/activitywatch.nix)

## `services.activitywatch.watchers.<name>.package`

The activitywatch package to use. The derivation containing the watcher executable.

**Type:** `package`

**Default:**

```nix
pkgs.activitywatch
```

**Declared in:** [home-manager/modules/services/activitywatch.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/activitywatch.nix)

## `services.activitywatch.watchers.<name>.executable`

The name of the executable of the watcher. This is useful in case the watcher name is different from the executable. By default, this option uses the watcher name.

**Type:** `string`

**Default:**

```nix
"‹name›"
```

**Declared in:** [home-manager/modules/services/activitywatch.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/activitywatch.nix)

## `services.activitywatch.watchers.<name>.extraOptions`

Extra arguments to be passed to the watcher executable.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--host"
  "127.0.0.1"
]
```

**Declared in:** [home-manager/modules/services/activitywatch.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/activitywatch.nix)

## `services.activitywatch.watchers.<name>.name`

The name of the watcher. This will be used as the directory name for `$XDG_CONFIG_HOME/activitywatch/$NAME` when [`services.activitywatch.watchers.<name>.settings`](#servicesactivitywatchwatchersnamesettings) is set.

**Type:** `string`

**Default:**

```nix
"‹name›"
```

**Example:**

```nix
"aw-watcher-afk"
```

**Declared in:** [home-manager/modules/services/activitywatch.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/activitywatch.nix)

## `services.activitywatch.watchers.<name>.settings`

The settings for the individual watcher in TOML format. If set, a file will be generated at `$XDG_CONFIG_HOME/activitywatch/$NAME/$FILENAME`.

To set the basename of the settings file, see [`services.activitywatch.watchers.<name>.settingsFilename`](#servicesactivitywatchwatchersnamesettingsfilename).

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  poll_time = 2;
  timeout = 300;
}
```

**Declared in:** [home-manager/modules/services/activitywatch.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/activitywatch.nix)

## `services.activitywatch.watchers.<name>.settingsFilename`

The filename of the generated settings file. By default, this uses the watcher name to be generated at `$XDG_CONFIG_HOME/activitywatch/$NAME/$NAME.toml`.

This is useful in case the watcher requires a different name for the configuration file.

**Type:** `string`

**Default:**

```nix
"‹name›.toml"
```

**Example:**

```nix
"config.toml"
```

**Declared in:** [home-manager/modules/services/activitywatch.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/activitywatch.nix)
