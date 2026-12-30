---
title: "Packages/sc-controller"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Packages/sc-controller"
license: "MIT"
updated: "2024-04-04"
revision: 11583
---

# Packages/sc-controller

> **This article or section is outdated.** The information in this page is incomplete and outdated.

Open-Source Graphical Configurator for The Steam Controller.

## Known Issues

### LIBUSB_ERROR_ACCESS \[-3\]

This happens when .. FIXME .. and can be solved through declaring **hardware.steam-hardware.enable** in your NixOS configuration.nix

## References

1\. nixpkgs issue on LIBUSB_ERROR_ACCESS -- <https://github.com/NixOS/nixpkgs/issues/142473#issuecomment-948676544>
