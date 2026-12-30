---
title: "services.moonraker"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.moonraker"
license: "MIT"
options: 12
---

# services.moonraker

## `services.moonraker.enable`

Whether to enable Moonraker, an API web server for Klipper.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/moonraker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/moonraker.nix)

## `services.moonraker.package`

The moonraker package to use.

**Type:** `null or package`

**Default:**

```nix
pkgs.moonraker
```

**Example:**

```nix
moonraker.override { useGpiod = true; }
```

**Declared in:** [nixos/modules/services/misc/moonraker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/moonraker.nix)

## `services.moonraker.address`

The IP or host to listen on.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
"0.0.0.0"
```

**Declared in:** [nixos/modules/services/misc/moonraker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/moonraker.nix)

## `services.moonraker.allowSystemControl`

Whether to allow Moonraker to perform system-level operations.

Moonraker exposes APIs to perform system-level operations, such as reboot, shutdown, and management of systemd units. See the [documentation](https://moonraker.readthedocs.io/en/latest/web_api/#machine-commands) for details on what clients are able to do.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/misc/moonraker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/moonraker.nix)

## `services.moonraker.analysis.enable`

Whether to enable Runtime analysis with klipper-estimator.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/misc/moonraker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/moonraker.nix)

## `services.moonraker.configDir`

Deprecated directory containing client-writable configuration files.

Clients will be able to edit files in this directory via the API. This directory must be writable.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/misc/moonraker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/moonraker.nix)

## `services.moonraker.group`

Group account under which Moonraker runs.

**Type:** `string`

**Default:**

```nix
"moonraker"
```

**Declared in:** [nixos/modules/services/misc/moonraker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/moonraker.nix)

## `services.moonraker.klipperSocket`

Path to Klipper's API socket.

**Type:** `absolute path`

**Default:**

```nix
config.services.klipper.apiSocket
```

**Declared in:** [nixos/modules/services/misc/moonraker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/moonraker.nix)

## `services.moonraker.port`

The port to listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
7125
```

**Declared in:** [nixos/modules/services/misc/moonraker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/moonraker.nix)

## `services.moonraker.settings`

Configuration for Moonraker. See the [documentation](https://moonraker.readthedocs.io/en/latest/configuration/) for supported values.

**Type:** `attribute set of section of an INI file (attrs of INI atom (null, bool, int, float or string) or a non-empty list of them)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  authorization = {
    cors_domains = [
      "https://app.fluidd.xyz"
      "https://my.mainsail.xyz"
    ];
    trusted_clients = [
      "10.0.0.0/24"
    ];
  };
}
```

**Declared in:** [nixos/modules/services/misc/moonraker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/moonraker.nix)

## `services.moonraker.stateDir`

The directory containing the Moonraker databases.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/moonraker"
```

**Declared in:** [nixos/modules/services/misc/moonraker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/moonraker.nix)

## `services.moonraker.user`

User account under which Moonraker runs.

**Type:** `string`

**Default:**

```nix
"moonraker"
```

**Declared in:** [nixos/modules/services/misc/moonraker.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/misc/moonraker.nix)
