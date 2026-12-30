---
title: "services.cockpit"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.cockpit"
license: "MIT"
options: 8
---

# services.cockpit

## `services.cockpit.enable`

Whether to enable Cockpit.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/cockpit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/cockpit.nix)

## `services.cockpit.package`

The Cockpit package to use.

**Type:** `package`

**Default:**

```nix
pkgs.cockpit
```

**Declared in:** [nixos/modules/services/monitoring/cockpit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/cockpit.nix)

## `services.cockpit.allowed-origins`

List of allowed origins.

Maps to the WebService.Origins setting and allows merging from multiple modules.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/monitoring/cockpit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/cockpit.nix)

## `services.cockpit.openFirewall`

Open port for cockpit.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/cockpit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/cockpit.nix)

## `services.cockpit.plugins`

List of cockpit plugins.

This add the passthru.cockpitPath of the packages to the systemd cockpit service.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  pkgs.cockpit-zfs
]
```

**Declared in:** [nixos/modules/services/monitoring/cockpit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/cockpit.nix)

## `services.cockpit.port`

Port where cockpit will listen.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
9090
```

**Declared in:** [nixos/modules/services/monitoring/cockpit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/cockpit.nix)

## `services.cockpit.settings`

Settings for cockpit that will be saved in /etc/cockpit/cockpit.conf.

See the [documentation](https://cockpit-project.org/guide/latest/cockpit.conf.5.html), that is also available with `man cockpit.conf.5` for details.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string))`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/monitoring/cockpit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/cockpit.nix)

## `services.cockpit.showBanner`

Whether to add the Cockpit banner to the issue and motd files.

**Type:** `boolean`

**Default:**

```nix
true
```

**Example:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/cockpit.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/cockpit.nix)
