---
title: "NixOS-based distributions"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/NixOS-based_distributions"
license: "MIT"
updated: "2026-12-28"
revision: 36130
categories: ["Lists"]
---

# NixOS-based distributions

NixOS has spawned a number of distributions and distribution-like projects throughout its existence. This page is intended to record details about notable Linux distributions related to nix and NixOS in some capacity whether they are forks, downstreams, starter configurations that yield a NixOS environment, independent OS projects merely built with nix, or some combination thereof.

Entries on this page are categorized by their relation to nix, their release status, and a brief description of what the project aims to do, or any other notable differences between it and NixOS.

When appropriate, entries are noted as having significant deviations from NixOS, such as having an alternate kernel, an alternate init system (PID 1), or whether some part of the nix project was forked in order to create it.

## Linux distributions and their relation to NixOS

This table lists a non-exhaustive selection of Linux distributions based on NixOS, forked from NixOS, or derived from Nix or NixOS in any other way.

| Distribution | Repository | Relation to NixOS | Status | Notes |
|---|---|---|---|---|
| [Abora OS](https://www.aboraos.org) | <https://github.com/AnimatedGTVR/Abora-OS> | - Based on NixOS | Released | A NixOS-based Linux distribution focused on making NixOS easier to use and customize. Includes a custom installer, ANIX system management tools, multiple desktop environments, and simplified system configuration and updates. |
| [Asterinas NixOS](https://asterinas.github.io/) | <https://github.com/asterinas/asterinas> | - Based on NixOS<br>- Alternate kernel | Released | Asterinas is a hybrid kernel written in rust with the aim of replicating Linux at the syscall level. Asterinas NixOS is an operating system built using nix and nixpkgs, but with the Asterinas kernel instead of the Linux kernel. |
| [Athena OS](https://athenaos.org/) | <https://github.com/Athena-OS/athena> | - Based on NixOS | Pre-release | For pentesting. Currently available under both Arch and Nix/NixOS |
| [Auxolotl](https://auxolotl.org) | <https://git.auxolotl.org/auxolotl> | - Built with nix<br>- Alternative to nixpkgs | Work in progress (WIP) | Auxolotl (or aux) is a community-made alternative to nixpkgs. It borrows some ideas from Guix, such as a binary bootstrap. It is also working to improve on the developer experience of nixpkgs. Not yet ready for daily use. |
| Bureautix | <https://github.com/cloud-gouv/bureautix-example> | - Based on NixOS | Beta | Bureautix is a working implementation of Sécurix for use in office workstations, IT operations, and bureaucratic institutions who want a secure operating system. |
| Cosmix Saigon | <https://codeberg.org/thesaigoneer/cosmix-saigon> | - Based on NixOS | Released | A spin of the Nixbook project with Cosmic as the primary desktop environment. |
| [CTRL-OS](https://docs.ctrl-os.com/) | N/A | - Based on NixOS<br>- LTS of nixpkgs | Open Beta | CTRL-OS is a commercially supported downstream distribution of NixOS focused on embedded devices. Offers a 5 year long-term support release that meets the conditions of the Cyber  Resilience Act (CRA). |
| Darnix | <https://github.com/jonhermansen/darnix> | - Built with nix<br>- Alternative kernel<br>- Alternative PID 1 | Work in Progress (WIP) | A working Darwin environment built using nix. Includes a working Darwin kernel and XNU. Not yet ready for daily use. |
| EduOS | <https://gitlab.com/eduos2/EduOS> | - Based on NixOS | Released | A purpose-built operating system used for administering the high-school French national exam in computer science. |
| Finix | <https://github.com/finix-community/finix> | - Based on NixOS<br>- Alternative PID 1<br>- Soft fork of nixpkgs | Work in progress (WIP) | NixOS with finit as PID 1. Currently working in an experimental capacity with most systems. |
| [GLF OS](https://glfos.org/) | <https://framagit.org/gaming-linux-fr/glf-os/glf-os> | - Based on NixOS | Released | Community distro for beginners and gaming oriented |
| [Guix System](https://guix.gnu.org/) | <https://codeberg.org/guix/guix.git> | - Fork of nix<br>- Alternative kernel<br>- Alternative package set | Released | NixOS but Guile Scheme instead of Nix and GNU underpinnings. Forked via "Developer & code sharing, project merging". |
| [Liminix](https://www.liminix.org/) | <https://gti.telent.net/dan/liminix> | - Based on NixOS | Work in progress (WIP) | Nix-based OpenWRT-style embedded Linux system for configuring consumer wifi routers. |
| [Jovian-NixOS](https://jovian-experiments.github.io/Jovian-NixOS/) | <https://github.com/Jovian-Experiments/Jovian-NixOS/> | - Based on NixOS | Released | A set of configuration and packages for running NixOS on a Steamdeck. |
| [Mobile NixOS](https://mobile-nixos.github.io/mobile-nixos/index.html) | <https://github.com/mobile-nixos/mobile-nixos> | - Based on NixOS | Released | A mobile-phone operating system built using NixOS. Works only on select devices. |
| [NixBook](https://nixbookos.org/) | <https://github.com/mkellyxp/nixbook> | - Based on NixOS | Released | Self-updating, simple, minimal, set-and-forget, Chromebook-like NixOS operating system for total beginners. Offers "standard" and "minimal" flavors. Aims to be a replacement to Windows and MacOS for average users. |
| NixBSD | <https://github.com/nixos-bsd/nixbsd/> | - Fork of nixpkgs<br>- Alternative kernel | Released | Unofficial NixOS fork with a FreeBSD kernel. |
| [NixithOS](https://nixithos.org/) | <https://github.com/YoungEscapist/nixithos> | - Based on NixOS<br>- Alternative PID 1 | Released | Experimental x86-64 distribution that translates service definitions from NixOS modules for use with s6, dinit, runit, OpenRC or Finit. The installer lets users select the init system. |
| NixNG | <https://github.com/nix-community/NixNG/> | - Based on NixOS<br>- Alternative PID 1 | Work in progress (WIP) | Lightweight NixOS for containers with multiple non-`systemd` init systems and a "minimal by default" package set. |
| NASty | <https://github.com/nasty-project/nasty> | - Based on NixOS | WIP but released ;) | NAS operating system built on NixOS and bcachefs. |
| nix-redox | <https://github.com/brittonr/nix-redox> | - Built with nix | Alpha | A distribution of [RedoxOS](https://www.redox-os.org), a Linux-compatible operating system built using rust, that is spun up using nix tooling. Not a full NixOS distro. Instead it is a build target of the nix build system. Can run a full graphical desktop in a web browser, QEMU, or as a disk image. |
| Sécurix | <https://github.com/cloud-gouv/securix> | - Based on NixOS | Beta | Sécurix is a NixOS-based secure operating system tailored for small to medium-sized teams. It provides a minimal, hardened environment with strong isolation, reproducibility, and policy-driven configurations to ensure operational security and compliance. |
| [SelfPrivacy](https://selfprivacy.org/) | <https://git.selfprivacy.org/SelfPrivacy> | - Based on NixOS | Released | SelfPrivacy is a cross-platform GUI application that allows users to install a self-hosted web server on a number of different hosting platforms. The resultant server is NixOS with a number of pre-configured services with some downstream customization. The OS is also modifiable via the SelfPrivacy app. |
| sixos | <https://codeberg.org/amjoseph/sixos> | - Based on NixOS<br>- Alternative PID 1 | Work in progress (WIP) | NixOS with s6 as the init system. Also includes an alternative to the overlay system, and an alternative boot manager, ownerboot. |
| [SnowflakeOS](https://snowflakeos.org/) | <https://github.com/snowfallorg> | - Based on NixOS | Alpha | For beginners. Not yet ready for daily use. |
| [Spectrum](https://spectrum-os.org/) | <https://spectrum-os.org/git/> | - Includes `nixpkgs` | Work in progress (WIP) | Spectrum is a project that aims to create a computer operating system, based on the principle of security by compartmentalization, that has a lower barrier to entry and is easier to use and maintain than other such systems. |
| [vpsAdminOS](https://vpsadminos.org/) | <https://github.com/vpsfreecz/vpsadminos> | - Based on NixOS | Released | vpsAdminOS is a small OS serving as a host for unprivileged Linux system containers. It is based on NixOS and not-os. |
| [Xinux](https://git.oss.uzinfocom.uz/xinux/) | <https://git.oss.uzinfocom.uz/xinux/> | - Based on NixOS | 6 month rolling release | User friendly general purpose distro originally hard fork of SnowflakeOS. |

## Deprecated distributions

Entries in this list are deprecated, unmaintained, under-maintained, or suspected abandoned. Some active distributions may still continue development of these projects as a fork.

| Distribution | Repository | Relation to NixOS | Reason Deprecated | Notes |
|---|---|---|---|---|
| RedNixOS | <https://github.com/redcode-labs/RedNixOS/> | - Based on NixOS | Unmaintained | A NixOS build for cybersecurity enthusiasts. |
| [not-os](https://noteed.com/not-os/) | <https://github.com/noteed/not-os/> | - Based on NixOS | Unmaintained | An operating system builder for embedded systems. |
