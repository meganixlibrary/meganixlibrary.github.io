---
title: "Headless"
source: "nixos-manual"
url: "https://nixos.org/manual/nixos/stable/#sec-profile-headless"
license: "MIT"
---

# Headless

Common configuration for headless machines (e.g., Amazon EC2 instances).

Disables serial consoles, [emergency mode](../../../nixos-options/systemd.md#systemdenableemergencymode), [grub splash images](../../../nixos-options/boot/loader/grub.md#bootloadergrubsplashimage) and configures the kernel to reboot automatically on panic.
