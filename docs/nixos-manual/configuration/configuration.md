---
title: "Guides"
source: "nixos-manual"
url: "https://nixos.org/manual/nixos/stable/#ch-configuration"
license: "MIT"
---

# Guides

These guides describe how to configure various aspects of a NixOS machine through the configuration file `/etc/nixos/configuration.nix`. As described in [Changing the Configuration](../installation/changing-config.md), changes to this file only take effect after you run `nixos-rebuild`.

## Contents

- [Configuration Syntax](config-syntax.md)
  - [NixOS Configuration File](config-file.md)
  - [Abstractions](abstractions.md)
  - [Modularity](modularity.md)
- [Package Management](package-mgmt.md)
  - [Declarative Package Management](declarative-packages.md)
  - [Customising Packages](customizing-packages.md)
  - [Adding Custom Packages](adding-custom-packages.md)
  - [Ad-Hoc Package Management](ad-hoc-packages.md)
- [User Management](user-mgmt.md)
- [File Systems](file-systems.md)
  - [LUKS-Encrypted File Systems](luks-file-systems.md)
  - [SSHFS File Systems](sshfs-file-systems.md)
  - [NFS File Systems](nfs-file-systems.md)
  - [Overlayfs](overlayfs.md)
- [Networking](networking.md)
  - [NetworkManager](network-manager.md)
  - [Secure Shell Access](ssh.md)
  - [IPv4 Configuration](ipv4-config.md)
  - [IPv6 Configuration](ipv6-config.md)
  - [Firewall](firewall.md)
  - [Wireless Networks](wireless.md)
  - [Ad-Hoc Configuration](ad-hoc-network-config.md)
  - [Renaming network interfaces](renaming-interfaces.md)
- Graphical Desktops
  - [X Window System](x-windows.md)
  - [Wayland](wayland.md)
  - [GPU acceleration](gpu-accel.md)
  - [Xfce Desktop Environment](xfce.md)
- Building Images
  - [Building a NixOS (Live) ISO](../installation/building-nixos.md)
  - [Building Images with `nixos-rebuild build-image`](../installation/building-images-via-nixos-rebuild-build-image.md)
  - [Building Images via `systemd-repart`](../installation/building-images-via-systemd-repart.md)
- [Administration](../administration/running.md)
  - [Service Management](../administration/service-mgmt.md)
  - [Rebooting and Shutting Down](../administration/rebooting.md)
  - [User Sessions](../administration/user-sessions.md)
  - [Logging](../administration/logging.md)
  - [Cleaning the Nix Store](../administration/cleaning-store.md)
- [Container Management](../administration/containers.md)
  - [Imperative Container Management](../administration/imperative-containers.md)
  - [Declarative Container Specification](../administration/declarative-containers.md)
  - [Container Networking](../administration/container-networking.md)
- [Troubleshooting](../administration/troubleshooting.md)
  - [Boot Problems](../administration/boot-problems.md)
  - [Maintenance Mode](../administration/maintenance-mode.md)
  - [Rolling Back Configuration Changes](../administration/rollback.md)
  - [Nix Store Corruption](../administration/store-corruption.md)
  - [Network Problems](../administration/network-problems.md)
