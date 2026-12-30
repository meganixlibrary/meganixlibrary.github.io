---
title: "services.mpd"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/services/mpd.html"
license: "MIT"
options: 13
---

# services.mpd

## `services.mpd.enable`

Whether to enable MPD, the music player daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/services/mpd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpd.nix)

## `services.mpd.enableSessionVariables`

Whether to set `MPD_HOST` `MPD_PORT` environment variables according to `services.mpd.network`.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [home-manager/modules/services/mpd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpd.nix)

## `services.mpd.package`

The mpd package to use.

**Type:** `package`

**Default:**

```nix
pkgs.mpd
```

**Declared in:** [home-manager/modules/services/mpd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpd.nix)

## `services.mpd.dataDir`

The directory where MPD stores its state, tag cache, playlists etc.

**Type:** `absolute path`

**Default:**

```nix
"$XDG_DATA_HOME/mpd"
```

**Declared in:** [home-manager/modules/services/mpd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpd.nix)

## `services.mpd.dbFile`

The path to MPD's database. If set to `null` the parameter is omitted from the configuration.

**Type:** `null or string`

**Default:**

```nix
"\${dataDir}/tag_cache"
```

**Declared in:** [home-manager/modules/services/mpd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpd.nix)

## `services.mpd.extraArgs`

Extra command-line arguments to pass to MPD.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--verbose"
]
```

**Declared in:** [home-manager/modules/services/mpd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpd.nix)

## `services.mpd.extraConfig`

Extra directives added to the end of MPD's configuration file, `mpd.conf`. Basic configuration like file location and uid/gid is added automatically to the beginning of the file. For available options see [`mpd.conf(5)`](https://mpd.readthedocs.io/en/latest/mpd.conf.5.html).

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [home-manager/modules/services/mpd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpd.nix)

## `services.mpd.generatedConfig`

The generated config. Can be used by user as:

configFile."mpd/mpd.conf".text = config.services.mpd.generatedConfig;

**Type:** `string` (read only)

**Declared in:** [home-manager/modules/services/mpd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpd.nix)

## `services.mpd.musicDirectory`

The directory where mpd reads music from.

If [`xdg.userDirs.enable`](../xdg.md#xdguserdirsenable) is `true` then the defined XDG music directory is used. Otherwise, you must explicitly specify a value.

**Type:** `absolute path or string`

**Default:**

```nix
${home.homeDirectory}/music    if state version < 22.11
${xdg.userDirs.music}          if xdg.userDirs.enable == true
undefined                      otherwise
```

**Declared in:** [home-manager/modules/services/mpd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpd.nix)

## `services.mpd.network.listenAddress`

The address for the daemon to listen on. Use `any` to listen on all addresses.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
"any"
```

**Declared in:** [home-manager/modules/services/mpd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpd.nix)

## `services.mpd.network.port`

The TCP port on which the the daemon will listen.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
6600
```

**Declared in:** [home-manager/modules/services/mpd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpd.nix)

## `services.mpd.network.startWhenNeeded`

Enable systemd socket activation. This is only supported on Linux.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [home-manager/modules/services/mpd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpd.nix)

## `services.mpd.playlistDirectory`

The directory where mpd stores playlists.

**Type:** `absolute path`

**Default:**

```nix
"\${dataDir}/playlists"
```

**Declared in:** [home-manager/modules/services/mpd.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/services/mpd.nix)
