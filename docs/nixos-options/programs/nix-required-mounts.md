---
title: "programs.nix-required-mounts"
source: "nixos-options"
url: "https://search.nixos.org/options?channel=26.11&query=programs.nix-required-mounts"
license: "MIT"
options: 9
---

# programs.nix-required-mounts

## `programs.nix-required-mounts.enable`

Whether to enable Expose extra paths to the sandbox depending on derivations' requiredSystemFeatures.

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/nix-required-mounts.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nix-required-mounts.nix)

## `programs.nix-required-mounts.allowedPatterns`

The hook config, describing which paths to mount for which system features

**Type:** `attribute set of (submodule)`

**Default:**

```nix
{
  opengl.paths = config.hardware.graphics.extraPackages ++ [
    config.graphics.opengl.package
    pkgs.addDriverRunpath.driverLink
    "/dev/dri"
  ];
}
```

**Example:**

```nix
{
  require-ipfs = {
    onFeatures = [
      "ipfs"
    ];
    paths = [
      "/ipfs"
    ];
  };
}
```

**Declared in:** [nixos/modules/programs/nix-required-mounts.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nix-required-mounts.nix)

## `programs.nix-required-mounts.allowedPatterns.<name>.onFeatures`

Which requiredSystemFeatures should trigger relaxation of the sandbox

**Type:** `list of string`

**Default:**

```nix
[
  "‹name›"
]
```

**Declared in:** [nixos/modules/programs/nix-required-mounts.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nix-required-mounts.nix)

## `programs.nix-required-mounts.allowedPatterns.<name>.paths`

A list of glob patterns, indicating which paths to expose to the sandbox

**Type:** `list of (absolute path or (submodule))`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/programs/nix-required-mounts.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nix-required-mounts.nix)

## `programs.nix-required-mounts.allowedPatterns.<name>.safePrefixes`

A list of path prefixes that do not need and shall not be searched recursively for further symlink targets. Everything in the nix store does not need to be searched as the derivation already calculcated the full closure of all nix store paths for the drivers package.

**Type:** `list of absolute path`

**Default:**

```nix
[
  "/build/store"
]
```

**Declared in:** [nixos/modules/programs/nix-required-mounts.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nix-required-mounts.nix)

## `programs.nix-required-mounts.allowedPatterns.<name>.unsafeFollowSymlinks`

Whether to enable Instructs the hook to mount the symlink targets as well, when any of the `paths` contain symlinks. This may not work correctly with glob patterns. .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/nix-required-mounts.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nix-required-mounts.nix)

## `programs.nix-required-mounts.extraWrapperArgs`

List of extra arguments (such as `--add-flags -v`) to pass to the hook's wrapper

**Type:** `list of string`

**Default:**

```nix
[ ]
```

**Declared in:** [nixos/modules/programs/nix-required-mounts.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nix-required-mounts.nix)

## `programs.nix-required-mounts.presets.nvidia-gpu.enable`

Whether to enable Declare the support for derivations that require an Nvidia GPU to be available, e.g. derivations with `requiredSystemFeatures = [ "cuda" ]`. This mounts the corresponding userspace drivers and device nodes in the sandbox, but only for derivations that request these special features.

You may extend or override the exposed paths via the `programs.nix-required-mounts.allowedPatterns.nvidia-gpu.paths` option. .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/nix-required-mounts.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nix-required-mounts.nix)

## `programs.nix-required-mounts.presets.zluda.enable`

Whether to enable Same as `programs.nix-required-mounts.presets.nvidia-gpu` but adds paths to the sandbox that are needed for running CUDA applications on top of the ZLUDA translation layer combined with AMD GPUs.

You may extend or override the exposed paths via the `programs.nix-required-mounts.allowedPatterns.zluda.paths` option. .

**Type:** `boolean`

**Default:**

```nix
false
```

**Example:**

```nix
true
```

**Declared in:** [nixos/modules/programs/nix-required-mounts.nix](https://github.com/NixOS/nixpkgs/blob/2b3e32f383b898dd2d63f0133062d3f176925674/nixos/modules/programs/nix-required-mounts.nix)
