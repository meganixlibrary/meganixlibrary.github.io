---
title: "virtualisation.lxc"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=virtualisation.lxc"
license: "MIT"
options: 8
---

# virtualisation.lxc

## `virtualisation.lxc.enable`

This enables Linux Containers (LXC), which provides tools for creating and managing system or application containers on Linux.

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/virtualisation/lxc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/lxc.nix)

## `virtualisation.lxc.package`

The lxc package to use.

**Type:** `package`

**Default:**

```nix
pkgs.lxc
```

**Declared in:** [nixos/modules/virtualisation/lxc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/lxc.nix)

## `virtualisation.lxc.bridgeConfig`

This is the config file for override lxc-net bridge default settings.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/virtualisation/lxc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/lxc.nix)

## `virtualisation.lxc.defaultConfig`

Default config (default.conf) for new containers, i.e. for network config. See `lxc.container.conf(5)`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/virtualisation/lxc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/lxc.nix)

## `virtualisation.lxc.lxcfs.enable`

This enables LXCFS, a FUSE filesystem for LXC. To use lxcfs in include the following configuration in your container configuration:

```
virtualisation.lxc.defaultConfig = "lxc.include = ${pkgs.lxcfs}/share/lxc/config/common.conf.d/00-lxcfs.conf";
```

**Type:** `boolean`

**Default:**

```nix
false
```

**Declared in:** [nixos/modules/virtualisation/lxcfs.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/lxcfs.nix)

## `virtualisation.lxc.systemConfig`

This is the system-wide LXC config. See `lxc.system.conf(5)`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/virtualisation/lxc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/lxc.nix)

## `virtualisation.lxc.unprivilegedContainers`

Whether to enable support for unprivileged users to launch containers.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/virtualisation/lxc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/lxc.nix)

## `virtualisation.lxc.usernetConfig`

This is the config file for managing unprivileged user network administration access in LXC. See `lxc-usernet(5)`.

**Type:** `strings concatenated with "\n"`

**Default:**

```nix
""
```

**Declared in:** [nixos/modules/virtualisation/lxc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/lxc.nix)
