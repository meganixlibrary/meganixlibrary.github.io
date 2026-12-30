---
title: "programs.renderdoc"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.renderdoc"
license: "MIT"
options: 3
---

# programs.renderdoc

## `programs.renderdoc.enable`

Whether to enable RenderDoc a frame-capture based graphics debugger.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/renderdoc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/renderdoc.nix)

## `programs.renderdoc.package`

The renderdoc package to use.

**Type:** `package`

**Default:**

```nix
pkgs.renderdoc
```

**Example:**

```nix
renderdoc
```

**Declared in:** [nixos/modules/programs/renderdoc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/renderdoc.nix)

## `programs.renderdoc.installVulkanLayer`

Installs the Vulkan layer for RenderDoc, which is required for Vulkan applications to be captured.

**Type:** `boolean`

**Default:**

```nix
true
```

**Declared in:** [nixos/modules/programs/renderdoc.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/renderdoc.nix)
