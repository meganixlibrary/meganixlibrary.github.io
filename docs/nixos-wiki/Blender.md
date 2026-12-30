---
title: "Blender"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Blender"
license: "MIT"
updated: "2026-12-19"
revision: 36076
categories: ["Applications"]
---

# Blender

[Blender](https://www.blender.org/) is an open-source 3D suite for modelling, animation, VFX, and more.

## Installation

The default `blender` nix package is compiled without support for any compute APIs (CUDA, OptiX, oneAPI, HIP), and can be installed with the following in your configuration.

```nix
environment.systemPackages = with pkgs; [
  blender
];
```

If you want to install Blender with support for compute APIs, see: [Advanced installation](Blender.md#advanced-installation)

## Configuration

### Installing with additional Python packages

To install additional Python modules into Blender, use the `withPackages` attribute.

Example using a normal Blender package:

```nix
environment.systemPackages = with pkgs; [
  (blender.withPackages(ps: [ ps.pyserial ps.fs ]))
];
```

Examples using abnormal Blender Packages:

```nix
let
  blender-cuda = blender.override {config.cudaSupport=true; config.rocmSupport=false; };
in {

  environment.systemPackages = with pkgs; [
    (blender-cuda.withPackages(ps: [ ps.yq ]))
#   (pkgsRocm.blender.withPackages(ps: [ ps.pyserial ps.fs ]))
  ];
}
```

In these functions, `ps` is an alias for `python313Packages`.

Installing with additional packages will result in a binary named `blender-wrapped`, as it adds the python modules by wrapping Blender in a custom Python environment.

When using a binary or unofficial Blender nix package, support for this feature will vary depending on if and how the packager implemented it.

A workaround if using a package that doesn't support `withPackages` is to install the python packages globally.

```nix
environment.systemPackages = with pkgs; [
  python313Packages.yq
  python313Packages.pyserial
];
```

Or if it fits your use case better, you can install them in a nix-shell and run Blender from within that shell.

`shell.nix`
```nix
let
  nixpkgs = fetchTarball "https://github.com/NixOS/nixpkgs/tarball/nixos-25.11";
  pkgs = import nixpkgs { config = {}; overlays = []; };
in

pkgs.mkShellNoCC {
  packages = with pkgs; [
    python313Packages.yq
    python313Packages.fs
#     Optionally you can declare the Blender package you want to use in the shell, so you can run the shell in --pure.
#     Can be useful if you're trying to make a reproducible development shell or similar.
    pkgsRocm.blender
  ];

}
```

## Tips and tricks

### Blendfarm

The Blendfarm network renderer for Blender is handled by [`services.blendfarm`](https://search.nixos.org/options?show=services.blendfarm). A very simple example configuration is shown below.

`configuration.nix`
```nix
{
  services.blendfarm = {
    enable = true ;
    openFirewall = true;
    blenderPackage = pkgs.blender;
  };
}
```

## Advanced installation

- [Binary packages](Blender.md#binary-packages) for Blender binary packages with support for all APIs
- [CUDA & OptiX](Blender.md#cuda--optix) for support for NVIDIA's CUDA & OptiX
- [HIP](Blender.md#hip) for support for AMD's HIP
- [oneAPI](Blender.md#oneapi) for support for Intel's oneAPI
- [Other methods](Blender.md#other-methods)

### Binary packages

These are alternative distribution methods that package the Blender binaries, meaning they have support for all APIs.

#### Steam

Installing [Blender through Steam](https://store.steampowered.com/app/365670/Blender/) will run Linux native Blender in the Steam Runtime environment, and it will receive automatic updates through Steam. Note that if you make Steam run the Windows version (through Proton) by selecting "Force the use of a specific Steam Play compatibility tool" under Properties > Compatibility, the APIs will fail as they will not have the relevant Windows drivers. To use a different version than the default (latest stable), go to Properties > Game Versions & Betas.

#### The blender-bin flake

The unofficial [blender-bin](https://github.com/edolstra/nix-warez/tree/master/blender) flake, provided by edolstra, packages the binary release of Blender for NixOS, and hosts it on FlakeHub [here](https://flakehub.com/flake/edolstra/blender-bin?view=usage). However, it has not been updated since Blender 5.0.1. The following demonstrates how to add the flake to a [flake-based configuration](NixOS_system_configuration.md#defining-nixos-as-a-flake).

`flake.nix`
```nix
{
  description = "blender-bin example";

  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs";
  # the '*' specifies the newest release
    blender-bin.url = "https://flakehub.com/f/edolstra/blender-bin/*";
  };

  outputs = { self, nixpkgs, blender-bin }: {
    nixosConfigurations.hostname = nixpkgs.lib.nixosSystem rec {
      system = "x86_64-linux"; # the flake does not currently build for aarch64-linux
      specialArgs = { inherit self system; };
      modules = [
	    ({self, system, ...}: {
		  environment.systemPackages = with self.inputs.blender-bin.packages.${system}; [
  # 'default' is the latest blender version, though you can also pull a specific version e.g. 'blender_4_3'
			default
		  ];
	    })
      ];
    };
  };
}
```

### CUDA & OptiX

By default Nixpkgs builds software with CUDA (and therefore OptiX) support disabled, because of the unfree license. For Blender there are multiple ways around this, detailed below.

#### The cudaSupport Flag

Whether a compatible package is built with CUDA support is managed by the `cudaSupport` flag enabled.

The following example shows how to override specifically the Blender package for CUDA support, for general information on the topic see: [Enabling CUDA In Packages](CUDA.md#enabling-cuda-in-packages).

```nix
environment.systemPackages = with pkgs; [
  (blender.override {config.cudaSupport=true; config.rocmSupport=false;})

/* (blender.override {
    config.cudaSupport=true;
    config.rocmSupport=true;}) # to compile blender with both HIP and CUDA/OptiX support */
];
```

If installing Blender with `cudaSupport`, it is highly recommended you set up a [CUDA binary cache](CUDA.md#setting-up-cuda-binary-cache). If you do not have one set up, and install Blender with `cudaSupport`, your machine will be compiling Blender from source.

Compiling Blender is very resource-intensive, so if you are unable to use a binary cache, please see the associated warning and information in [CUDA#Enabling CUDA In Packages](CUDA.md#enabling-cuda-in-packages).

#### Community flakes

In addition to the [blender-bin flake](Blender.md#the-blender-bin-flake), there is also [blender-cuda-nixos](https://github.com/adithyagenie/blender-cuda-nixos), which compiles Blender with `cudaSupport` enabled and caches it on cachix so you don't need to build it yourself. For the most up-to-date instructions on adding it to your configuration, see its [README](https://github.com/adithyagenie/blender-cuda-nixos/blob/master/README.md).

### HIP

With the deprecation of the `blender-hip` package,[^1] the easiest way to add Blender with HIP support is now with the `pkgsRocm.blender` package. Other methods are to use the `rocmSupport` config variable, or to use a [Binary Package](Blender.md#binary-packages).

The below example is Blender-specific. For more general information on enabling ROCm/HIP in your configuration, see: [AMD GPU#Enabling  ROCm & HIP For Packages](AMD_GPU.md#enabling-rocm--hip-for-packages).

```nix
environment.systemPackages = with pkgs; [

  pkgsRocm.blender

/* (blender.override {
    config.rocmSupport=true;
    config.cudaSupport=false;}) # (equivalent to `pkgsRocm.blender`) */

/* (blender.override {
    config.cudaSupport=true;
    config.rocmSupport=true;}) # to compile blender with both HIP and CUDA/OptiX support */
];
```

### oneAPI

Currently, Nixpkgs has extremely limited oneAPI support (see [🚩︎the tracking issue](https://github.com/NixOS/nixpkgs/issues/367722)), which is explicitly blocking [🚩︎Blender oneAPI support](https://github.com/NixOS/nixpkgs/issues/447245). As such, the current only way to have oneAPI support on NixOS is through one of the [Binary Packages](Blender.md#binary-packages).

### Other methods

You can also download the Blender binary from [blender.org](https://www.blender.org/download/) and run it using a program like [steam-run](Steam.md#fhs-environment-only), [nix-ld](Nix-ld.md) or [nix-alien](https://github.com/thiagokokada/nix-alien), patch the binary manually (see: [Packaging/Binaries](Packaging/Binaries.md)), or try using a container like [Distrobox](Distrobox.md) (see: [Distrobox: Using the GPU Inside the Container](https://distrobox.it/useful_tips/#using-the-gpu-inside-the-container)).

## Known issues

### UI is dim on Vulkan backend and KDE Plasma

A cross-distro issue on KDE Plasma with NVIDIA. A workaround option that doesn't require downgrading is to force XWayland by running Blender with the following command. See more information at the related [🚩︎issue](https://projects.blender.org/blender/blender/issues/155467) on Blender's repo.

```sh
WAYLAND_DISPLAY=0 blender
```

## References

[^1]: [#463064](https://github.com/NixOS/nixpkgs/pull/463064)
