---
title: "Comparison of NixOS setups"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Comparison_of_NixOS_setups"
license: "MIT"
updated: "2026-06-01"
revision: 32416
categories: ["Community", "Lists"]
aliases: ["Comparison of NixOS configurations"]
---

# Comparison of NixOS setups

This table provides a **comparison of NixOS setups**, may them be templates, user or domain-specific setups, and more. It can be useful to NixOS users who want to take inspiration and learn from existing configurations.

## Definitions

**Name**

Name of the setup.

**Domain**

The application of the setup, including template, user configuration, or domain-specific configuration.

**Flakes**

Whether it implements [Flakes](Flakes.md) or not.

**Home Manager**

Whether it makes use of [Home Manager](Home_Manager.md) or not.

**Secrets**

A list of supported [secret management schemes](Comparison_of_secret_managing_schemes.md).

**File system**

A list of the main file systems used (e.g. BTRFS, ZFS, EXT4, etc).

**System encryption**

Whether it has encryption on a system level or not, and the software it uses for encryption (e.g. LUKS, ZFS native, etc).

**Opt-in state**

Whether it supports opt-in state or not.

**Display server**

A list of supported display servers (e.g. X, Wayland, etc)

**Desktop environment**

A list of supported desktop environments (e.g. i3, GNOME, KDE, LXQt, Sway, XFCE, Xmonad, etc).

**Maintained**

Whether its repository has commits in the last 10 months or not.

**Repository**

Link to the repository.

## General information

| Name | Domain | [Flakes](Flakes.md) | [Home Manager](Home_Manager.md) | [Secrets](Comparison_of_secret_managing_schemes.md) | File system | System encryption | Opt-in state | Display server | Desktop environment / Window manager | Maintained | Repository |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Digga | Library, framework | Yes | Yes | agenix | None | No | No | None | None | [No](https://github.com/divnix/digga/issues/503) | [divnix/digga](https://github.com/divnix/digga) |
| DevOS | Template (Digga) | Yes | Yes | agenix | None | No | No | None | None | [No](https://github.com/divnix/digga/issues/503) | [divnix/digga/examples/devos](https://github.com/divnix/digga/tree/main/examples/devos) |
| hlissner/dotfiles | User configuration | Yes | Yes | agenix | [ZFS](ZFS.md) | Yes (LUKS) | No | X | bspwm | Yes | [hlissner/dotfiles](https://github.com/hlissner/dotfiles) |
| ~hutzdog/dotfiles | User configuration | Yes | Yes | pass-secret-service | [Btrfs](Btrfs.md) | No | No | X | Awesome | No | [~hutzdog/dotfiles](https://man.sr.ht/~hutzdog/dotfiles) |
| nixos-flake-example | Template | Yes | No | None | None | No | No | None | None | No | [colemickens/nixos-flake-example](https://github.com/colemickens/nixos-flake-example) |
| SoxinOS | Template | Yes | Yes | sops-nix | None | No | No | X | i3 | Yes | [SoxinOS/soxin](https://github.com/SoxinOS/soxin) |
| not-os | Domain-specific<br>(embedded system) | No | No | None | None | No | No | None | None | Yes | [cleverca22/not-os](https://github.com/cleverca22/not-os) |
| NixOS-WSL | Template (WSL) | Yes | No | None | None | No | No | None | None | Yes | [Trundle/NixOS-WSL](https://github.com/Trundle/NixOS-WSL) |
| Simple NixOS Mailserver | Domain-specific<br>(mail server) | Yes | No | None | None | No | No | None | None | Yes | [simple-nixos-mailserver/nixos-mailserver](https://gitlab.com/simple-nixos-mailserver/nixos-mailserver) |
| Nix Portable | Domain-specific<br>(portable Nix binary) | Yes | No | None | None | No | No | None | None | Yes | [DavHau/nix-portable](https://github.com/DavHau/nix-portable) |
| rasendubi/dotfiles | User configuration | Yes | Yes | GPG, Yubikey | None | No | No | X | EXWM | Yes | [rasendubi/dotfiles](https://github.com/rasendubi/dotfiles) |
| RGBCube/NCC | User configuration | Yes | Yes | agenix | [Btrfs](Btrfs.md), [Ext4](Ext4.md) | No | No | Wayland | Hyprland | Yes | [RGBCube/NCC](https://github.com/RGBCube/NCC) |
| puffnfresh/nix-files | User configuration | No | Yes | | [ZFS](ZFS.md) | No | No | X, Wayland | XMona, Xfce, Sway | Yes | [puffnfresh/nix-files](https://github.com/puffnfresh/nix-files) |
| Shabka | User configuration | No | Yes | | [Btrfs](Btrfs.md) | No | No | X | i3 | No | [kalbasit/shabka](https://github.com/kalbasit/shabka) |
| MatthewCroughan/nixcfg | User configuration | Yes | Yes | None | [ZFS](ZFS.md) | Yes (LUKS) | No | Wayland | Sway | No | [MatthewCroughan/nixcfg](https://github.com/MatthewCroughan/nixcfg) |
| Icy-Thought/Snowflake | User configuration | Yes | Yes | agenix | [Ext4](Ext4.md) | No | No | X | Xmonad, LeftWM, Gnome, KDE Plasma | Yes | [Icy-Thought/Snowflake](https://github.com/Icy-Thought/Snowflake) |
| NixOSEncryptedLiveCD | Domain-specific | No | No | | | Yes (LUKS) | Yes | X, Wayland | GNOME, KDE, Mate, LXQt, Enlightenment, Sway, Xfce, Lumina | No | [adrianparvino/NixOSEncryptedLiveCD](https://github.com/adrianparvino/NixOSEncryptedLiveCD) |
| tudurom/dotfiles | User configuration | Yes | Yes | agenix | [Btrfs](Btrfs.md), [ZFS](ZFS.md) | Yes (LUKS) | Yes | X, Wayland | Sway, Gnome | Yes | [tudurom/dotfiles](https://github.com/tudurom/dotfiles) |
| balsoft/nixos-config | User configuration | Yes | Yes | | [Ext4](Ext4.md) | Yes (LUKS) | Yes | Wayland | Sway | Yes | [balsoft/nixos-config](https://github.com/balsoft/nixos-config) |
| srid/nixos-config | User configuration | Yes | Yes | | [Ext4](Ext4.md) | No | No | X | Xmonad, Gnome, KDE Plasma | Yes | [srid/nixos-config](https://github.com/srid/nixos-config) |
| mt-caret/nix-config | User configuration | No | Yes | | [Btrfs](Btrfs.md) | No | Yes | X | Xmonad | No | [mt-caret/nix-config](https://github.com/mt-caret/nix-config) |
| grahamc/nixos-config | User configuration | No | No | | [ZFS](ZFS.md) | Yes (LUKS) | No | X, Wayland | i3, Sway | No | [grahamc/nixos-config](https://github.com/grahamc/nixos-config) |
| Ericson2314/nixos-configuration | User configuration | No | Yes | | [ZFS](ZFS.md) | Yes (LUKS) | No | X, Wayland | Sway, Xmonad | Yes | [Ericson2314/nixos-configuration](https://github.com/Ericson2314/nixos-configuration) |
| vms.nix | Domain-specific<br>(virtual machines) | No | No | | [Ext4](Ext4.md) | No | No | None | None | No | [Nekroze/vms.nix](https://github.com/Nekroze/vms.nix) |
| engmark/root | User configuration | No | No | None | None | No | No | X, Wayland | GNOME, KDE Plasma | Yes | [engmark/root](https://gitlab.com/engmark/root) |
| kiara/cfg | User configuration | Yes | Yes | sops-nix | [Btrfs](Btrfs.md) | Yes (LUKS) | Yes | Wayland | Niri | Yes | [kiara/cfg](https://codeberg.org/kiara/cfg) |

## External links

- [GitHub search by most starred "nixos language:nix"](https://github.com/search?o=desc&p=1&q=nixos+language%3Anix&s=stars&type=Repositories)
- [Most starred public NixOS repos on GitLab](https://gitlab.com/explore/projects/topics/nixos?sort=stars_desc&visibility_level=20)
