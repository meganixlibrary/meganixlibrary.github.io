---
title: "Disko"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Disko"
license: "MIT"
updated: "2026-10-25"
revision: 35240
categories: ["Filesystem", "Deployment"]
---

# Disko

**[Disko](https://github.com/nix-community/disko)** is a utility and [NixOS module](NixOS_modules.md) for declarative disk partitioning.

[Disko Documentation Index](https://github.com/nix-community/disko/blob/master/docs/INDEX.md)

## Usage

The following example creates a new GPT partition table for the disk `/dev/vda` including two partitions for EFI boot and a [bcachefs](Bcachefs.md) root filesystem.

`disko-config.nix`
```nix
{
  disko.devices = {
    disk = {
      main = {
        device = "/dev/vda";
        type = "disk";
        content = {
          type = "gpt";
          partitions = {
            ESP = {
              end = "500M";
              type = "EF00";
              content = {
                type = "filesystem";
                format = "vfat";
                mountpoint = "/boot";
              };
            };
            root = {
              name = "root";
              end = "-0";
              content = {
                type = "filesystem";
                format = "bcachefs";
                mountpoint = "/";
              };
            };
          };
        };
      };
    };
  };
}
```

The following command will apply the disk layout specified in the configuration and mount them afterwards. Warning: This will erase all data on the disk.

> **Warning:** The disko commands will erase all existing data on your disk and repartition it according to the given configuration.

```console
# nix run github:nix-community/disko/latest -- --mode disko ./disko-config.nix
```

Alternativley use a disk layout configuration of a [remote repository](https://github.com/Lassulus/flakes-testing) containing a `flake.nix` file as an entry point.

```console
# nix run github:nix-community/disko/latest -- --mode disko --flake github:Lassulus/flakes-testing#fnord
```

The commands above requires [Flake](Flakes.md) features available on your system.

To verify both partitions got mounted correctly, run

```console
# mount | grep /mnt
```

## Configuration

In case the NixOS base system was installed on a partition layout bootstrapped with Disko, the disk config itself can be integrated into the system. First copy the file, for example `disko-config.nix` into your system configuration directory

```console
# cp disko-config.nix /etc/nixos/
```

Add the Disko module on a flake-enabled system. Insert the required input and reference it and your `disko-config.nix` in the modules section. For alternative installation methods consult the Disko [quickstart guide](https://github.com/nix-community/disko/blob/master/docs/quickstart.md).

`/etc/nixos/flake.nix`
```nix
{
  inputs = {
    nixpkgs.url = "https://channels.nixos.org/nixos-26.05/nixexprs.tar.zst";
    disko.url = "github:nix-community/disko/latest";
    disko.inputs.nixpkgs.follows = "nixpkgs";
  };

  outputs = {self, nixpkgs, disko, ...}@inputs: {

    nixosConfigurations.mysystem = inputs.nixpkgs.lib.nixosSystem {
      system = "x86_64-linux";
      specialArgs.inputs = inputs;
      modules = [
        disko.nixosModules.disko
        ./disko-config.nix
        {
          disko.devices.main.device = nixpkgs.lib.mkForce "/dev/vda";
        }
        ./configuration.nix
      ];
    };
  };
}
```

Ensure that there are no automatically generated entries of `fileSystems` options in `/etc/nixos/hardware-configuration.nix`. Disko will automatically generate them for you. Rebuild your system to apply the Disko configuration.
