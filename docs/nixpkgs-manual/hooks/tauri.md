---
title: "cargo-tauri.hook"
source: "nixpkgs-manual"
url: "https://nixos.org/manual/nixpkgs/stable/#tauri-hook"
license: "MIT"
---

# cargo-tauri.hook

[Tauri](https://tauri.app/) is a framework for building smaller, faster, and more secure desktop applications with a web frontend.

In Nixpkgs, `cargo-tauri.hook` overrides the default build and install phases.

## Example code snippet

```nix
{
  lib,
  stdenv,
  rustPlatform,
  fetchNpmDeps,
  cargo-tauri,
  glib-networking,
  nodejs,
  npmHooks,
  openssl,
  pkg-config,
  webkitgtk_4_1,
  wrapGAppsHook4,
}:

rustPlatform.buildRustPackage (finalAttrs: {
  # ...

  cargoHash = "...";

  # Assuming our app's frontend uses `npm` as a package manager
  npmDeps = fetchNpmDeps {
    name = "${finalAttrs.pname}-${finalAttrs.version}-npm-deps";
    inherit (finalAttrs) src;
    hash = "...";
  };

  nativeBuildInputs = [
    # Pull in our main hook
    cargo-tauri.hook

    # Setup npm
    nodejs
    npmHooks.npmConfigHook

    # Make sure we can find our libraries
    pkg-config
  ]
  ++ lib.optionals stdenv.hostPlatform.isLinux [ wrapGAppsHook4 ];

  buildInputs = lib.optionals stdenv.hostPlatform.isLinux [
    glib-networking # Most Tauri apps need networking
    openssl
    webkitgtk_4_1
  ];

  # Set our Tauri source directory
  cargoRoot = "src-tauri";
  # And make sure we build there too
  buildAndTestSubdir = finalAttrs.cargoRoot;

  # ...
})
```

## Variables controlling cargo-tauri

### Tauri Exclusive Variables

#### `tauriBuildFlags`

Controls the flags passed to `cargo tauri build`.

#### `tauriBundleType`

The [bundle type](https://tauri.app/reference/javascript/api/namespaceapp/#bundletype) to build.

#### `dontTauriBuild`

Disables using `tauriBuildHook`.

#### `dontTauriFixup`

Disables the `tauriFixupHook` pre fixup phase.

#### `dontTauriInstall`

Disables using `tauriInstallPostBuildHook` and `tauriInstallHook`.

### Honored Variables

Along with those found in [the section called “`buildRustPackage`: Compiling Rust applications with Cargo”](../languages-frameworks/rust.md#buildrustpackage-compiling-rust-applications-with-cargo), the following variables used by `cargoBuildHook` and `cargoInstallHook` are honored by the cargo-tauri setup hook.

- `buildAndTestSubdir`
- `cargoBuildType`
- `cargoBuildNoDefaultFeatures`
- `cargoBuildFeatures`
