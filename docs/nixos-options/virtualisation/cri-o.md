---
title: "virtualisation.cri-o"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=virtualisation.cri-o"
license: "MIT"
options: 8
---

# virtualisation.cri-o

## `virtualisation.cri-o.enable`

Whether to enable Container Runtime Interface for OCI (CRI-O).

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/virtualisation/cri-o.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/cri-o.nix)

## `virtualisation.cri-o.extraPackages`

Extra packages to be installed in the CRI-O wrapper.

**Type:** `list of package`

**Default:**

```nix
[ ]
```

**Example:**

```nix
[
  pkgs.gvisor
]
```

**Declared in:** [nixos/modules/virtualisation/cri-o.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/cri-o.nix)

## `virtualisation.cri-o.logLevel`

Log level to be used

**Type:** `one of "trace", "debug", "info", "warn", "error", "fatal"`

**Default:**

```nix
"info"
```

**Declared in:** [nixos/modules/virtualisation/cri-o.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/cri-o.nix)

## `virtualisation.cri-o.pauseCommand`

Override the default pause command

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"/pause"
```

**Declared in:** [nixos/modules/virtualisation/cri-o.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/cri-o.nix)

## `virtualisation.cri-o.pauseImage`

Override the default pause image for pod sandboxes

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"registry.k8s.io/pause:3.10"
```

**Declared in:** [nixos/modules/virtualisation/cri-o.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/cri-o.nix)

## `virtualisation.cri-o.runtime`

Override the default runtime

**Type:** `null or string`

**Default:**

```nix
null
```

**Example:**

```nix
"crun"
```

**Declared in:** [nixos/modules/virtualisation/cri-o.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/cri-o.nix)

## `virtualisation.cri-o.settings`

Configuration for cri-o, see <https://github.com/cri-o/cri-o/blob/master/docs/crio.conf.5.md>.

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/virtualisation/cri-o.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/cri-o.nix)

## `virtualisation.cri-o.storageDriver`

Storage driver to be used

**Type:** `one of "btrfs", "devmapper", "overlay", "vfs", "zfs"`

**Default:**

```nix
"overlay"
```

**Declared in:** [nixos/modules/virtualisation/cri-o.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/cri-o.nix)
