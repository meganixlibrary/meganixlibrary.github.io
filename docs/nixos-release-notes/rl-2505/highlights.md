---
title: "Release 25.05 (“Warbler”, 2025.05/23): Highlights"
source: "nixos-release-notes"
url: "https://nixos.org/manual/nixos/stable/release-notes.html#sec-release-25.05-highlights"
license: "MIT"
part_of: "rl-2505.md"
---

# Release 25.05 (“Warbler”, 2025.05/23): Highlights

Alongside many enhancements to NixOS modules and general system improvements, this release features the following highlights:

- NixOS now has initial support for the [**COSMIC DE**](https://system76.com/cosmic) which is currently at **Alpha 7**. COSMIC is a Rust-based Desktop Environment by System76, makers of Pop!\_OS. You can use COSMIC by enabling the greeter (login manager) with [`services.displayManager.cosmic-greeter.enable`](../../nixos-options/services/displayManager.md#servicesdisplaymanagercosmic-greeterenable), and the DE itself by enabling [`services.desktopManager.cosmic.enable`](../../nixos-options/services/desktopManager.md#servicesdesktopmanagercosmicenable). The support in NixOS/Nixpkgs is stable but still considered experimental because of the recent the addition. The COSMIC maintainers will be waiting for one more release of NixOS to determine if the experimental tag should be removed or not. Until then, please report any issues to the [COSMIC DE tracker in Nixpkgs](https://github.com/NixOS/nixpkgs/issues/259641) instead of upstream.

- `nixos-rebuild-ng`, a full rewrite of `nixos-rebuild` in Python, is available for testing. You can enable it by setting `system.rebuild.enableNg` in your configuration (this will replace the old `nixos-rebuild`), or by adding `nixos-rebuild-ng` to your `environment.systemPackages` (in this case, it will live side-by-side with `nixos-rebuild` as `nixos-rebuild-ng`). It is expected that the next major version of NixOS (25.11) will enable `system.rebuild.enableNg` by default.

- A `nixos-rebuild build-image` sub-command has been added. It allows users to build platform-specific (disk) images from their NixOS configurations. `nixos-rebuild build-image` works similar to the popular [nix-community/nixos-generators](https://github.com/nix-community/nixos-generators) project. See new [section on image building in the NixOS manual](../../nixos-manual/installation/building-images-via-nixos-rebuild-build-image.md). It is also available for `nixos-rebuild-ng`.

- `nixos-option` has been rewritten to a Nix expression called by a simple bash script. This lowers our maintenance threshold, makes eval errors less verbose, adds support for flake-based configurations, descending into `attrsOf` and `listOf` submodule options, and `--show-trace`.

- The global Mesa version can now be managed without a mass rebuild by setting [`hardware.graphics.package`](../../nixos-options/hardware/graphics.md#hardwaregraphicspackage).

- GNOME has been updated to version 48.

  - `decibels` music player is now installed by default. You can disable it using [`environment.gnome.excludePackages`](../../nixos-options/environment.md#environmentgnomeexcludepackages).
  - `gnome-shell-extensions` extension collection (which included GNOME Classic extensions, Apps Menu, and User Themes, among others) are no longer installed by default. You can install them again with `services.xserver.desktopManager.gnome.sessionPath`.
  - Option [`services.gnome.core-developer-tools.enable`](../../nixos-options/services/gnome.md#servicesgnomecore-developer-toolsenable) now also installs `sysprof` and `d-spy`.
  - Option `services.gnome.core-utilities.enable` has been renamed to [`services.gnome.core-apps.enable`](../../nixos-options/services/gnome.md#servicesgnomecore-appsenable).
  - `cantarell-fonts`, `source-code-pro` and `source-sans` fonts are no longer installed by default. They have been replaced by `adwaita-fonts`.

  Refer to the [GNOME release notes](https://release.gnome.org/48/) for more details.

- [channels.nixos.org](https://channels.nixos.org) now supports the Lockable HTTP Tarball Protocol. This allows using the channel `nixexprs.tar` as Nix Flake input, e.g.:

  ```
  inputs.nixpkgs.url = "https://channels.nixos.org/nixos-25.05/nixexprs.tar.xz";
  ```
