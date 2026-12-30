---
title: "services.baikal"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.baikal"
license: "MIT"
options: 7
---

# services.baikal

## `services.baikal.enable`

Whether to enable baikal.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/web-apps/baikal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/baikal.nix)

## `services.baikal.package`

The baikal package to use.

**Type:** `package`

**Default:**

```nix
pkgs.baikal
```

**Declared in:** [nixos/modules/services/web-apps/baikal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/baikal.nix)

## `services.baikal.group`

Group account under which the web-application run.

**Type:** `string`

**Default:**

```nix
"baikal"
```

**Declared in:** [nixos/modules/services/web-apps/baikal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/baikal.nix)

## `services.baikal.phpPackage`

The php package to use.

**Type:** `package`

**Default:**

```nix
pkgs.php
```

**Declared in:** [nixos/modules/services/web-apps/baikal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/baikal.nix)

## `services.baikal.pool`

Name of existing phpfpm pool that is used to run web-application. If not specified a pool will be created automatically with default values.

**Type:** `string`

**Default:**

```nix
"baikal"
```

**Declared in:** [nixos/modules/services/web-apps/baikal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/baikal.nix)

## `services.baikal.user`

User account under which the web-application run.

**Type:** `string`

**Default:**

```nix
"baikal"
```

**Declared in:** [nixos/modules/services/web-apps/baikal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/baikal.nix)

## `services.baikal.virtualHost`

Name of the nginx virtualhost to use and setup. If null, do not setup any virtualhost.

**Type:** `null or string`

**Default:**

```nix
"baikal"
```

**Declared in:** [nixos/modules/services/web-apps/baikal.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/web-apps/baikal.nix)
