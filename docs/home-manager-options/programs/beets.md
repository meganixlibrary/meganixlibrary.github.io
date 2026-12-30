---
title: "programs.beets"
source: "home-manager-options"
url: "https://nix-community.github.io/home-manager/options/home-manager/programs/beets.html"
license: "MIT"
options: 7
---

# programs.beets

## `programs.beets.enable`

Whether to enable the beets music library manager. This defaults to `false` for state version ≥ 19.03. For earlier versions beets is enabled if [`programs.beets.settings`](#programsbeetssettings) is non-empty.

**Type:** `boolean`

**Default:**

```nix
if lib.versionAtLeast config.home.stateVersion "19.03" then false else config.programs.beets.settings != { }
```

**Declared in:** [home-manager/modules/programs/beets.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/beets.nix)

## `programs.beets.package`

The beets package to use. Can be used to specify extensions.

**Type:** `package`

**Default:**

```nix
pkgs.beets
```

**Example:**

```nix
(pkgs.beets.override { pluginOverrides = { beatport.enable = false; }; })
```

**Declared in:** [home-manager/modules/programs/beets.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/beets.nix)

## `programs.beets.mpdIntegration.enableStats`

Whether to enable mpdstats plugin and service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/beets.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/beets.nix)

## `programs.beets.mpdIntegration.enableUpdate`

Whether to enable mpdupdate plugin.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [home-manager/modules/programs/beets.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/beets.nix)

## `programs.beets.mpdIntegration.host`

The host that mpdstats will connect to.

**Type:** `string`

**Default:**

```nix
"localhost"
```

**Example:**

```nix
"10.0.0.42"
```

**Declared in:** [home-manager/modules/programs/beets.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/beets.nix)

## `programs.beets.mpdIntegration.port`

The port that mpdstats will connect to.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
config.services.mpd.network.port
```

**Example:**

```nix
6601
```

**Declared in:** [home-manager/modules/programs/beets.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/beets.nix)

## `programs.beets.settings`

Configuration written to `$XDG_CONFIG_HOME/beets/config.yaml`

**Type:** `YAML 1.1 value`

**Default:**

```nix
{ }
```

**Declared in:** [home-manager/modules/programs/beets.nix](https://github.com/nix-community/home-manager/blob/aa0a6b14241f00d344e1a56a9992a61be71b335a/modules/programs/beets.nix)
