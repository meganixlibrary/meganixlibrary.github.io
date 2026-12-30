---
title: "services.lxmd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.lxmd"
license: "MIT"
options: 12
---

# services.lxmd

## `services.lxmd.enable`

Whether to enable Enable Reticulum Network Lightweight Extensible Message Format Daemon (lxmd).

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/lxmd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/lxmd.nix)

## `services.lxmd.package`

The lxmf package to use.

**Type:** `package`

**Default:**

```nix
pkgs.lxmf
```

**Declared in:** [nixos/modules/services/networking/lxmd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/lxmd.nix)

## `services.lxmd.packageBinaryName`

Name of the program to use. Useful in case of using an alternative implementation.

**Type:** `string`

**Default:**

```nix
"lxmd"
```

**Declared in:** [nixos/modules/services/networking/lxmd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/lxmd.nix)

## `services.lxmd.extraGroups`

Additional groups for the lxmd service user.

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/lxmd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/lxmd.nix)

## `services.lxmd.healthCheck.enable`

Whether to enable wait for lxmd to become healthy after startup.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/lxmd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/lxmd.nix)

## `services.lxmd.healthCheck.intervalSeconds`

Delay in seconds between each `lxmd --status` health check attempt.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
2
```

**Declared in:** [nixos/modules/services/networking/lxmd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/lxmd.nix)

## `services.lxmd.healthCheck.timeoutSeconds`

Maximum time in seconds to wait for `lxmd --status` to succeed during startup.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
120
```

**Declared in:** [nixos/modules/services/networking/lxmd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/lxmd.nix)

## `services.lxmd.identityFile`

Path to lxmd identity file. This file will be copied to the state directory on service start.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/lxmd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/lxmd.nix)

## `services.lxmd.rnsd.identities`

Map of identity names to paths of identity files.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/lxmd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/lxmd.nix)

## `services.lxmd.rnsd.identityFile`

Path to rnsd identity file. This file will be copied to the state directory on service start.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/lxmd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/lxmd.nix)

## `services.lxmd.rnsd.settings`

Structured rnsd configuration. The generated file is copied to the state directory on service start. Use `rnsd --exampleconfig` to get an example config file.

**Type:** `null or ConfigObj mapping value`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/lxmd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/lxmd.nix)

## `services.lxmd.settings`

Structured lxmd configuration. The generated file is copied to the state directory on service start. Use `lxmd --exampleconfig` to get an example config file.

**Type:** `null or ConfigObj mapping value`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/lxmd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/lxmd.nix)
