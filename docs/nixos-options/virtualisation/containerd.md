---
title: "virtualisation.containerd"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=virtualisation.containerd"
license: "MIT"
options: 4
---

# virtualisation.containerd

## `virtualisation.containerd.enable`

Whether to enable containerd container runtime.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/virtualisation/containerd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/containerd.nix)

## `virtualisation.containerd.args`

extra args to append to the containerd cmdline

**Type:** `attribute set of string`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/virtualisation/containerd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/containerd.nix)

## `virtualisation.containerd.configFile`

Path to containerd config file. Setting this option will override any configuration applied by the settings option.

**Type:** `null or absolute path`

**Default:**

```nix
null
```

**Declared in:** [nixos/modules/virtualisation/containerd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/containerd.nix)

## `virtualisation.containerd.settings`

Verbatim lines to add to containerd.toml

**Type:** `TOML value`

**Default:**

```nix
{ }
```

**Declared in:** [nixos/modules/virtualisation/containerd.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/virtualisation/containerd.nix)
