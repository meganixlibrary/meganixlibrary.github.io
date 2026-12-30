---
title: "services.karma"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.karma"
license: "MIT"
options: 9
---

# services.karma

## `services.karma.enable`

Whether to enable the Karma dashboard service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/monitoring/karma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/karma.nix)

## `services.karma.package`

The karma package to use.

**Type:** `package`

**Default:**

```nix
pkgs.karma
```

**Declared in:** [nixos/modules/services/monitoring/karma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/karma.nix)

## `services.karma.configFile`

A YAML config file which can be used to configure karma instead of the nix-generated file.

**Type:** `absolute path`

**Default:**

```nix
"A configuration file generated from the provided nix attributes settings option."
```

**Example:**

```nix
"/etc/karma/karma.conf"
```

**Declared in:** [nixos/modules/services/monitoring/karma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/karma.nix)

## `services.karma.environment`

Additional environment variables to provide to karma.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  ALERTMANAGER_NAME = "single";
  ALERTMANAGER_URI = "https://alertmanager.example.com";
}
```

**Declared in:** [nixos/modules/services/monitoring/karma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/karma.nix)

## `services.karma.extraOptions`

Extra command line options.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "--alertmanager.timeout 10s"
]
```

**Declared in:** [nixos/modules/services/monitoring/karma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/karma.nix)

## `services.karma.openFirewall`

Whether to open ports in the firewall needed for karma to function.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/monitoring/karma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/karma.nix)

## `services.karma.settings`

Karma dashboard configuration as nix attributes.

Reference: <https://github.com/prymitive/karma/blob/main/docs/CONFIGURATION.md>

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{
  listen = {
    address = "127.0.0.1";
  };
}
```

**Example:**

```nix
{
  alertmanager = {
    interval = "15s";
    servers = [
      {
        name = "prod";
        uri = "http://alertmanager.example.com";
      }
    ];
  };
  listen = {
    address = "192.168.1.4";
    port = "8000";
    prefix = "/dashboard";
  };
}
```

**Declared in:** [nixos/modules/services/monitoring/karma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/karma.nix)

## `services.karma.settings.listen.address`

Hostname or IP to listen on.

**Type:** `string`

**Default:**

```nix
"127.0.0.1"
```

**Example:**

```nix
"[::]"
```

**Declared in:** [nixos/modules/services/monitoring/karma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/karma.nix)

## `services.karma.settings.listen.port`

HTTP port to listen on.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8080
```

**Example:**

```nix
8182
```

**Declared in:** [nixos/modules/services/monitoring/karma.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/monitoring/karma.nix)
