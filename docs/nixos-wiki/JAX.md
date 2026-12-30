---
title: "JAX"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/JAX"
license: "MIT"
updated: "2025-12-09"
revision: 28935
categories: ["Applications", "Python"]
---

# JAX

[JAX](https://github.com/google/jax) is a framework for program transformation, esp. for automatic differentiation and machine learning. It's available in [Nixpkgs](Nixpkgs.md) in the `python3Packages.{, , }` packages.

> **Tip:** **Cache**: Using the [nix-community cache](https://app.cachix.org/cache/nix-community) is recommended! It will save you valuable time and electrons. Getting set up should be as simple as `cachix use nix-community`. See the [CUDA](CUDA.md) wiki page for more info.

## Example shell.nix, CPU only

```nix
let
  # Last updated 01/31/2022. Check status.nixos.org for updates.
  pkgs = import (fetchTarball("https://github.com/NixOS/nixpkgs/archive/376934f4b7ca6910b243be5fabcf3f4228043725.tar.gz")) {};
in pkgs.mkShell {
  buildInputs = with pkgs; [
    python3
    python3Packages.jax
    python3Packages.jaxlib
  ];
}
```

## Example shell.nix with GPU support

JAX defers execution to the jaxlib library for execution. In order to use GPU support you'll need a [NVIDIA](NVIDIA.md) GPU and [OpenGL](OpenGL.md). In your `/etc/nixos/configuration.nix`:

```nix
# NVIDIA drivers are unfree
nixpkgs.config.allowUnfree = true;
services.xserver.videoDrivers = [ "nvidia" ];
hardware.opengl.enable = true;
```

Then you can use the `jaxlibWithCuda` package (equivalent to setting the `cudaSupport` parameter):

```nix
let
  # Last updated 01/31/2022. Check status.nixos.org for updates.
  pkgs = import (fetchTarball("https://github.com/NixOS/nixpkgs/archive/376934f4b7ca6910b243be5fabcf3f4228043725.tar.gz")) {};
in pkgs.mkShell {
  buildInputs = with pkgs; [
    python3
    python3Packages.jax
    python3Packages.jaxlibWithCuda
  ];
}
```

You can test that JAX is using the GPU as intended with

```bash
# after version 0.8.0
python -c "import jax.extend as ex; print(ex.backend.get_backend().platform)"

# before version 0.8.0
python -c "from jax.lib import xla_bridge; print(xla_bridge.get_backend().platform)"
```

It should print either `cpu`, `gpu`, or `tpu`.

> **Note:** [Hydra](Hydra.md) may not cache `jaxlibWithCuda` builds on cache.nixos.org since CUDA is [unfree software](Unfree_software.md). @samuela publishes builds on a public cachix [ploop](https://app.cachix.org/cache/ploop#pull) cache. These are periodically built and pushed from [nixpkgs-upkeep](https://github.com/samuela/nixpkgs-upkeep/).

## FAQ

### How do I package JAX libraries?

Never ever ever put `jaxlib` in `propagatedBuildInputs`. However, it may live happily in `buildInputs` or `checkInputs`. See <https://github.com/NixOS/nixpkgs/pull/156808> for context.

### RuntimeError: Unknown: no kernel image is available for execution on the device

This usually indicates that you have a driver version that is too old for the CUDA toolkit version the package is built with. The easiest fix is to set the environment variable `XLA_FLAGS="--xla_gpu_force_compilation_parallelism=1"`. Also consider upgrading your CUDA driver.

See <https://github.com/google/jax/issues/5723#issuecomment-913038780>.
