---
title: "nix.conf: Available settings: system-features"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/conf-file.html#conf-system-features"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > nix.conf"
part_of: "command-ref/conf-file/available-settings.md"
---

# nix.conf: Available settings: system-features

A set of system “features” supported by this machine.

This complements the [`system`](system.md) and [`extra-platforms`](extra-platforms.md) configuration options and the corresponding [`system`](../../../language/derivations.md#system-string) attribute on derivations.

A derivation can require system features in the [`requiredSystemFeatures` attribute](../../../language/advanced-attributes.md#requiredsystemfeatures), and the machine to build the derivation must have them.

System features are user-defined, but Nix sets the following defaults:

- `apple-virt`

  Included on Darwin if virtualization is available.

- `kvm`

  Included on Linux if `/dev/kvm` is accessible.

- `nixos-test`, `benchmark`, `big-parallel`

  These historical pseudo-features are always enabled for backwards compatibility, as they are used in Nixpkgs to route Hydra builds to specific machines.

- `ca-derivations`

  Included by default if the [`ca-derivations` experimental feature](../../../development/experimental-features.md#ca-derivations) is enabled.

  This system feature is implicitly required by derivations with the [`__contentAddressed` attribute](../../../language/advanced-attributes.md#__contentaddressed).

- `recursive-nix`

  Included by default if the [`recursive-nix` experimental feature](../../../development/experimental-features.md#recursive-nix) is enabled.

- `uid-range`

  On Linux, Nix can run builds in a user namespace where they run as root (UID 0) and have 65,536 UIDs available. This is primarily useful for running containers such as `systemd-nspawn` inside a Nix build. For an example, see [`tests/systemd-nspawn/nix`](https://github.com/NixOS/nix/blob/67bcb99700a0da1395fa063d7c6586740b304598/tests/systemd-nspawn.nix).

  Included by default on Linux if the [`auto-allocate-uids`](auto-allocate-uids.md) setting is enabled.

**Default:** *machine-specific*
