---
title: "programs.openvpn3"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.openvpn3"
license: "MIT"
options: 11
---

# programs.openvpn3

## `programs.openvpn3.enable`

Whether to enable the openvpn3 client.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/openvpn3.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/openvpn3.nix)

## `programs.openvpn3.package`

The openvpn3 package to use.

**Type:** `package`

**Default:**

```nix
pkgs.openvpn3
```

**Declared in:** [nixos/modules/programs/openvpn3.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/openvpn3.nix)

## `programs.openvpn3.log-service`

Log service configuration

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/programs/openvpn3.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/openvpn3.nix)

## `programs.openvpn3.log-service.settings`

Options stored in `/etc/openvpn3/log-service.json` configuration file

**Type:** `open submodule of attribute set of (JSON value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/programs/openvpn3.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/openvpn3.nix)

## `programs.openvpn3.log-service.settings.journald`

Use systemd-journald

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/programs/openvpn3.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/openvpn3.nix)

## `programs.openvpn3.log-service.settings.log_dbus_details`

Add D-Bus details in log file/syslog

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/programs/openvpn3.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/openvpn3.nix)

## `programs.openvpn3.log-service.settings.log_level`

How verbose should the logging be

**Type:** `integer between 0 and 7 (both inclusive)`

**Default:**

```nix
3
```

**Example:**

```nix
6
```

**Declared in:** [nixos/modules/programs/openvpn3.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/openvpn3.nix)

## `programs.openvpn3.log-service.settings.timestamp`

Add timestamp log file

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/openvpn3.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/openvpn3.nix)

## `programs.openvpn3.netcfg`

Network configuration

**Type:** `submodule`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/programs/openvpn3.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/openvpn3.nix)

## `programs.openvpn3.netcfg.settings`

Options stored in `/etc/openvpn3/netcfg.json` configuration file

**Type:** `open submodule of attribute set of (JSON value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/programs/openvpn3.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/openvpn3.nix)

## `programs.openvpn3.netcfg.settings.systemd_resolved`

Whether to use systemd-resolved integration

**Type:** `boolean`

**Default:**

```nix
config.services.resolved.enable
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/programs/openvpn3.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/openvpn3.nix)
