---
title: "The Standard Environment: Phases"
source: "nixpkgs-manual"
url: "https://nixos.org/manual/nixpkgs/stable/#sec-stdenv-phases"
license: "MIT"
part_of: "stdenv/stdenv.md"
---

# The Standard Environment: Phases

`stdenv.mkDerivation` sets the Nix [derivation](https://nixos.org/manual/nix/stable/expressions/derivations.html#derivations)'s builder to a script that loads the stdenv `setup.sh` bash library and calls `genericBuild`. Most packaging functions rely on this default builder.

This generic command either invokes a script at *buildCommandPath*, or a *buildCommand*, or a number of *phases*. Package builds are split into phases to make it easier to override specific parts of the build (e.g., unpacking the sources or installing the binaries).

Each phase can be overridden in its entirety either by setting the environment variable `namePhase` to a string containing some shell commands to be executed, or by redefining the shell function `namePhase`. The former is convenient to override a phase from the derivation, while the latter is convenient from a build script. However, typically one only wants to *add* some commands to a phase, e.g. by defining `postInstall` or `preFixup`, as skipping some of the default actions may have unexpected consequences. The default script for each phase is defined in the file `pkgs/stdenv/generic/setup.sh`.

When overriding a phase, for example `installPhase`, it is important to start with `runHook preInstall` and end it with `runHook postInstall`, otherwise `preInstall` and `postInstall` will not be run. Even if you don't use them directly, it is good practice to do so anyways for downstream users who would want to add a `postInstall` by overriding your derivation.

While inside an interactive `nix-shell`, if you wanted to run all phases in the order they would be run in an actual build, you can invoke `genericBuild` yourself.

## Controlling phases

There are a number of variables that control what phases are executed and in what order:

### Variables affecting phase control

#### `phases`

Specifies the phases. You can change the order in which phases are executed, or add new phases, by setting this variable. If it’s not set, the default value is used, which is `$prePhases unpackPhase patchPhase $preConfigurePhases configurePhase $preBuildPhases buildPhase checkPhase $preInstallPhases installPhase fixupPhase installCheckPhase $preDistPhases distPhase $postPhases`.

The elements of `phases` must not contain spaces. If `phases` is specified as a Nix Language attribute, it should be specified as lists instead of strings. The same rules apply to the `*Phases` variables.

It is discouraged to set this variable, as it is easy to miss some important functionality hidden in some of the less obvious phases (like `fixupPhase` which patches the shebang of scripts). Usually, if you just want to add a few phases, it’s more convenient to set one of the `*Phases` variables below.

#### `prePhases`

Additional phases executed before any of the default phases.

#### `preConfigurePhases`

Additional phases executed just before the configure phase.

#### `preBuildPhases`

Additional phases executed just before the build phase.

#### `preInstallPhases`

Additional phases executed just before the install phase.

#### `preFixupPhases`

Additional phases executed just before the fixup phase.

#### `preDistPhases`

Additional phases executed just before the distribution phase.

#### `postPhases`

Additional phases executed after any of the default phases.

## The unpack phase

The unpack phase is responsible for unpacking the source code of the package. The default implementation of `unpackPhase` unpacks the source files listed in the `src` environment variable to the current directory. It supports the following files by default:

### Tar files

These can optionally be compressed using `gzip` (`.tar.gz`, `.tgz` or `.tar.Z`), `bzip2` (`.tar.bz2`, `.tbz2` or `.tbz`) or `xz` (`.tar.xz`, `.tar.lzma` or `.txz`).

### Zip files

Zip files are unpacked using `unzip`. However, `unzip` is not in the standard environment, so you should add it to `nativeBuildInputs` yourself.

### Directories in the Nix store

These are copied to the current directory. The hash part of the file name is stripped, e.g. `/nix/store/1wydxgby13cz...-my-sources` would be copied to `my-sources`.

Additional file types can be supported by setting the `unpackCmd` variable (see below).

### Variables controlling the unpack phase

#### `srcs` / `src`

The list of source files or directories to be unpacked or copied. One of these must be set. Note that if you use `srcs`, you should also set `sourceRoot` or `setSourceRoot`.

These should ideally actually be sources and licensed under a FLOSS license. If you have to use a binary upstream release or package non-free software, make sure you correctly mark your derivation as such in the [`sourceProvenance`](../meta.md#sourceprovenance) and [`license`](../meta.md#licenses) fields of the [`meta`](../meta.md) section.

#### `sourceRoot`

After unpacking all of `src` and `srcs`, if neither of `sourceRoot` and `setSourceRoot` are set, `unpackPhase` of the generic builder checks that the unpacking produced a single directory and moves the current working directory into it.

If `unpackPhase` produces multiple source directories, you should set `sourceRoot` to the name of the intended directory. You can also set `sourceRoot = ".";` if you want to control it yourself in a later phase.

For example, if you want your build to start in a sub-directory inside your sources, and you are using `fetchzip`-derived `src` (like `fetchFromGitHub` or similar), you need to set `sourceRoot = "${src.name}/my-sub-directory"`.

#### `setSourceRoot`

Alternatively to setting `sourceRoot`, you can set `setSourceRoot` to a shell command to be evaluated by the unpack phase after the sources have been unpacked. This command must set `sourceRoot`.

For example, if you are using `fetchurl` on an archive file that gets unpacked into a single directory the name of which changes between package versions, and you want your build to start in its sub-directory, you need to set `setSourceRoot = "sourceRoot=$(echo */my-sub-directory)";`, or in the case of multiple sources, you could use something more specific, like `setSourceRoot = "sourceRoot=$(echo ${pname}-*/my-sub-directory)";`.

#### `preUnpack`

Hook executed at the start of the unpack phase.

#### `postUnpack`

Hook executed at the end of the unpack phase.

#### `dontUnpack`

Set to true to skip the unpack phase.

#### `dontMakeSourcesWritable`

If set to `1`, the unpacked sources are *not* made writable. By default, they are made writable to prevent problems with read-only sources. For example, copied store directories would be read-only without this.

#### `unpackCmd`

The unpack phase evaluates the string `$unpackCmd` for any unrecognised file. The path to the current source file is contained in the `curSrc` variable.

## The patch phase

The patch phase applies the list of patches defined in the `patches` variable.

### Variables controlling the patch phase

#### `dontPatch`

Set to true to skip the patch phase.

#### `patches`

The list of patches. They must be in the format accepted by the `patch` command, and may optionally be compressed using `gzip` (`.gz`), `bzip2` (`.bz2`) or `xz` (`.xz`).

#### `patchFlags`

Flags to be passed to `patch`. If not set, the argument `-p1` is used, which causes the leading directory component to be stripped from the file names in each patch.

#### `prePatch`

Hook executed at the start of the patch phase.

#### `postPatch`

Hook executed at the end of the patch phase.

## The configure phase

The configure phase prepares the source tree for building. The default `configurePhase` runs `./configure` (typically an Autoconf-generated script) if it exists.

### Variables controlling the configure phase

#### `configureScript`

The name of the configure script. It defaults to `./configure` if it exists; otherwise, the configure phase is skipped. This can actually be a command (like `perl ./Configure.pl`).

#### `configureFlags`

A list of strings passed as additional arguments to the configure script.

#### `dontConfigure`

Set to true to skip the configure phase.

#### `configureFlagsArray`

A shell array containing additional arguments passed to the configure script. You must use this instead of `configureFlags` if the arguments contain spaces.

#### `dontAddPrefix`

By default, `./configure` is passed the concatenation of [`prefixKey`](phases.md#prefixkey) and [`prefix`](phases.md#prefix) on the command line. Disable this by setting `dontAddPrefix` to `true`.

#### `prefix`

The prefix under which the package must be installed, passed via the `--prefix` option to the configure script. It defaults to `$out`.

#### `prefixKey`

The key to use when specifying the installation [`prefix`](phases.md#prefix). By default, this is set to `--prefix=` as that is used by the majority of packages. Other packages may need `--prefix ` (with a trailing space) or `PREFIX=`.

#### `dontAddStaticConfigureFlags`

By default, when building statically, `stdenv` will try to add build system appropriate configure flags to try to enable static builds.

If this is undesirable, set this variable to true.

#### `dontAddDisableDepTrack`

By default, the flag `--disable-dependency-tracking` is added to the configure flags to speed up Automake-based builds. If this is undesirable, set this variable to true.

#### `dontFixLibtool`

By default, the configure phase applies some special hackery to all files called `ltmain.sh` before running the configure script to improve the purity of Libtool-based packages [^4] . If this is undesirable, set this variable to true.

[^4]: It clears the `sys_lib_*search_path` variables in the Libtool script to prevent Libtool from using libraries in `/usr/lib` and such.

#### `dontDisableStatic`

By default, when the configure script has `--enable-static`, the option `--disable-static` is added to the configure flags.

If this is undesirable, set this variable to true. It is automatically set to true when building statically, for example through `pkgsStatic`.

#### `configurePlatforms`

By default, when cross compiling, the configure script has `--build=...` and `--host=...` passed. Packages can instead pass `[ "build" "host" "target" ]` or a subset to control exactly which platform flags are passed. Compilers and other tools can use this to also pass the target platform. [^5]

[^5]: Eventually these will be passed building natively as well, to improve determinism: build-time guessing, as is done today, is a risk of impurity.

#### `preConfigure`

Hook executed at the start of the configure phase.

#### `postConfigure`

Hook executed at the end of the configure phase.

## The build phase

The build phase is responsible for actually building the package (e.g. compiling it). The default `buildPhase` calls `make` if a file named `Makefile`, `makefile` or `GNUmakefile` exists in the current directory (or the `makefile` is explicitly set); otherwise it does nothing.

### Variables controlling the build phase

#### `dontBuild`

Set to true to skip the build phase.

#### `makefile`

The file name of the Makefile.

#### `makeFlags`

A list of strings passed as additional flags to `make`. These flags are also used by the default install and check phase. For setting make flags specific to the build phase, use `buildFlags` (see below).

```nix
{ makeFlags = [ "PREFIX=$(out)" ]; }
```

> **Note:** The flags are quoted in bash, but environment variables can be specified by using the make syntax.

#### `makeFlagsArray`

A shell array containing additional arguments passed to `make`. You must use this instead of `makeFlags` if the arguments contain spaces, e.g.

```nix
{
  preBuild = ''
    makeFlagsArray+=(CFLAGS="-O0 -g" LDFLAGS="-lfoo -lbar")
  '';
}
```

Note that shell arrays cannot be passed through environment variables, so you cannot set `makeFlagsArray` in a derivation attribute (because those are passed through environment variables): you have to define them in shell code.

#### `buildFlags` / `buildFlagsArray`

A list of strings passed as additional flags to `make`. Like `makeFlags` and `makeFlagsArray`, but only used by the build phase. Any build targets should be specified as part of the `buildFlags`.

#### `preBuild`

Hook executed at the start of the build phase.

#### `postBuild`

Hook executed at the end of the build phase.

You can set flags for `make` through the `makeFlags` variable.

Before and after running `make`, the hooks `preBuild` and `postBuild` are called, respectively.

## The check phase

The check phase checks whether the package was built correctly by running its test suite. The default `checkPhase` calls `make $checkTarget`, but only if the [`doCheck` variable](phases.md#docheck) is enabled.

It is highly recommended, for packages' sources that are not distributed with any tests, to at least use [`versionCheckHook`](../../hooks/versionCheckHook.md) to test that the resulting executable is basically functional.

### Variables controlling the check phase

#### `doCheck`

Controls whether the check phase is executed. By default it is skipped, but if `doCheck` is set to true, the check phase is usually executed. Thus you should set

```nix
{ doCheck = true; }
```

in the derivation to enable checks. The exception is cross compilation. Cross compiled builds never run tests, no matter how `doCheck` is set, as the newly-built program won’t run on the platform used to build it.

#### `makeFlags` / `makeFlagsArray` / `makefile`

See the [build phase](phases.md#makeflags) for details.

#### `checkTarget`

The `make` target that runs the tests. If unset, use `check` if it exists, otherwise `test`; if neither is found, do nothing.

#### `checkFlags` / `checkFlagsArray`

A list of strings passed as additional flags to `make`. Like `makeFlags` and `makeFlagsArray`, but only used by the check phase. Unlike with `buildFlags`, the `checkTarget` is automatically added to the `make` invocation in addition to any `checkFlags` specified.

#### `checkInputs`

A list of host dependencies used by the phase, usually libraries linked into executables built during tests. This gets included in `buildInputs` when `doCheck` is set.

#### `nativeCheckInputs`

A list of native dependencies used by the phase, notably tools needed on `$PATH`. This gets included in `nativeBuildInputs` when `doCheck` is set.

#### `preCheck`

Hook executed at the start of the check phase.

#### `postCheck`

Hook executed at the end of the check phase.

## The install phase

The install phase is responsible for installing the package in the Nix store under `out`. The default `installPhase` creates the directory `$out` and calls `make install`.

### Variables controlling the install phase

#### `dontInstall`

Set to true to skip the install phase.

#### `makeFlags` / `makeFlagsArray` / `makefile`

See the [build phase](phases.md#makeflags) for details.

#### `installTargets`

The make targets that perform the installation. Defaults to `install`. Example:

```nix
{ installTargets = "install-bin install-doc"; }
```

#### `installFlags` / `installFlagsArray`

A list of strings passed as additional flags to `make`. Like `makeFlags` and `makeFlagsArray`, but only used by the install phase. Unlike with `buildFlags`, the `installTargets` are automatically added to the `make` invocation in addition to any `installFlags` specified.

#### `preInstall`

Hook executed at the start of the install phase.

#### `postInstall`

Hook executed at the end of the install phase.

## The fixup phase

The fixup phase performs (Nix-specific) post-processing actions on the files installed under `$out` by the install phase. The default `fixupPhase` does the following:

- It moves the `man/`, `doc/` and `info/` subdirectories of `$out` to `share/`.
- It strips libraries and executables of debug information.
- On Linux, it applies the `patchelf` command to ELF executables and libraries to remove unused directories from the `RPATH` to prevent unnecessary runtime dependencies.
- It rewrites the interpreter paths of shell scripts to paths found in `PATH`. E.g., `/usr/bin/perl` will be rewritten to `/nix/store/some-perl/bin/perl` found in `PATH`. See [the section called “`patch-shebangs.sh`”](package-setup-hooks.md#patch-shebangssh) for details.

### Variables controlling the fixup phase

#### `dontFixup`

Set to true to skip the fixup phase.

#### `dontStrip`

If set, libraries and executables are not stripped. By default, they are.

#### `dontStripHost`

Like `dontStrip`, but only affects the `strip` command targeting the package’s host platform. Useful when supporting cross compilation, but otherwise feel free to ignore.

#### `dontStripTarget`

Like `dontStrip`, but only affects the `strip` command targeting the packages’ target platform. Useful when supporting cross compilation, but otherwise feel free to ignore.

#### `dontMoveSbin`

If set, files in `$out/sbin` are not moved to `$out/bin`. By default, they are.

#### `stripAllList`

List of directories to search for libraries and executables from which *all* symbols should be stripped. By default, it’s empty. Stripping all symbols is risky, since it may remove not just debug symbols but also ELF information necessary for normal execution.

#### `stripAllListTarget`

Like `stripAllList`, but only applies to packages’ target platform. By default, it’s empty. Useful when supporting cross compilation.

#### `stripAllFlags`

Flags passed to the `strip` command applied to the files in the directories listed in `stripAllList`. Defaults to `-s -p` (i.e. `--strip-all --preserve-dates`).

#### `stripDebugList`

List of directories to search for libraries and executables from which only debugging-related symbols should be stripped. It defaults to `lib lib32 lib64 libexec bin sbin`.

#### `stripDebugListTarget`

Like `stripDebugList`, but only applies to packages’ target platform. By default, it’s empty. Useful when supporting cross compilation.

#### `stripDebugFlags`

Flags passed to the `strip` command applied to the files in the directories listed in `stripDebugList`. Defaults to `-S -p` (i.e. `--strip-debug --preserve-dates`).

#### `stripExclude`

A list of filenames or path patterns to avoid stripping. A file is excluded if its name *or* path (from the derivation root) matches.

This example prevents all `*.rlib` files from being stripped:

```nix
stdenv.mkDerivation {
  # ...
  stripExclude = [ "*.rlib" ];
}
```

This example prevents files within certain paths from being stripped:

```nix
stdenv.mkDerivation {
  # ...
  stripExclude = [ "lib/modules/*/build/*" ];
}
```

#### `dontPatchELF`

If set, the `patchelf` command is not used to remove unnecessary `RPATH` entries. Only applies to Linux.

#### `dontPatchShebangs`

If set, scripts starting with `#!` do not have their interpreter paths rewritten to paths in the Nix store. See [the section called “`patch-shebangs.sh`”](package-setup-hooks.md#patch-shebangssh) on how patching shebangs works.

#### `dontPruneLibtoolFiles`

If set, libtool `.la` files associated with shared libraries won’t have their `dependency_libs` field cleared.

#### `forceShare`

The list of directories that must be moved from `$out` to `$out/share`. Defaults to `man doc info`.

#### `setupHook`

A package can export a [setup hook](package-setup-hooks.md) by setting this variable. The setup hook, if defined, is copied to `$out/nix-support/setup-hook`. Environment variables are then substituted in it using `substituteAll`.

#### `preFixup`

Hook executed at the start of the fixup phase.

#### `postFixup`

Hook executed at the end of the fixup phase.

#### `separateDebugInfo`

If set to `true`, the standard environment will enable debug information in C/C++ builds. After installation, the debug information will be separated from the executables and stored in the output named `debug`. (This output is enabled automatically; you don’t need to set the `outputs` attribute explicitly.) To be precise, the debug information is stored in `debug/lib/debug/.build-id/XX/YYYY…`, where \<XXYYYY…> is the \<build ID> of the binary — a SHA-1 hash of the contents of the binary. Debuggers like GDB use the build ID to look up the separated debug information.

**Example 4. Enable debug symbols for use with GDB**

To make GDB find debug information for the `socat` package and its dependencies, you can use the following `shell.nix`:

```nix
{
  pkgs ? import <nixpkgs> {
    config = { };
    overlays = [
      (final: prev: {
        ncurses = prev.ncurses.overrideAttrs { separateDebugInfo = true; };
        readline = prev.readline.overrideAttrs { separateDebugInfo = true; };
      })
    ];
  },
}:
pkgs.mkShell {
  NIX_DEBUG_INFO_DIRS = pkgs.lib.makeSearchPathOutput "debug" "lib/debug" [
    pkgs.glibc
    pkgs.ncurses
    pkgs.openssl
    pkgs.readline
  ];

  packages = [
    pkgs.gdb
    pkgs.socat
  ];

  shellHook = ''
    gdb socat
  '';
}
```

This setup works as follows:

- Add [`overlays`](../../using/overlays.md) to the package set, since debug symbols are disabled for `ncurses` and `readline` by default.
- Set the environment variable `NIX_DEBUG_INFO_DIRS` in the shell. Nixpkgs patches `gdb` to use this variable for looking up debug symbols. [`lib.makeSearchPathOutput`](../../../nixpkgs-lib/lib.strings.md#libstringsmakesearchpathoutput) constructs a colon-separated search path, pointing to the directories containing the debug symbols of the listed packages.
- Run `gdb` on the `socat` binary on shell startup in the [`shellHook`](../../build-helpers/special/mkshell.md).

## The installCheck phase

The installCheck phase checks whether the package was installed correctly by running its test suite against the installed directories. The default `installCheck` calls `make installcheck`.

It is often better to add tests that are not part of the source distribution to `passthru.tests` (see [the section called “`passthru.tests`”](../passthru.md#passthrutests)). This avoids adding overhead to every build and enables us to run them independently.

### Variables controlling the installCheck phase

#### `doInstallCheck`

Controls whether the installCheck phase is executed. By default it is skipped, but if `doInstallCheck` is set to true, the installCheck phase is usually executed. Thus you should set

```nix
{ doInstallCheck = true; }
```

in the derivation to enable install checks. The exception is cross compilation. Cross compiled builds never run tests, no matter how `doInstallCheck` is set, as the newly-built program won’t run on the platform used to build it.

#### `installCheckTarget`

The make target that runs the install tests. Defaults to `installcheck`.

#### `installCheckFlags` / `installCheckFlagsArray`

A list of strings passed as additional flags to `make`. Like `makeFlags` and `makeFlagsArray`, but only used by the installCheck phase.

#### `installCheckInputs`

A list of host dependencies used by the phase, usually libraries linked into executables built during tests. This gets included in `buildInputs` when `doInstallCheck` is set.

#### `nativeInstallCheckInputs`

A list of native dependencies used by the phase, notably tools needed on `$PATH`. This gets included in `nativeBuildInputs` when `doInstallCheck` is set.

#### `preInstallCheck`

Hook executed at the start of the installCheck phase.

#### `postInstallCheck`

Hook executed at the end of the installCheck phase.

## The distribution phase

The distribution phase is intended to produce a source distribution of the package. The default `distPhase` first calls `make dist`, then it copies the resulting source tarballs to `$out/tarballs/`. This phase is only executed if the attribute `doDist` is set.

### Variables controlling the distribution phase

#### `doDist`

If set, the distribution phase is executed.

#### `distTarget`

The make target that produces the distribution. Defaults to `dist`.

#### `distFlags` / `distFlagsArray`

Additional flags passed to `make`.

#### `tarballs`

The names of the source distribution files to be copied to `$out/tarballs/`. It can contain shell wildcards. The default is `*.tar.gz`.

#### `dontCopyDist`

If set, no files are copied to `$out/tarballs/`.

#### `preDist`

Hook executed at the start of the distribution phase.

#### `postDist`

Hook executed at the end of the distribution phase.
