---
title: "services.cloud-init"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=services.cloud-init"
license: "MIT"
options: 8
---

# services.cloud-init

## `services.cloud-init.enable`

Enable the cloud-init service. This services reads configuration metadata in a cloud environment and configures the machine according to this metadata.

This configuration is not completely compatible with the NixOS way of doing configuration, as configuration done by cloud-init might be overridden by a subsequent nixos-rebuild call. However, some parts of cloud-init fall outside of NixOS's responsibility, like filesystem resizing and ssh public key provisioning, and cloud-init is useful for that parts. Thus, be wary that using cloud-init in NixOS might come as some cost.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/system/cloud-init.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/cloud-init.nix)

## `services.cloud-init.btrfs.enable`

Allow the cloud-init service to operate `btrfs` filesystem.

**Type:** `boolean`

**Default:**

```nix
hasFs "btrfs"
```

**Declared in:** [nixos/modules/services/system/cloud-init.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/cloud-init.nix)

## `services.cloud-init.config`

raw cloud-init configuration.

Takes precedence over the `settings` option if set.

**Type:** `string`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/services/system/cloud-init.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/cloud-init.nix)

## `services.cloud-init.ext4.enable`

Allow the cloud-init service to operate `ext4` filesystem.

**Type:** `boolean`

**Default:**

```nix
hasFs "ext4"
```

**Declared in:** [nixos/modules/services/system/cloud-init.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/cloud-init.nix)

## `services.cloud-init.extraPackages`

List of additional packages to be available within cloud-init jobs.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/services/system/cloud-init.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/cloud-init.nix)

## `services.cloud-init.network.enable`

Allow the cloud-init service to configure network interfaces through systemd-networkd.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/services/system/cloud-init.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/cloud-init.nix)

## `services.cloud-init.settings`

Structured cloud-init configuration.

**Type:** `open submodule of (YAML 1.1 value)`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/services/system/cloud-init.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/cloud-init.nix)

## `services.cloud-init.xfs.enable`

Allow the cloud-init service to operate `xfs` filesystem.

**Type:** `boolean`

**Default:**

```nix
hasFs "xfs"
```

**Declared in:** [nixos/modules/services/system/cloud-init.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/services/system/cloud-init.nix)
