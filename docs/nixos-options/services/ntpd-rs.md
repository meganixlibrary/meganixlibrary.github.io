---
title: "services.ntpd-rs"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.ntpd-rs"
license: "MIT"
options: 5
---

# services.ntpd-rs

## `services.ntpd-rs.enable`

Whether to enable Network Time Service (ntpd-rs).

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/ntp/ntpd-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ntp/ntpd-rs.nix)

## `services.ntpd-rs.package`

The ntpd-rs package to use.

**Type:** `package`

**Default:**

```nix
pkgs.ntpd-rs
```

**Declared in:** [nixos/modules/services/networking/ntp/ntpd-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ntp/ntpd-rs.nix)

## `services.ntpd-rs.metrics.enable`

Whether to enable ntpd-rs Prometheus Metrics Exporter.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/ntp/ntpd-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ntp/ntpd-rs.nix)

## `services.ntpd-rs.settings`

Settings to write to `ntp.toml`

See <https://docs.ntpd-rs.pendulum-project.org/latest/man/ntp.toml.5/> for more information about available options.

**Type:** `open submodule of (TOML value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/ntp/ntpd-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ntp/ntpd-rs.nix)

## `services.ntpd-rs.useNetworkingTimeServers`

Use source time servers from `networking.timeServers` in config.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/ntp/ntpd-rs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/ntp/ntpd-rs.nix)
