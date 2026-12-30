---
title: "services.nezha"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.nezha"
license: "MIT"
options: 10
---

# services.nezha

## `services.nezha.enable`

Whether to enable Nezha Monitoring.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/nezha.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nezha.nix)

## `services.nezha.package`

The nezha package to use.

**Type:** `package`

**Default:**

```nix
pkgs.nezha
```

**Declared in:** [nixos/modules/services/monitoring/nezha.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nezha.nix)

## `services.nezha.agentSecretFile`

Path to the file containing the secret used by agents to connect.

**Type:** `absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/nezha.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nezha.nix)

## `services.nezha.debug`

Whether to enable verbose log.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/nezha.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nezha.nix)

## `services.nezha.extraThemes`

A list of additional themes.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[ pkgs.nezha-theme-nazhua ]
```

**Declared in:** [nixos/modules/services/monitoring/nezha.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nezha.nix)

## `services.nezha.jwtSecretFile`

Path to the file containing the secret to sign web requests using JSON Web Tokens.

**Type:** `absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/nezha.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nezha.nix)

## `services.nezha.mutableConfig`

Whether the config.yaml is writable by Nezha.

If this option is disabled, changes on the web interface won't be possible. If an config.yaml is present, it will be overwritten.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/nezha.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nezha.nix)

## `services.nezha.settings`

Generate to `config.yaml` as a Nix attribute set. Check the [guide](https://nezha.wiki/en_US/guide/dashboard.html) for possible options.

**Type:** `open submodule of (JSON value)`

**Declared in:** [nixos/modules/services/monitoring/nezha.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nezha.nix)

## `services.nezha.settings.listenhost`

Host on which the nezha web interface and grpc should listen.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Declared in:** [nixos/modules/services/monitoring/nezha.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nezha.nix)

## `services.nezha.settings.listenport`

Port on which the nezha web interface and grpc should listen.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8008
```

**Declared in:** [nixos/modules/services/monitoring/nezha.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/nezha.nix)
