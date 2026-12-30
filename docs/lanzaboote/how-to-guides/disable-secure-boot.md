---
title: "Disable Secure Boot"
source: "lanzaboote"
url: "https://nix-community.github.io/lanzaboote/how-to-guides/disable-secure-boot.html"
license: "GPL-3.0-only"
---

# Disable Secure Boot

When you want to permanently get back to a system without the Secure
Boot stack, **first** disable Secure Boot in your firmware
settings. Then you can disable the Lanzaboote related settings in the
NixOS configuration and rebuild.

You may need to clean up the `EFI/Linux` directory in the ESP manually
to get rid of stale boot entries. **Please back up your ESP before you
delete any files** in case something goes wrong.
