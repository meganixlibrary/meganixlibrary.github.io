---
title: "Terms and Definitions in Nix Project"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Terms_and_Definitions_in_Nix_Project"
license: "MIT"
updated: "2026-07-19"
revision: 33803
categories: ["Nix"]
aliases: ["Generation", "Nix Generation"]
---

# Terms and Definitions in Nix Project

If you come across a term or word you don't know, add it here.

| Term | Context | Meaning | Related Links |
|---|---|---|---|
| [User Environment](User_Environment.md) | Nix | A set of "active" applications. These applications usually exist in the Nix store. A single Nix user may have multiple *user environments*. *Profiles* and *generations* are closely related. | [Nix Manual - Basic Package Management chapter](https://nixos.org/manual/nix/stable/#ch-basic-package-mgmt)<br>[Nix Manual - Profiles chapter](https://nixos.org/manual/nix/stable/#sec-profiles)<br>[Nix Manual - nix-env](https://nixos.org/manual/nix/stable/#sec-nix-env) |
| (User) Profile | Nix | Profiles simplify managing and switching between *user environments*, and thus control which applications and system configurations are in active use. Generally, a *profile* is a link to a *generation*, and the corresponding **profiles** folder collects a list of generations. A standalone Nix installation (i.e. on a Linux distro that is not NixOS) operates mainly on *user* profiles. In NixOS, there is also a *system* profile that manages the system-wide configuration (e.g. */etc*, the kernel, *initrd*, *systemd*). Other tools like [Home Manager](Home_Manager.md) may also have their own profiles. By default, a user's active profile is stored at *~/.nix-profile*:<br>`$ ls -l ~/.nix-profile`<br>`lrwxrwxrwx ... /home/username/.nix-profile ->`<br>`/nix/var/nix/profiles/per-user/username/profile` | [Nix Manual: Profiles](http://nixos.org/nix/manual/#sec-profiles)<br>[Nix Pills - The first profile](https://nixos.org/guides/nix-pills/install-on-your-running-system.html#idm140737320787760) |
| Generation | Nix | An instance of a *user environment*. When a user makes any change to their environment, such as installing or removing packages, a new *generation* of the environment is created instead of modifying the environment in-place. This ensures that updates are atomic and the user can easily roll-back to any previous generation if something goes wrong. The *current generation* is a user's currently active user profile. | [Nix Manual: Profiles](https://nix.dev/manual/nix/stable/package-management/profiles) |
| Derivation | Nix | A Nix expression which describes a build action. Derivations are analogous to package definitions in other package managers. High-level derivations, such as the ones describing packages in [Nixpkgs](Nixpkgs.md), get evaluated into low-level derivations (called *store derivations*), for instance by using the `nix-instantiate` command. `nix-store --realise` runs the build commands described in the low-level derivation, producing one or more *output paths*. `nix-build` is a user-friendly wrapper for the previous two commands. | [Nix Manual: Glossary - Derivation](http://nixos.org/nix/manual/#gloss-derivation)<br>[Nix Manual: Derivation](http://nixos.org/nix/manual/#ssec-derivation) |
| Output path | Nix | A *store path* produced by a derivation. These are generally analogous to built packages, or pieces of them.<br>`$ ls -ld /nix/store/*-firefox-9*/`<br>`dr-xr-xr-x ... /nix/store/v4b8...3d0w-firefox-92.0/` | [Nix Manual: Derivation](http://nixos.org/nix/manual/#ssec-derivation) |
| `rec { }` | Nix expressions | The `{ }` block contains "mutually recursive" attributes, which means they can refer to each other. | [Nix Manual: Syntax and semantics: Recursive sets](https://nix.dev/manual/nix/2.24/language/syntax.html#recursive-sets) |
| `expression evaluator` | Nix | The part of the Nix program which reads and evaluates a Nix expression. | [Nix Manual: Common Options](http://nixos.org/nix/manual/#sec-common-options) `--arg`<br>[Nix Manual: Built-in Functions](http://nixos.org/nix/manual/#ssec-builtins) |
| `stdenv` | Nix expressions | An attribute which contains things expected in the most basic Unix environment. (e.g. Bash shell, `gcc`, `cp`, `tar`, `grep`, etc.) | [all-packages.nix: `stdenv =`](https://github.com/NixOS/nixpkgs/blob/master/pkgs/top-level/all-packages.nix#L224)\] |
| `config.nix` or `nixpkgs-config.nix` | NixOS Wiki | A Nix expression retrieved by and applied to the `all-packages.nix` Nix expression. This file enables an end-user to customize the Nix expressions contained in the community-owned NixPkgs list or to define entirely new Nix expressions to use with Nix commands. This file's path can be overridden by the `NIXPKGS_CONFIG` environment variable. | [all-packages.nix: `config`](https://github.com/NixOS/nixpkgs/blob/master/pkgs/top-level/all-packages.nix#L54) [NixPkgs Release Notes](https://github.com/NixOS/nixpkgs/blob/master/doc/release-notes.xml#L366) |
| attribute path | nix-env takes this if you pass the \`-A\` flag <http://nixos.org/nix/manual/#opt-attr> | an unambiguous identifier for a package | |
| symbolic package name | <http://nixos.org/nix/manual/#sec-building-simple> | This string represents what you commonly think of as a package. There can be multiple packages with the symbolic name "hello". | |
| selector | this term is used in nix-env error messages <https://github.com/NixOS/nix/blob/bdc4a0b54d54146448061dd9a248212f98a9f801/src/nix-env/nix-env.cc>, it seems to be actually a DrvName struct <https://github.com/NixOS/nix/blob/bdc4a0b54d54146448061dd9a248212f98a9f801/src/libexpr/names.cc> (a derivation name) | see "symbolic package name" | |
| selection path | nix-shell error message <https://github.com/NixOS/nix/blob/bdc4a0b54d54146448061dd9a248212f98a9f801/src/libexpr/attr-path.cc#L73> | see "attribute path"<http://nixos.org/irc/logs/log.20151103> | |
| derivation name | manual<http://nixos.org/nix/manual/#rsec-nix-env-install>, source code <https://github.com/NixOS/nix/blob/bdc4a0b54d54146448061dd9a248212f98a9f801/src/libexpr/names.cc> | see "symbolic package name" | |
| package name | IRC<http://nixos.org/irc/logs/log.20151103> | see "symbolic package name" | |
| attribute selection path | source<https://github.com/NixOS/nix/blob/bdc4a0b54d54146448061dd9a248212f98a9f801/src/libexpr/attr-path.cc#L41> | see "attribute path" | |
