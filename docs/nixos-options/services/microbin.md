---
title: "services.microbin"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.microbin"
license: "MIT"
options: 5
---

# services.microbin

## `services.microbin.enable`

Whether to enable MicroBin is a super tiny, feature rich, configurable paste bin web application.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/microbin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/microbin.nix)

## `services.microbin.package`

The microbin package to use.

**Type:** `package`

**Default:**

```nix
pkgs.microbin
```

**Declared in:** [nixos/modules/services/web-apps/microbin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/microbin.nix)

## `services.microbin.dataDir`

Default data folder for MicroBin.

**Type:** `string`

**Default:**

```nix
"/var/lib/microbin"
```

**Declared in:** [nixos/modules/services/web-apps/microbin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/microbin.nix)

## `services.microbin.passwordFile`

Path to file containing environment variables. Useful for passing down secrets. Variables that can be considered secrets are:

- MICROBIN_BASIC_AUTH_USERNAME
- MICROBIN_BASIC_AUTH_PASSWORD
- MICROBIN_ADMIN_USERNAME
- MICROBIN_ADMIN_PASSWORD
- MICROBIN_UPLOADER_PASSWORD

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Example:**

```nix
"/run/secrets/microbin.env"
```

**Declared in:** [nixos/modules/services/web-apps/microbin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/microbin.nix)

## `services.microbin.settings`

Additional configuration for MicroBin, see <https://microbin.eu/docs/installation-and-configuration/configuration/> for supported values.

For secrets use passwordFile option instead.

**Type:** `open submodule of attribute set of (boolean or signed integer or string)`

**Default:**

```nix
{ }
```

**Example:**

```nix
{
  MICROBIN_HIDE_LOGO = false;
  MICROBIN_PORT = 8080;
}
```

**Declared in:** [nixos/modules/services/web-apps/microbin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/microbin.nix)
