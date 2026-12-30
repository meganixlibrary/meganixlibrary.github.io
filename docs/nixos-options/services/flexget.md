---
title: "services.flexget"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.flexget"
license: "MIT"
options: 7
---

# services.flexget

## `services.flexget.enable`

Whether to enable FlexGet daemon.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/torrent/flexget.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/flexget.nix)

## `services.flexget.package`

The flexget package to use.

**Type:** `package`

**Default:**

```nix
pkgs.flexget
```

**Declared in:** [nixos/modules/services/torrent/flexget.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/flexget.nix)

## `services.flexget.config`

The YAML configuration for FlexGet.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/torrent/flexget.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/flexget.nix)

## `services.flexget.homeDir`

Where files live.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/deluge"
```

**Example:**

```nix
"/home/flexget"
```

**Declared in:** [nixos/modules/services/torrent/flexget.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/flexget.nix)

## `services.flexget.interval`

When to perform a `flexget` run. See `man 7 systemd.time` for the format.

**Type:** `string`

**Default:**

```nix
"10m"
```

**Example:**

```nix
"1h"
```

**Declared in:** [nixos/modules/services/torrent/flexget.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/flexget.nix)

## `services.flexget.systemScheduler`

When true, execute the runs via the flexget-runner.timer. If false, you have to specify the settings yourself in the YML file.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/services/torrent/flexget.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/flexget.nix)

## `services.flexget.user`

The user under which to run flexget.

**Type:** `string`

**Default:**

```nix
"deluge"
```

**Example:**

```nix
"some_user"
```

**Declared in:** [nixos/modules/services/torrent/flexget.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/torrent/flexget.nix)
