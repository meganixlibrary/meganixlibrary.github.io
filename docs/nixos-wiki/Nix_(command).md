---
title: "Nix (command)"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Nix_(command)"
license: "MIT"
updated: "2026-05-20"
revision: 31989
categories: ["Nix"]
aliases: ["Nix command"]
---

# Nix (command)

> **Disambiguation:** This article is about the new nix command. Not to be confused with the [Nix ecosystem](Nix_ecosystem.md), the [Nix language](Nix_(language).md) or the [Nix package manager](Nix_(package_manager).md).

This article is about the new `nix` command and all of its subcommands. The new `nix` command is intended to unify many different Nix package manager utilities that exist currently as many separate commands, eg. `nix-build`, `nix-shell`, etc.

See the [Nix manual](https://nix.dev/manual/nix/stable/command-ref/experimental-commands.html) for a complete reference.

## Enabling the nix command

In nix 2.4, the nix command must be explicitly enabled. You can do this in a few different ways.

### As an individual invocation

```console
$ nix --experimental-features nix-command build ...
```

### By setting it in the nix configuration

`~/.config/nix/nix.conf`
```toml
experimental-features = nix-command
```

### On NixOS, by setting it in the NixOS configuration

*On NixOS you can't edit `/etc/nix/nix.conf` directly, so you have to set it through the NixOS configuration instead*

`/etc/nixos/configuration.nix`
```nix
{ pkgs, ... }: {
  nix.settings.experimental-features = [ "nix-command" ];
}
```

> **Tip:** In order to affect your NixOS system by your nix-language-specific changes you must first **evaluate** it:
>
> ```shell
> $ nixos-rebuild switch --sudo
> ```

## Switching from `nix profile` to `nix-env`

> **Warning:** Using `nix-env` is not recommended.

Once you installed a package with `nix profile`, you get the following error message when using `nix-env`:

```console
$ nix-env -f '<nixpkgs>' -iA 'hello'
error: --- Error ----------------------------------------------------------------------------------------------------------------- nix-env
profile '/nix/var/nix/profiles/per-user/joerg/profile' is incompatible with 'nix-env'; please use 'nix profile' instead
```

To migrate from `nix profile` to `nix-env`, you need to delete your current profile:

> **Warning:** This will delete packages that have been installed before, so you may want to back this information before running the command.

```console
$ rm -rf /nix/var/nix/profiles/per-user/$USER/profile
```

## New equivalents to old commands

```shell
# create a store derivation for a package defined in the current directory's default.nix
old$ nix-instantiate -A somepackage
# assumes you are now using flakes
new$ nix eval .#somepackage.drvPath
# alternative option
new$ nix derivation show .#somepackage | jq '.[keys[0]]' | nix derivation add
```
