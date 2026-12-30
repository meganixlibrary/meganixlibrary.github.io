---
title: "services.vlagent"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.vlagent"
license: "MIT"
options: 8
---

# services.vlagent

## `services.vlagent.enable`

Whether to enable VictoriaMetrics's `vlagent`.

`vlagent` is a tiny agent which helps you collect logs from various sources and store them in VictoriaLogs .

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/vlagent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/vlagent.nix)

## `services.vlagent.package`

The vlagent package to use.

**Type:** `package`

**Default:**

```nix
pkgs.vlagent
```

**Declared in:** [nixos/modules/services/monitoring/vlagent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/vlagent.nix)

## `services.vlagent.extraArgs`

Extra args to pass to `vlagent`. See the docs: <https://docs.victoriametrics.com/vlagent.html#advanced-usage> or `vlagent -help` for more information.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/vlagent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/vlagent.nix)

## `services.vlagent.openFirewall`

Whether to open the firewall for the default ports.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/vlagent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/vlagent.nix)

## `services.vlagent.remoteWrite.basicAuthPasswordFile`

File that contains the Basic Auth password used to connect to remote_write endpoint

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/vlagent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/vlagent.nix)

## `services.vlagent.remoteWrite.basicAuthUsername`

Basic Auth username used to connect to remote_write endpoint

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/vlagent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/vlagent.nix)

## `services.vlagent.remoteWrite.maxDiskUsagePerUrl`

The maximum file-based buffer size in bytes. Supports the following optional suffixes for size values: KB, MB, GB, TB, KiB, MiB, GiB, TiB. See docs for more infomations: <https://docs.victoriametrics.com/vlagent.html#advanced-usage>

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/vlagent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/vlagent.nix)

## `services.vlagent.remoteWrite.url`

Endpoint for the victorialogs instance

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/monitoring/vlagent.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/vlagent.nix)
