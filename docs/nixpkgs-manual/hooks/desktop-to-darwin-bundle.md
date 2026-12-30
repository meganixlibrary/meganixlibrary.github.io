---
title: "desktoToDarwinBundle"
source: "nixpkgs-manual"
url: "https://nixos.org/manual/nixpkgs/stable/#desktop-to-darwin-bundle"
license: "MIT"
---

# desktoToDarwinBundle

This hook takes freedesktop `*.desktop` files, and converts them to equivalent Darwin `*.app` bundles.

This hook runs in the `fixup` phase of the stdenv build process.

There are no variables to control or disable this hook.

## Examples

**Example 97. Using `desktopToDarwinBundle`**

```nix
{
  stdenv,
  emptyDirectory,
  copyDesktopItems,
  desktopToDarwinBundle,
  sqlite,
}:
stdenv.mkDerivation (finalAttrs: {
  pname = "some-cross-platform-project";
  version = "1.0";

  src = emptyDirectory;

  nativeBuildInputs = [
    # Registers hook for copying freedesktop icons
    copyDesktopItems
    # Register this hook converting freedesktop files to Darwin bundles
    desktopToDarwinBundle
  ];

  buildInputs = [
    sqlite
  ];

  buildFlags = [
    "production"
  ];

  desktopItems = [
    # Copy the included desktop file from the source
    "assets/crossPlat.desktop"
  ];

  postInstall = ''
    install -Dm444 assets/crossPlat.svg "$out/share/icons/hicolor/scalable/apps/crossPlat.svg"
  '';

  meta = {
    mainProgram = "crossPlat";
    description = "runs on Darwin and Linux";
  };
})
```
