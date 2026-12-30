---
title: "services.olivetin"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.olivetin"
license: "MIT"
options: 8
---

# services.olivetin

## `services.olivetin.enable`

Whether to enable OliveTin.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/olivetin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/olivetin.nix)

## `services.olivetin.package`

The olivetin package to use.

**Type:** `package`

**Default:**

```nix
if lib.versionAtLeast config.system.stateVersion "26.05"
then pkgs.olivetin-3k
else pkgs.olivetin
```

**Declared in:** [nixos/modules/services/web-apps/olivetin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/olivetin.nix)

## `services.olivetin.extraConfigFiles`

Config files to merge into the settings defined in [`services.olivetin.settings`](#servicesolivetinsettings). This is useful to avoid putting secrets into the nix store. See <https://docs.olivetin.app/config.html> for more information.

**Type:** `list of absolute path`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  "/run/secrets/olivetin.yaml"
]
```

**Declared in:** [nixos/modules/services/web-apps/olivetin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/olivetin.nix)

## `services.olivetin.group`

The group under which OliveTin runs.

**Type:** `string`

**Default:**

```nix
"olivetin"
```

**Declared in:** [nixos/modules/services/web-apps/olivetin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/olivetin.nix)

## `services.olivetin.path`

Packages added to the service's `PATH`.

**Type:** `list of (package or string)`

**Default:**

```nix
with pkgs; [ bash ]
```

**Declared in:** [nixos/modules/services/web-apps/olivetin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/olivetin.nix)

## `services.olivetin.settings`

Configuration of OliveTin. See <https://docs.olivetin.app/config.html> for more information.

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/web-apps/olivetin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/olivetin.nix)

## `services.olivetin.settings.ListenAddressSingleHTTPFrontend`

The address to listen on for the internal "microproxy" frontend.

**Type:** `string`

**Default:**

```nix
"127.0.0.1:8000"
```

**Example:**

```nix
"0.0.0.0:8000"
```

**Declared in:** [nixos/modules/services/web-apps/olivetin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/olivetin.nix)

## `services.olivetin.user`

The user account under which OliveTin runs.

**Type:** `string`

**Default:**

```nix
"olivetin"
```

**Declared in:** [nixos/modules/services/web-apps/olivetin.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/olivetin.nix)
