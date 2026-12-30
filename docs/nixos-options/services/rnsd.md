---
title: "services.rnsd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.rnsd"
license: "MIT"
options: 12
---

# services.rnsd

## `services.rnsd.enable`

Whether to enable Enable Reticulum Network Stack Daemon (rnsd).

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/rnsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/rnsd.nix)

## `services.rnsd.enableUdevRules`

Whether to install udev rules for automatically symlinking RNode devices (e.g., Heltec HT-n5262, RAK4631) to /dev/rnode.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/rnsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/rnsd.nix)

## `services.rnsd.package`

The rns package to use.

**Type:** `package`

**Default:**

```nix
pkgs.rns
```

**Declared in:** [nixos/modules/services/networking/rnsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/rnsd.nix)

## `services.rnsd.packageBinaryName`

Name of the program to use. Useful in case of using an alternative implementation.

**Type:** `string`

**Default:**

```nix
"rnsd"
```

**Declared in:** [nixos/modules/services/networking/rnsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/rnsd.nix)

## `services.rnsd.extraGroups`

Additional groups for the rnsd service user. E.g., add the `dialout` group to allow rnsd to access serial devices (e.g., `/dev/ttyACM0`).

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/networking/rnsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/rnsd.nix)

## `services.rnsd.healthCheck.enable`

Whether to enable wait for rnsd to become healthy after startup.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/services/networking/rnsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/rnsd.nix)

## `services.rnsd.healthCheck.intervalSeconds`

Delay in seconds between each `rnstatus` health check attempt.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
2
```

**Declared in:** [nixos/modules/services/networking/rnsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/rnsd.nix)

## `services.rnsd.healthCheck.timeoutSeconds`

Maximum time in seconds to wait for `rnstatus` to succeed during startup.

**Type:** `positive integer, meaning >0`

**Default:**

```nix
120
```

**Declared in:** [nixos/modules/services/networking/rnsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/rnsd.nix)

## `services.rnsd.identities`

Map of identity names to paths of identity files. Each identity file will be copied to \$STATE_DIRECTORY/storage/identities/{name}.

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/networking/rnsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/rnsd.nix)

## `services.rnsd.identityFile`

Path to rnsd identity file. This file will be copied to the dataDir on service start.

**Type:** `null or string`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/rnsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/rnsd.nix)

## `services.rnsd.openMulticastPorts`

Whether to open the UDP ports (27916, 42671) used for multicast peer discovery when the AutoInterface is enabled.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/networking/rnsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/rnsd.nix)

## `services.rnsd.settings`

Structured rnsd configuration. The generated file is copied to the dataDir on service start. Use `rnsd --exampleconfig` to get an example config file.

**Type:** `null or ConfigObj mapping value`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/services/networking/rnsd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/networking/rnsd.nix)
