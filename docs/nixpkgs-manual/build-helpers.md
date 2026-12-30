---
title: "Build helpers"
source: "nixpkgs-manual"
url: "https://nixos.org/manual/nixpkgs/stable/#part-builders"
license: "MIT"
---

# Build helpers

A build helper is a function that produces derivations.

> **Warning:** This is not to be confused with the [`builder` argument of the Nix `derivation` primitive](https://nixos.org/manual/nix/unstable/language/derivations.html), which refers to the executable that produces the build result, or [remote builder](https://nixos.org/manual/nix/stable/advanced-topics/distributed-builds.html), which refers to a remote machine that could run such an executable.

Such a function is usually designed to abstract over a typical workflow for a given programming language or framework. This allows declaring a build recipe by setting a limited number of options relevant to the particular use case instead of using the `derivation` function directly.

[`stdenv.mkDerivation`](stdenv.md) is the most widely used build helper and serves as a basis for many others. In addition, it offers various options to customize parts of the builds.

There is no uniform interface for build helpers. [Trivial build helpers](build-helpers/trivial-build-helpers.md) and [fetchers](build-helpers/fetchers.md) have various input types for convenience. [Language- or framework-specific build helpers](languages-frameworks/index.md) usually follow the style of `stdenv.mkDerivation`, which accepts an attribute set or a fixed-point function taking an attribute set.

## Contents

- [Fixed-point arguments of build helpers](build-helpers/fixed-point-arguments.md)
- [Fetchers](build-helpers/fetchers.md)
- [Trivial build helpers](build-helpers/trivial-build-helpers.md)
- [Testers](build-helpers/testers.md)
- [Development Shell helpers](build-helpers/dev-shell-tools.md)
- [Special build helpers](build-helpers/special.md)
  - [buildEnv](build-helpers/special/buildenv.md)
  - [fakeNss](build-helpers/special/fakenss.md)
  - [buildFHSEnv](build-helpers/special/fhs-environments.md)
  - [pkgs.makeSetupHook](build-helpers/special/makesetuphook.md)
  - [pkgs.mkShell](build-helpers/special/mkshell.md)
  - [vmTools](build-helpers/special/vm-tools.md)
  - [pkgs.checkpointBuildTools](build-helpers/special/checkpoint-build.md)
  - [pkgs.mkProtonBinDerivation](build-helpers/special/mkprotonbinderivation.md)
- [Images](build-helpers/images.md)
  - [pkgs.appimageTools](build-helpers/images/appimagetools.md)
  - [pkgs.dockerTools](build-helpers/images/dockertools.md)
  - [pkgs.ociTools](build-helpers/images/ocitools.md)
  - [pkgs.portableService](build-helpers/images/portableservice.md)
  - [`<nixpkgs/nixos/lib/make-disk-image.nix>`](build-helpers/images/makediskimage.md)
  - [pkgs.mkBinaryCache](build-helpers/images/binarycache.md)
- [Hooks reference](hooks/index.md)
  - [Autoconf](hooks/autoconf.md)
  - [Automake](hooks/automake.md)
  - [autoPatchcilHook](hooks/autopatchcil.md)
  - [autoPatchelfHook](hooks/autopatchelf.md)
  - [`aws-c-common`](hooks/aws-c-common.md)
  - [bmake](hooks/bmake.md)
  - [breakpointHook](hooks/breakpoint.md)
  - [CERNLIB](hooks/cernlib.md)
  - [checkPhaseThreadLimitHook](hooks/check-phase-thread-limit-hook.md)
  - [cmake](hooks/cmake.md)
  - [desktop-file-utils](hooks/desktop-file-utils.md)
  - [desktoToDarwinBundle](hooks/desktop-to-darwin-bundle.md)
  - [gdk-pixbuf](hooks/gdk-pixbuf.md)
  - [GNOME platform](hooks/gnome.md)
  - [`guileImportsCheckHook`](hooks/guileImportsCheckHook.md)
  - [`haredo`](hooks/haredo.md)
  - [`installAgentSkills`](hooks/installAgentSkills.md)
  - [`installShellFiles`](hooks/installShellFiles.md)
  - [`installFonts`](hooks/installFonts.md)
  - [`juce.projucerHook`](hooks/juce.md)
  - [julec.hook](hooks/julec.md)
  - [`just`](hooks/just.md)
  - [libglycin](hooks/libglycin.md)
  - [libiconv, libintl](hooks/libiconv.md)
  - [libxml2](hooks/libxml2.md)
  - [`memcachedTestHook`](hooks/memcached-test-hook.md)
  - [Meson](hooks/meson.md)
  - [mpiCheckPhaseHook](hooks/mpi-check-hook.md)
  - [ninja](hooks/ninja.md)
  - [nodejsInstallExecutables](hooks/nodejs-install-executables.md)
  - [nodejsInstallManuals](hooks/nodejs-install-manuals.md)
  - [npmHooks.npmBuildHook](hooks/npm-build-hook.md)
  - [npmHooks.npmConfigHook](hooks/npm-config-hook.md)
  - [npmHooks.npmInstallHook](hooks/npm-install-hook.md)
  - [`patchRcPath` hooks](hooks/patch-rc-path-hooks.md)
  - [Perl](hooks/perl.md)
  - [pkg-config](hooks/pkg-config.md)
  - [`pkgConfigCheckHook`](hooks/pkgConfigCheckHook.md)
  - [`postgresqlTestHook`](hooks/postgresql-test-hook.md)
  - [Premake](hooks/premake.md)
  - [Python](hooks/python.md)
  - [`redisTestHook`](hooks/redis-test-hook.md)
  - [scons](hooks/scons.md)
  - [cargo-tauri.hook](hooks/tauri.md)
  - [teTeX / TeX Live](hooks/tetex-tex-live.md)
  - [udevCheckHook](hooks/udevCheckHook.md)
  - [unzip](hooks/unzip.md)
  - [validatePkgConfig](hooks/validatePkgConfig.md)
  - [versionCheckHook](hooks/versionCheckHook.md)
  - [wafHook](hooks/waf.md)
  - [writableTmpDirAsHomeHook](hooks/writable-tmpdir-as-home-hook.md)
  - [Zig](hooks/zig.md)
  - [xcbuildHook](hooks/xcbuild.md)
  - [`xfce4-dev-tools`](hooks/xfce4-dev-tools.md)
  - [`xtoolBuildHook`](hooks/xtool-build-hook.md)
