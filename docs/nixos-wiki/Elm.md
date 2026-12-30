---
title: "Elm"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Elm"
license: "MIT"
updated: "2026-12-28"
revision: 36137
---

# Elm

[Elm](https://elm-lang.org/) is a programming language for building web application frontends.

It's popular among Nix developers, e.g. [the search.nixos.org frontend](https://github.com/NixOS/nixos-search) is built with Elm.

## For users and people packaging elm applications

See:

- the (at time of writing, very short) [elm section of the nixpkgs manual](https://nixos.org/manual/nixpkgs/stable/#sec-elm)
- [elm2nix](https://github.com/cachix/elm2nix)

## For developers of nixpkgs' elm infrastructure

The main problem to solve is dependency management. The elm compiler maintains a cache in `~/.elm` (overridable with the `ELM_HOME` env var) of the full package list (all package names and which versions they have) in `ELM-VERSION/packages/registry.dat` and also the source of each package in `ELM-VERSION/packages/OWNER/NAME/PKG-VERSION`. If `registry.dat` is missing or doesn't contain the packages that your project needs, a new one will be fetched from `package.elm-lang.org` (regardless of what package sources are in the cache).

Therefore, building elm dependencies without access to the internet means:

- providing cached copies of all the dependencies,
- providing a `registry.dat` containing those dependencies.

In order to meet these needs:

- nixpkgs contains a helper `elmPackages.fetchElmDeps`, which sets up this cache given a `registry.dat` and a map from each package name to its version and sha256 hash. These are provided by:
  - `elm2nix convert`, which reads your `elm.json` and writes a Nix expression that contains the map,
  - `elm2nix snapshot`, which writes `registry.dat` listing all those dependency versions.

The files written by `elm2nix` are committed alongside your package description. They should only change when your dependencies do.

### Alternative solutions that could be implemented

Duplicating the binary format used by the compiler is obviously sad. elm 0.19.3 changed the binary format of `registry.dat`, requiring [updates to elm2nix](https://github.com/cachix/elm2nix/issues/56).

From one perspective it's silly that the elm compiler even needs `registry.dat`. It only contains the package names and versions, and those are all already in the cache. During normal use the compiler would never have a package cached without having first found it in the registry, so it never matters that it still wants a registry even if the cache is already populated, but if we patched the compiler to not need the registry in that case, we could throw out `registry.dat` and `elm2nix snapshot` entirely.

If we don't go that route, we still wouldn't have to replicate the binary format if we could have the compiler write the package list for us. One idea would be to replace `package.elm-lang.org` as an upstream. The protocol between the package server and the compiler is just JSON, so supporting it would be simpler than supporting the binary protocol of `registry.dat`, and less likely to break, since the package server presumably also wants to support multiple versions of the compiler. Unfortunately, at time of writing, the compiler hardcodes `package.elm-lang.org` as its upstream. This raises further possibilities:

- Persuade the compiler upstream to accept a patch that allows the package server address to be overridden.
  - This has been raised upstream for other reasons, e.g. <https://github.com/elm/compiler/issues/2052>, <https://github.com/elm/compiler/issues/2178>, and less directly <https://github.com/elm/compiler/issues/1908>, <https://github.com/elm/compiler/issues/2160>.
- Use a patched compiler, or a smaller tool that reuses some compiler code directly (the compiler internals are not available as a library, so the smaller tool would likely still be built by patching the compiler source),
- MITM the unmodified compiler, so it still accesses `https://package.elm-lang.org`, but that request is redirected to a locally-running server with its own locally-trusted TLS certificate. elm supports using a proxy (<https://github.com/elm/compiler/issues/2034>, <https://github.com/elm/compiler/issues/1840>) so this should be pretty straightforward.
