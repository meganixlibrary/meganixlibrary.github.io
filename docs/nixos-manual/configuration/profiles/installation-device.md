---
title: "Installation Device"
source: "nixos-manual"
url: "https://nixos.org/manual/nixos/stable/#sec-profile-installation-device"
license: "MIT"
---

# Installation Device

Provides a basic configuration for installation devices like CDs. This enables redistributable firmware, includes the [Clone Config profile](clone-config.md) and a copy of the Nixpkgs channel, so `nixos-install` works out of the box.

Documentation for [Nixpkgs](../../../nixos-options/documentation.md#documentationenable) and [NixOS](../../../nixos-options/documentation.md#documentationnixosenable) are forcefully enabled (to override the [Minimal profile](minimal.md) preference); the NixOS manual is shown automatically on TTY 8, udisks is disabled. Autologin is enabled as `nixos` user, while passwordless login as both `root` and `nixos` is possible. Passwordless `sudo` is enabled too. [NetworkManager](../../../nixos-options/networking/networkmanager.md#networkingnetworkmanagerenable) is enabled and can be configured interactively with `nmtui`.

It is explained how to login, start the ssh server, and if available, how to start the display manager.

Several settings are tweaked so that the installer has a better chance of succeeding under low-memory environments.
