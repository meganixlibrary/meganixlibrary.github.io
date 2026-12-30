---
title: "services.gokapi"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.gokapi"
license: "MIT"
options: 10
---

# services.gokapi

## `services.gokapi.enable`

Whether to enable Lightweight selfhosted Firefox Send alternative without public upload.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/gokapi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/gokapi.nix)

## `services.gokapi.package`

The gokapi package to use.

**Type:** `package`

**Default:**

```nix
pkgs.gokapi
```

**Declared in:** [nixos/modules/services/networking/gokapi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/gokapi.nix)

## `services.gokapi.environment`

Environment variables to be set for the gokapi service. Can use systemd specifiers. For full list see <https://gokapi.readthedocs.io/en/latest/advanced.html#environment-variables>.

**Type:** `open submodule of attribute set of (string or signed integer)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/gokapi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/gokapi.nix)

## `services.gokapi.environment.GOKAPI_CONFIG_DIR`

Sets the directory for the config file.

**Type:** `string`

**Default:**

```nix
"%S/gokapi/config"
```

**Declared in:** [nixos/modules/services/networking/gokapi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/gokapi.nix)

## `services.gokapi.environment.GOKAPI_CONFIG_FILE`

Sets the filename for the config file.

**Type:** `string`

**Default:**

```nix
"config.json"
```

**Declared in:** [nixos/modules/services/networking/gokapi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/gokapi.nix)

## `services.gokapi.environment.GOKAPI_DATA_DIR`

Sets the directory for the data.

**Type:** `string`

**Default:**

```nix
"%S/gokapi/data"
```

**Declared in:** [nixos/modules/services/networking/gokapi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/gokapi.nix)

## `services.gokapi.environment.GOKAPI_PORT`

Sets the port of the service.

**Type:** `16 bit unsigned integer; between 0 and 65535 (both inclusive)`

**Default:**

```nix
53842
```

**Declared in:** [nixos/modules/services/networking/gokapi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/gokapi.nix)

## `services.gokapi.mutableSettings`

Allow changes to the program config made by the program to persist between restarts. If disabled all required values must be set using nix, and all changes to config format over application updates must be resolved by user.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/gokapi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/gokapi.nix)

## `services.gokapi.settings`

Configuration settings for the generated config json file. See <https://gokapi.readthedocs.io/en/latest/advanced.html#config-json> for more information

**Type:** `open submodule of (JSON value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/gokapi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/gokapi.nix)

## `services.gokapi.settingsFile`

Path to config file to parse and append to settings. Largely useful for loading secrets from a file not in the nix store. Can use systemd specifiers. See <https://gokapi.readthedocs.io/en/latest/advanced.html#config-json> for more information

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/gokapi.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/gokapi.nix)
