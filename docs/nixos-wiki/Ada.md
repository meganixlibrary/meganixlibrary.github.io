---
title: "Ada"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Ada"
license: "MIT"
updated: "2026-07-16"
revision: 33619
categories: ["Languages"]
---

# Ada

[Ada](https://ada-lang.io/) is a programming language.

## Building programs

### GNAT

The GNAT Ada toolchain is fully packaged in [Nixpkgs](Nixpkgs.md) and can be used to build software. It has a bit less convenience than typical [C](C.md)/[C++](C.md) toolchains due to its small user base. A simple Ada program using GPR can be built as follows:

```nix
{ stdenv, gnat, gprbuild, glibc }:

stdenv.mkDerivation {
  pname = "an-ada-program";
  version = "1.2.3";

  src = ...;

  nativeBuildInputs = [
    gprbuild
    gnat
  ];

  dontConfigure = true;

  buildPhase = ''
    runHook preBuild

    gprbuild

    runHook postBuild
  '';

  installPhase = ''
    runHook preInstall

    mkdir -p $out/bin

    # Only install what we need to run the binary.
    gprinstall --prefix=$out hello.gpr \
      --no-project \
      --no-manifest \
      --mode=usage

    runHook postInstall
  '';
}
```

#### Building static binaries

If you try to build static binaries, you need to add the static version of libc manually. For this, add `glibc` to the derivation parameters (at the top) and add the following to the derivation itself.

```nix
buildInputs = [
  glibc.static
];
```

There is an example on [GitHub](https://github.com/blitz/adahello).
