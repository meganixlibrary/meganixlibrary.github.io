---
title: "xtoolBuildHook"
source: "nixpkgs-manual"
url: "https://nixos.org/manual/nixpkgs/stable/#xtool-build-hook"
license: "MIT"
---

# `xtoolBuildHook`

Build iOS apps from SwiftPM packages with [xtool](https://xtool.sh). It links the Darwin SDK from `xtool.sdk` into the build environment, runs `xtool dev build`, and copies the resulting `.app` (or `.ipa`) into `$out`.

The hook only works on Linux. The SDK needs Xcode, which must be added to the Nix store manually.

The hook provides Swift, so only `swiftpm` needs to be added. List `xtoolBuildHook` before `swiftpm` in `nativeBuildInputs`, since the SwiftPM hook would otherwise set the build and install phases.

## Example

**Example 99. Building an iOS app with `xtoolBuildHook`**

```nix
{
  stdenv,
  fetchFromGitHub,
  fetchSwiftPMDeps,
  swiftpm,
  xtoolBuildHook,
}:

stdenv.mkDerivation (finalAttrs: {
  pname = "some-ios-app";
  version = "1.0";

  src = fetchFromGitHub {
    owner = "JohnSwift";
    repo = "SomeApp";
    tag = finalAttrs.version;
    hash = "...";
  };

  swiftpmDeps = fetchSwiftPMDeps {
    inherit (finalAttrs) pname version src;
    hash = "...";
  };

  nativeBuildInputs = [
    xtoolBuildHook
    swiftpm
  ];
})
```

## Variables controlling `xtoolBuildHook`

### `xtoolBuildFlags`

Extra arguments to `xtool dev build`, such as `--triple arm64-apple-ios-simulator` or `--ipa`.

### `xtoolBuildConfig`

The build configuration, `release` by default.

### `dontUseXtoolBuild`

Don't use the hook's build phase.

### `dontUseXtoolInstall`

Don't use the hook's install phase.
