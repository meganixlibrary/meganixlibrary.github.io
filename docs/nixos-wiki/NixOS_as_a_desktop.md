---
title: "NixOS as a desktop"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/NixOS_as_a_desktop"
license: "MIT"
updated: "2026-01-05"
revision: 29374
categories: ["Desktop", "Guide", "NixOS"]
---

# NixOS as a desktop

[NixOS](NixOS.md) is a versatile operating system suitable for a wide range of use cases. This page is intended for users who wish to run NixOS as their primary desktop environment, either on physical hardware or within a virtual machine. Additionally, users planning to deploy NixOS in [cloud](NixOS_friendly_hosters.md) environments or on specialized server infrastructure may find it helpful to begin with the concepts and practices introduced here, as they provide a useful foundation for working within the broader [Nix ecosystem](Nix_ecosystem.md).

## Installation

Refer to [NixOS Installation Guide](NixOS_Installation_Guide.md) to get started. Keep in mind that, for a desktop installation, you will probably want to make sure you start with at least 30 GiB of available disk space to allow for the [desktop environments](https://wiki.nixos.org/wiki/Category:Desktop_environment), [web browsers](https://wiki.nixos.org/wiki/Category:Web_Browser), and other [graphical applications](https://wiki.nixos.org/wiki/Category:Applications), that would be typical of daily use. 15 GiB might be enough for a fairly bare-bones setup.

## Managing your configuration

As described in the [Overview of the NixOS Linux distribution#Declarative Configuration](NixOS.md#declarative-configuration), NixOS is designed to be configured declaratively. This means the entire system configuration, including installed packages, system services, kernel parameters, and user accounts is defined in configuration files, typically in `/etc/nixos/configuration.nix`. These settings can then be applied consistently and reproducibly across machines.

The process for managing your configuration is documented in the [NixOS official manual](https://nixos.org/manual/nixos/stable/#ch-configuration).

### System Configuration

*Main article: [NixOS system configuration](NixOS_system_configuration.md)*

The primary configuration file, `/etc/nixos/configuration.nix`, defines system-wide settings. This includes options like enabling services, managing system users, setting hardware options, and specifying installed packages. Changes are applied with:

```console
# nixos-rebuild switch
```

### User configuration with Home Manager

For managing per-user configurations such as application preferences, command-line tools, and dotfiles, [Home Manager](Home_Manager.md) provides a convenient, declarative approach. It allows users to define which programs should be installed and how they should be configured, without needing to include those settings in the system-wide [configuration.nix](https://nixos.org/manual/nixos/stable/#sec-changing-config).

Home Manager can be used independently of the system configuration and works with both traditional setups and newer [Flakes](Flakes.md)-based configurations.

### With Flakes

For users looking for a more streamlined and reproducible way to manage NixOS configurations, the [Flakes](Flakes.md) feature has been gaining popularity within the community. While Flakes introduce some new concepts compared to traditional workflows, many users find them a convenient and organized approach to managing system and development configurations.

Refer to [NixOS system configuration#Defining NixOS as a flake](NixOS_system_configuration.md#defining-nixos-as-a-flake) for details on getting started.

## Beyond initial setup

Once your basic NixOS installation is complete and functional, you can further customize your system with a variety of optional configurations tailored for desktop use. For a list of recommended initial system configurations, see [NixOS Installation Guide#NixOS configuration](NixOS_Installation_Guide.md#nixos-configuration).

Common configuration areas include:

#### Desktop Environments

Install and configure full-featured environments such as [GNOME](GNOME.md), [KDE Plasma](KDE.md), or [Xfce](Xfce.md).

See [Category:Desktop environment](https://wiki.nixos.org/wiki/Category:Desktop_environment) for a full list.

#### Window Managers

Set up lightweight or tiling window managers like [i3](I3.md), [Sway](Sway.md), [Hyprland](Hyprland.md), or [XMonad](XMonad.md).

See [Category:Window managers](https://wiki.nixos.org/wiki/Category:Window_managers) for a full list.

#### Display Managers (Login Managers)

Configure graphical session managers such as [GDM](GNOME.md), [SDDM](KDE.md), or [LightDM](LightDM.md).

#### Audio Setup

Enable and configure [audio](https://wiki.nixos.org/wiki/Category:Audio) systems like [PipeWire](PipeWire.md), [PulseAudio](PulseAudio.md), or [ALSA](ALSA.md).

#### Network Management

Use tools such as [NetworkManager](NetworkManager.md) or [systemd-networkd](Systemd/networkd.md) for managing [network](Networking.md) connections.

#### Bluetooth Support

Set up [Bluetooth](Bluetooth.md) with blueman or other management tools.

#### Power Management

Configure [laptop](Laptop.md) [battery management](Power_Management.md), suspend, and hibernation with tools like [tlp](Laptop.md#tlp) or [systemd](Systemd.md) services.

#### Printing and Scanning

Enable [Cups](Printing.md) for printer support and tools like Sane for [scanning](Scanners.md) devices.

## Tips and tricks

### Modularizing your configuration with modules

*Main article: [NixOS system configuration#Modularizing your configuration with modules](NixOS_system_configuration.md#modularizing-your-configuration-with-modules)*

## See also

- [Overview of the NixOS Linux distribution](NixOS.md)
- [Comparison of NixOS setups](Comparison_of_NixOS_setups.md) for a table comparing some popular choices.
- [Configuration Collection](Configuration_Collection.md) for a long list within the wiki.
- [nix-flake](https://github.com/topics/nix-flake), [nixos-configuration](https://github.com/topics/nixos-configuration), [nixos-dotfiles](https://github.com/topics/nixos-dotfiles) Github topics
- [Wil T Nix Guides](Wil_T_Nix_Guides.md) Youtube video format guide
