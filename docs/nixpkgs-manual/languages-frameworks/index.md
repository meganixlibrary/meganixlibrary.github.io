---
title: "Languages and frameworks"
source: "nixpkgs-manual"
url: "https://nixos.org/manual/nixpkgs/stable/#chap-language-support"
license: "MIT"
---

# Languages and frameworks

The [standard build environment](../stdenv/stdenv.md) makes it easy to build typical Autotools-based packages with very little code. Any other kind of package can be accommodated by overriding the appropriate phases of `stdenv`. However, there are specialised functions in Nixpkgs to easily build packages for other programming languages, such as Perl or Haskell. These are described in this chapter.

> **Tip:** New to packaging? Start with [Package your first application](../getting-started/first-package.md), then return here for the ecosystem you need.

Each supported language or software ecosystem has its own package set named `<language or ecosystem>Packages`, which can be explored in various ways:

- Search on [search.nixos.org](https://search.nixos.org/packages)

  For example, search for [`haskellPackages`](https://search.nixos.org/packages?query=haskellPackages) or [`rubyPackages`](https://search.nixos.org/packages?query=rubyPackages).

- Navigate attribute sets with [`nix repl`](https://nixos.org/manual/nix/stable/command-ref/new-cli/nix3-repl).

  This technique is generally useful to inspect Nix language data structures.

  **Example 6. Navigate Java compiler variants in `javaPackages` with `nix repl`**

  ```shell-session
  $ nix repl -f '<nixpkgs>' -I nixpkgs=channel:nixpkgs-unstable
  nix-repl> javaPackages.<tab>
  javaPackages.compiler               javaPackages.openjfx15              javaPackages.openjfx21              javaPackages.recurseForDerivations
  javaPackages.jogl_2_4_0             javaPackages.openjfx17              javaPackages.openjfx25
  javaPackages.mavenfod               javaPackages.openjfx19              javaPackages.override
  javaPackages.openjfx11              javaPackages.openjfx20              javaPackages.overrideDerivation
  ```

- List all derivations on the command line with [`nix-env --query`](https://nixos.org/manual/nix/stable/command-ref/nix-env/query).

  `nix-env` is the only convenient way to do that, as it will skip attributes that fail [assertions](https://nixos.org/manual/nix/stable/language/constructs#assertions), such as when a package is [marked as broken](../stdenv/meta.md#broken), rather than failing the entire evaluation.

  **Example 7. List all Python packages in Nixpkgs**

  The following command lists all [derivations names](https://nixos.org/manual/nix/stable/language/derivations#attr-name) with their attribute path from the latest Nixpkgs rolling release (`nixpkgs-unstable`).

  ```shell-session
  $ nix-env -qaP -f '<nixpkgs>' -A pythonPackages -I nixpkgs=channel:nixpkgs-unstable
  ```

  ```console
  pythonPackages.avahi                                                  avahi-0.8
  pythonPackages.boost                                                  boost-1.81.0
  pythonPackages.caffe                                                  caffe-1.0
  pythonPackages.caffeWithCuda                                          caffe-1.0
  pythonPackages.cbeams                                                 cbeams-1.0.3
  …
  ```

## Contents

- [Agda](agda.md)
- [Android](android.md)
- [BEAM Languages (Erlang, Elixir & LFE)](beam.md)
- [CHICKEN](chicken.md)
- [COSMIC](cosmic.md)
- [Crystal](crystal.md)
- [CUDA](cuda.md)
- [Cue (Cuelang)](cuelang.md)
- [Dart](dart.md)
- [Dhall](dhall.md)
- [D (Dlang)](dlang.md)
- [Dotnet](dotnet.md)
- [Emscripten](emscripten.md)
- [Factor](factor.md)
- [GNOME](gnome.md)
- [Go](go.md)
- [Gradle](gradle.md)
- [Hare](hare.md)
- [Haskell](haskell.md)
- [Hy](hy.md)
- [Idris](idris.md)
- [Idris2](idris2.md)
- [iOS](ios.md)
- [Java](java.md)
- [JavaScript](javascript.md)
- [Julia](julia.md)
- [Lean 4](lean4.md)
- [lisp-modules](lisp.md)
- [Lua](lua.md)
- [Maven](maven.md)
- [Nim](nim.md)
- [OCaml](ocaml.md)
- [Octave](octave.md)
- [Perl](perl.md)
- [PHP](php.md)
- [pkg-config](pkg-config.md)
- [Python](python.md)
- [Qt](qt.md)
- [R](r.md)
- [Rocq and rocq packages](rocq.md)
- [Ruby](ruby.md)
- [Rust](rust.md)
- [Scheme](scheme.md)
- [Swift](swift.md)
- [Tcl](tcl.md)
- [TeX Live](texlive.md)
- [Typst](typst.md)
- [Vim](vim.md)
- [Neovim](neovim.md)
