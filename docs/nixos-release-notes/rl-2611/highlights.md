---
title: "Release 26.11 (\"Zokor\", 2026.12/03): Highlights"
source: "nixos-release-notes"
url: "https://nixos.org/manual/nixos/stable/release-notes.html#sec-release-26.11-highlights"
license: "MIT"
part_of: "rl-2611.md"
---

# Release 26.11 ("Zokor", 2026.12/03): Highlights

- The default PostgreSQL version for new NixOS installations (i.e. with `system.stateVersion >= 26.11`) is v18.

- The `nixexprs.tar.xz` tarball will be discontinued together with Nixpkgs 27.05 after 2027-12-31. Migrate to the `nixexprs.tar.zst` tarball instead.

  This affects for example users who pull Nixpkgs as a flake input from https://channels.nixos.org:

  ```diff
  -nixpkgs.url = "https://channels.nixos.org/nixos-26.05/nixexprs.tar.xz";
  +nixpkgs.url = "https://channels.nixos.org/nixos-26.05/nixexprs.tar.zst";
  ```

  (Note: It is recommended to use these channel tarballs instead of `github:NixOS/nixpkgs` inputs in cases where specific revisions do not need to be pinned. Benefits include smaller download sizes and IPv6 support.)

- Nix was updated to 2.35, which brings a lot of improvements and fixes. See the release notes for [2.35](https://nix.dev/manual/nix/latest/release-notes/rl-2.35).

- GNOME has been updated to version 51. Refer to the [GNOME release notes](https://release.gnome.org/51/) for more details.

- `sing-box` now supports NaïveProxy outbounds.
