---
title: "services.victorialogs"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.victorialogs"
license: "MIT"
options: 7
---

# services.victorialogs

## `services.victorialogs.enable`

Whether to enable VictoriaLogs is an open source user-friendly database for logs from VictoriaMetrics.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/databases/victorialogs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/victorialogs.nix)

## `services.victorialogs.package`

The victorialogs package to use.

**Type:** `package`

**Default:**

```nix
pkgs.victorialogs
```

**Declared in:** [nixos/modules/services/databases/victorialogs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/victorialogs.nix)

## `services.victorialogs.basicAuthPasswordFile`

File that contains the Basic Auth password used to protect VictoriaLogs instance by authorization

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/databases/victorialogs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/victorialogs.nix)

## `services.victorialogs.basicAuthUsername`

Basic Auth username used to protect VictoriaLogs instance by authorization

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/databases/victorialogs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/victorialogs.nix)

## `services.victorialogs.extraOptions`

Extra options to pass to VictoriaLogs. See `victoria-logs -help` for possible options.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "-loggerLevel=WARN"
]
```

**Declared in:** [nixos/modules/services/databases/victorialogs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/victorialogs.nix)

## `services.victorialogs.listenAddress`

TCP address to listen for incoming http requests.

**Type:** `string`

**Default:**

```nix
":9428"
```

**Declared in:** [nixos/modules/services/databases/victorialogs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/victorialogs.nix)

## `services.victorialogs.stateDir`

Directory below `/var/lib` to store VictoriaLogs data. This directory will be created automatically using systemd's StateDirectory mechanism.

**Type:** `string`

**Default:**

```nix
"victorialogs"
```

**Declared in:** [nixos/modules/services/databases/victorialogs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/databases/victorialogs.nix)
