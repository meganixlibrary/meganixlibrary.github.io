---
title: "services.grav"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.grav"
license: "MIT"
options: 8
---

# services.grav

## `services.grav.enable`

Whether to enable grav.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/grav.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grav.nix)

## `services.grav.package`

The grav package to use.

**Type:** `package`

**Default:**

```nix
if versionAtLeast config.system.stateVersion "26.11" then
  pkgs.grav_2
else
  pkgs.grav
```

**Declared in:** [nixos/modules/services/web-apps/grav.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grav.nix)

## `services.grav.maxUploadSize`

The upload limit for files. This changes the relevant options in `php.ini` and nginx if enabled.

**Type:** `string`

**Default:**

```nix
"128M"
```

**Declared in:** [nixos/modules/services/web-apps/grav.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grav.nix)

## `services.grav.phpPackage`

The php83 package to use.

**Type:** `package`

**Default:**

```nix
pkgs.php83
```

**Declared in:** [nixos/modules/services/web-apps/grav.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grav.nix)

## `services.grav.pool`

Name of existing phpfpm pool that is used to run web-application. If not specified a pool will be created automatically with default values.

**Type:** `string`

**Default:**

```nix
"grav"
```

**Declared in:** [nixos/modules/services/web-apps/grav.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grav.nix)

## `services.grav.root`

Root of the application.

**Type:** `absolute path`

**Default:**

```nix
"/var/lib/grav"
```

**Declared in:** [nixos/modules/services/web-apps/grav.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grav.nix)

## `services.grav.systemSettings`

Settings written to `user/config/system.yaml`.

**Type:** `YAML 1.1 value`

**Default:**

```nix
{
  log = {
    handler = "syslog";
  };
}
```

**Declared in:** [nixos/modules/services/web-apps/grav.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grav.nix)

## `services.grav.virtualHost`

Name of the nginx virtualhost to use and setup. If null, do not setup any virtualhost.

**Type:** `null or string`

**Default:**

```nix
"grav"
```

**Declared in:** [nixos/modules/services/web-apps/grav.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/grav.nix)
