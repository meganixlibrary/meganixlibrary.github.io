---
title: "Graphical"
source: "nixos-manual"
url: "https://nixos.org/manual/nixos/stable/#sec-profile-graphical"
license: "MIT"
---

# Graphical

Defines a NixOS configuration with the Plasma 6 desktop. It's used by the graphical installation CD.

It sets [`services.xserver.enable`](../../../nixos-options/services/xserver.md#servicesxserverenable), [`services.displayManager.sddm.enable`](../../../nixos-options/services/displayManager.md#servicesdisplaymanagersddmenable), [`services.desktopManager.plasma6.enable`](../../../nixos-options/services/desktopManager.md#servicesdesktopmanagerplasma6enable), and [`services.libinput.enable`](../../../nixos-options/services/libinput.md#serviceslibinputenable) to true. It also includes glxinfo and firefox in the system packages list.
