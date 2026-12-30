---
title: "NixOS as a server"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/NixOS_as_a_server"
license: "MIT"
updated: "2025-06-25"
revision: 23243
categories: ["NixOS", "Server"]
---

# NixOS as a server

[NixOS](NixOS.md) is well-suited for server deployments, offering declarative, reproducible system configurations and atomic system upgrades and rollbacks. This page provides an overview of configuring, deploying, and maintaining NixOS systems in server environments.

## Initial setup

Refer to the [NixOS Installation Guide](NixOS_Installation_Guide.md) for detailed installation instructions.

For setting up NixOS in the cloud, refer to the [NixOS friendly hosters](NixOS_friendly_hosters.md).

For guidance on defining and maintaining your system configuration, consult [NixOS system configuration](NixOS_system_configuration.md).

## NixOS infrastructure tools

### Deployment orchestration

- [nixos-anywhere](Nixos-anywhere.md) - Install NixOS everywhere via SSH
- [Colmena](https://github.com/zhaofengli/colmena) - A simple, stateless NixOS deployment tool modeled after NixOps and morph, written in Rust
- [Morph](Morph.md) - NixOS deployment tool
- [Clan](Clan.md) - Peer-to-peer computer management framework for NixOS
- [Krops](Krops.md) - Lightweight  toolkit to deploy NixOS systems
- [deploy-rs](https://github.com/serokell/deploy-rs) - A simple, multi-profile Nix-flake deploy tool
- [NixOps](NixOps.md) - Native NixOS deployment tool for cloud and virtual infrastructure (not currently recommended)

### Binary cache and CI

See the main pages, [Binary Cache](Binary_Cache.md) and [Continuous Integration (CI)](Continuous_Integration_(CI).md).

- [Cachix](https://www.cachix.org/) - Share binaries between CI, development and deployment environments
- [Attic](https://github.com/zhaofengli/attic) - Self-hostable Nix Binary Cache server backed by an S3-compatible storage provider
- [Hydra](Hydra.md) - Tool for continuous integration testing and software release

### Secrets management

- [Agenix](Agenix.md) - commandline tool for managing secrets in your Nix configuration
- [sops-nix](https://github.com/Mic92/sops-nix) - Atomic, declarative, and reproducible secret provisioning for NixOS based on sops

Refer to [Comparison of secret managing schemes](Comparison_of_secret_managing_schemes.md) for additional tools and in-depth comparisions

## Common server configurations

### Web servers

- [Nginx](Nginx.md) - Web server that can also be used as a reverse proxy, load balancer, mail proxy and HTTP cache.
- [Apache Httpd](Apache_Httpd.md) - Free and open-source cross-platform web server
- [Caddy](Caddy.md) - Extensible, cross-platform, open-source web server written in Go

### File sharing and storage

- [NFS](NFS.md) - Unix-based network file sharing
- [Samba](Samba.md) - Windows-compatible file and printer sharing

### Backup and replication

- [ZFS](ZFS.md) - With native snapshots and replication
- [Syncthing](Syncthing.md) - Decentralized file synchronization application
- [Restic](Restic.md) - Fast and secure backup program
- [Borg backup](Borg_backup.md) - Deduplicating incremental backup program for local and remote data
- [Rclone](Rclone.md) - Command-line program that synchronizes files and directories between different cloud storage services

### VPN and networking

- [WireGuard](https://wiki.nixos.org/wiki/WireGuard) - Fast, modern, secure VPN tunnel
- [OpenVPN](OpenVPN.md) - Flexible VPN implementation for secure networking
- [Firewall](Firewall.md) - NixOS has an integrated firewall based on iptables or nftables
- [SSH](SSH.md) - secure remote administration.

## See Also

- [NixOS friendly hosters](NixOS_friendly_hosters.md) - Guides on setting up NixOS with various cloud providers
- [NixOS Installation Guide](NixOS_Installation_Guide.md)
- [NixOS as a desktop](NixOS_as_a_desktop.md) - Desktop counterpart to this article
- [NixOS system configuration](NixOS_system_configuration.md)
