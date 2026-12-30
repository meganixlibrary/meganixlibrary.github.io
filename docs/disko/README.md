---
title: "disko - Declarative disk partitioning"
source: "disko"
url: "https://github.com/nix-community/disko/blob/2e99380b326b8007a24c3ab27551a9de8c652e1c/README.md"
license: "MIT"
---

# disko - Declarative disk partitioning

NixOS is a Linux distribution where everything is described as code, with one
exception: during installation, the disk partitioning and formatting are manual
steps. **disko** aims to correct this sad 🤡 omission.

This is especially useful for unattended installations, re-installation after a
system crash or for setting up more than one identical server.

## Overview

**disko** can either be used after booting from a NixOS installer, or in
conjunction with [nixos-anywhere](https://github.com/numtide/nixos-anywhere) if
you're installing remotely.

Before using **disko**, the specifications of the disks, partitions, type of
formatting and the mount points must be defined in a Nix configuration. You can
find [examples](https://github.com/nix-community/disko/tree/2e99380b326b8007a24c3ab27551a9de8c652e1c/example) of typical configurations in the Nix community
repository, and use one of these as the basis of your own configuration.

You can keep your configuration and re-use it for other installations, or for a
system rebuild.

**disko** is flexible, in that it supports most of the common formatting and
partitioning options, including:

- Disk layouts: GPT, MBR, and mixed.
- Partition tools: LVM, mdadm, LUKS, and more.
- Filesystems: ext4, btrfs, ZFS, bcachefs, tmpfs, and others.

It can work with these in various configurations and orders, and supports
recursive layouts.

## How to use disko

Disko doesn't require installation: it can be run directly from nix-community
repository. The [Quickstart Guide](quickstart.md) documents how to run
Disko in its simplest form when installing NixOS. Alternatively, you can also
use the new [disko-install](disko-install.md) tool, which combines
`disko` and `nixos-install` into one step.

For information on other use cases, including upgrading from an older version of
**disko**, using **disko** without NixOS and downloading the module, see the
[How To Guide](HowTo.md)

For more detailed options, such as command line switches, see the
[Reference Guide](reference.md)

To access sample configurations for commonly-used disk layouts, refer to the
[examples](https://github.com/nix-community/disko/tree/2e99380b326b8007a24c3ab27551a9de8c652e1c/example) provided.

Disko can be also used to create [disk images](disko-images.md).

## Sample Configuration and CLI command

A simple disko configuration may look like this:

```nix
{
  disko.devices = {
    disk = {
      my-disk = {
        device = "/dev/sda";
        type = "disk";
        content = {
          type = "gpt";
          partitions = {
            ESP = {
              type = "EF00";
              size = "500M";
              content = {
                type = "filesystem";
                format = "vfat";
                mountpoint = "/boot";
                mountOptions = [ "umask=0077" ];
              };
            };
            root = {
              size = "100%";
              content = {
                type = "filesystem";
                format = "ext4";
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

If you'd saved this configuration in /tmp/disk-config.nix, and wanted to create
a disk named /dev/sda, you would run the following command to partition, format
and mount the disk.

```console
sudo nix --experimental-features "nix-command flakes" run github:nix-community/disko/latest -- --mode destroy,format,mount /tmp/disk-config.nix
```

## Related Tools

This tool is used by
[nixos-anywhere](https://github.com/numtide/nixos-anywhere), which carries out a
fully-automated remote install of NixOS.

We also acknowledge https://github.com/NixOS/nixpart, the conceptual ancestor of
this project.

## Licensing and Contribution details

This software is provided free under the
[MIT Licence](https://opensource.org/licenses/MIT).

If you want to contribute, check out [CONTRIBUTING.md](https://github.com/nix-community/disko/blob/2e99380b326b8007a24c3ab27551a9de8c652e1c/CONTRIBUTING.md).

## Get in touch

We have a public matrix channel at
[disko](https://matrix.to/#/#disko:nixos.org).

---

This project is supported by [Numtide](https://numtide.com/).

We are a team of independent freelancers that love open source.  We help our
customers make their project lifecycles more efficient by:

- Providing and supporting useful tools such as this one
- Building and deploying infrastructure, and offering dedicated DevOps support
- Building their in-house Nix skills, and integrating Nix with their workflows
- Developing additional features and tools
- Carrying out custom research and development.

[Contact us](https://numtide.com/contact) if you have a project in mind, or if
you need help with any of our supported tools, including this one. We'd love to
hear from you.
