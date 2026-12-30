---
title: "services.homebridge"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.homebridge"
license: "MIT"
options: 24
---

# services.homebridge

## `services.homebridge.enable`

Whether to enable Homebridge: Homekit home automation.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/home-automation/homebridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/homebridge.nix)

## `services.homebridge.environmentFile`

Path to an environment-file which may contain secrets.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/home-automation/homebridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/homebridge.nix)

## `services.homebridge.group`

Group to run homebridge as.

**Type:** `string`

**Default:**

```nix
"homebridge"
```

**Declared in:** [nixos/modules/services/home-automation/homebridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/homebridge.nix)

## `services.homebridge.openFirewall`

Open ports in the firewall for the Homebridge web interface and service.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/home-automation/homebridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/homebridge.nix)

## `services.homebridge.pluginPath`

Path to the plugin download directory (needs to be writeable). Seems this needs to end with node_modules, as Homebridge will run npm on the parent directory.

**Type:** `string`

**Default:**

```nix
"/var/lib/homebridge/node_modules"
```

**Declared in:** [nixos/modules/services/home-automation/homebridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/homebridge.nix)

## `services.homebridge.settings`

Configuration options for homebridge.

For more details, see [the homebridge documentation](https://github.com/homebridge/homebridge/wiki/Homebridge-Config-JSON-Explained).

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/home-automation/homebridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/homebridge.nix)

## `services.homebridge.settings.accessories`

Homebridge Accessories

**Type:** `list of (open submodule of (JSON value))`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/home-automation/homebridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/homebridge.nix)

## `services.homebridge.settings.accessories.*.accessory`

Accessory type

**Type:** `string`

**Declared in:** [nixos/modules/services/home-automation/homebridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/homebridge.nix)

## `services.homebridge.settings.accessories.*.name`

Name of the accessory

**Type:** `string`

**Declared in:** [nixos/modules/services/home-automation/homebridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/homebridge.nix)

## `services.homebridge.settings.bridge.name`

Name of the homebridge

**Type:** `string`

**Default:**

```nix
"Homebridge"
```

**Declared in:** [nixos/modules/services/home-automation/homebridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/homebridge.nix)

## `services.homebridge.settings.bridge.port`

The port homebridge listens on

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
51826
```

**Declared in:** [nixos/modules/services/home-automation/homebridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/homebridge.nix)

## `services.homebridge.settings.description`

Description of the homebridge instance.

**Type:** `string` (read only)

**Default:**

```nix
"Homebridge"
```

**Declared in:** [nixos/modules/services/home-automation/homebridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/homebridge.nix)

## `services.homebridge.settings.platforms`

Homebridge Platforms

**Type:** `list of (open submodule of (JSON value))`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/home-automation/homebridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/homebridge.nix)

## `services.homebridge.settings.platforms.*.name`

Name of the platform

**Type:** `string`

**Declared in:** [nixos/modules/services/home-automation/homebridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/homebridge.nix)

## `services.homebridge.settings.platforms.*.platform`

Platform type

**Type:** `string`

**Declared in:** [nixos/modules/services/home-automation/homebridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/homebridge.nix)

## `services.homebridge.uiSettings`

Configuration options for homebridge config UI plugin.

For more details, see [the homebridge-config-ui-x documentation](https://github.com/homebridge/homebridge-config-ui-x/wiki/Config-Options).

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/home-automation/homebridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/homebridge.nix)

## `services.homebridge.uiSettings.log.method`

Method to use for logging

**Type:** `string` (read only)

**Default:**

```nix
"systemd"
```

**Declared in:** [nixos/modules/services/home-automation/homebridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/homebridge.nix)

## `services.homebridge.uiSettings.log.service`

Name of the systemd service to log to

**Type:** `string` (read only)

**Default:**

```nix
"homebridge"
```

**Declared in:** [nixos/modules/services/home-automation/homebridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/homebridge.nix)

## `services.homebridge.uiSettings.name`

Name of the homebridge UI platform

**Type:** `string` (read only)

**Default:**

```nix
"Config"
```

**Declared in:** [nixos/modules/services/home-automation/homebridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/homebridge.nix)

## `services.homebridge.uiSettings.platform`

Type of the homebridge UI platform

**Type:** `string` (read only)

**Default:**

```nix
"config"
```

**Declared in:** [nixos/modules/services/home-automation/homebridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/homebridge.nix)

## `services.homebridge.uiSettings.port`

The port the UI web service should listen on

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
8581
```

**Declared in:** [nixos/modules/services/home-automation/homebridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/homebridge.nix)

## `services.homebridge.uiSettings.restart`

Command to restart the homebridge UI service

**Type:** `string` (read only)

**Default:**

```nix
"sudo -n systemctl restart homebridge"
```

**Declared in:** [nixos/modules/services/home-automation/homebridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/homebridge.nix)

## `services.homebridge.user`

User to run homebridge as.

**Type:** `string`

**Default:**

```nix
"homebridge"
```

**Declared in:** [nixos/modules/services/home-automation/homebridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/homebridge.nix)

## `services.homebridge.userStoragePath`

Path to store homebridge user files (needs to be writeable).

**Type:** `string`

**Default:**

```nix
"/var/lib/homebridge"
```

**Declared in:** [nixos/modules/services/home-automation/homebridge.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/home-automation/homebridge.nix)
