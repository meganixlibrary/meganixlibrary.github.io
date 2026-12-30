---
title: "Adding programs to PATH"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Adding_programs_to_PATH"
license: "MIT"
updated: "2026-10-25"
revision: 35233
categories: ["Tutorial"]
aliases: ["Package installation"]
---

# Adding programs to PATH

Here is a collection of methods to add a program to the `PATH` environment variable with [Nix (package manager)](Nix_(package_manager).md) with packages from [Nixpkgs](Nixpkgs.md).

The `PATH` environment variable (often referred to as "the PATH") is an environment variable that tells programs where to find other programs. When you run a command `hello` in a bash shell, it basically searches for an executable named `hello` in every directory listed in `PATH`.

The NixOS method supports installing udev rules, which may be required for programs interacting with hardware. Services should be enabled and configured with NixOS options rather than by adding them manually to `environment.systemPackages`.

Here we are using the package `hello` as an example. Unless stated otherwise, package attribute names (with necessary prefixes like `nixpkgs\#` or `pkgs.`) can be repeated to add more packages.

## Persistent

These methods install the packages globally (not local to a specific development shell), persist the installation between reboots and symlink paths together into a specific directory (see the NixOS options [`environment.systemPackages`](https://search.nixos.org/options?show=environment.systemPackages) and [`environment.pathsToLink`](https://search.nixos.org/options?show=environment.pathsToLink) for details).

### NixOS

Modify your Home Manager configuration to include the meaning of the following example.

`/etc/nixos/configuration.nix`
```nix
{ pkgs, ...} :
{
  environment.systemPackages = [ pkgs.hello ];
}
```

> **Tip:** In order to affect your NixOS system by your nix-language-specific changes you must first **evaluate** it:
>
> ```shell
> $ nixos-rebuild switch --sudo
> ```

### [Home Manager](Home_Manager.md)

Modify your Home Manager configuration to include the meaning of the following example.

`~/.config/home-manager/home.nix`
```nix
{ pkgs, ... }:
{
  home.packages = [ pkgs.hello ];
}
```

### Imperative `nix-env`

*Main article: Nix profiles*

`nix-env -iA hello`

> **Warning:** Imperative `nix-env` has some pitfalls and is considered deprecated by some: <https://stop-using-nix-env.privatevoid.net/>

### Declarative `nix-env`

In an [overlay](Overlays.md), create a new package that is the list of packages you'd like installed.  Example:

`~/.config/nixpkgs/overlays/userPackages.nix`
```nix
final: prev: {
  userPackages = final.buildEnv {
    name = "userPackages";
    paths = with final; [

      hello

    ];
  };
}
```

Then run `nix-env -riA nixpkgs.userPackages` to make this the only installed package.  Use the same command after a channel update to get package updates (don't use `nix-env --upgrade`—it's very slow and will run out of RAM on smaller machines).

### `nix profile` (Flakes)

*Main article: Nix profiles*

`nix profile install nixpkgs\#hello`

## Temporary

These installation methods are temporary and local to the specific development shell. Only environment variables are modified; symbolic links to packages will not be created outside the Nix store. As such, applications installed with these methods will not show up in your desktop environment's application menu as their `.desktop` files are not in the global `XDG_DATA_DIRS` environment variable's paths.

### Ad-hoc shell using `nix-shell -p`

Run the following command to create a new shell with the `hello` package from Nixpkgs.

```shell-session
[username@hostname:~]$ nix-shell -p hello

[nix-shell:~]$ hello
Hello, world!

[nix-shell:~]$
```

> **This article or section needs to be expanded.** Compare `nix-shell -p` and `nix shell`. If I remember correctly, the former uses `pkgs.mkShell` and supports expressions and hooks (i.e. for extra environment variables).

### Ad-hoc shell using `nix shell` (Flakes)

Run the following command to create a new shell with the `hello` package from the `nixpkgs` [flake](Flakes.md) added to the `PATH` environment variable.

```shell-session
[username@hostname:~]$ nix shell nixpkgs\#hello

[username@hostname:~]$ hello
Hello, world!

[username@hostname:~]$
```

You may also consider the `nix run` command useful. It reads the package's `meta.mainProgram` attribute and runs it.

```shell-session
[username@hostname:~]$ nix run nixpkgs\#hello
Hello, world!

[username@hostname:~]$
```

### Declarative shell using `shell.nix` and `nix-shell`

Write the file below and run the command `nix-shell`.

`shell.nix`
```nix
{ pkgs ? import <nixpkgs> {} }:
pkgs.mkShellNoCC {
  packages = [ pkgs.hello ];
}
```

### Declarative shell using `flake.nix` and `nix develop` (Flakes)

*Main article: [Flakes](Flakes.md)*

Below is a minimal example using flakes. Write the file below and run the command `nix develop`.

`flake.nix`
```nix
{
  description = "Minimal development shell using flakes";

  # Define Nixpkgs as a flake input
  inputs.nixpkgs.url = "https://channels.nixos.org/nixos-unstable/nixexprs.tar.zst";

outputs = { nixpkgs, ... }: let
    # Get the Nixpkgs package set for the system x86_64-linux
    pkgs = nixpkgs.legacyPackages.x86_64-linux;
  in {
     # Define a development shell for the system x86_64-linux
    devShells.x86_64-linux.default = pkgs.mkShellNoCC {
      packages = [ pkgs.hello ];
    };
  };
}
```

Here is an example of a it working:

```shell-session
[username@hostname:/tmp/example]$ hello
-bash: hello: command not found

[username@hostname:/tmp/example]$ nix develop
warning: creating lock file "/tmp/example/flake.lock":
• Added input 'nixpkgs':
    'github:NixOS/nixpkgs/00c21e4c93d963c50d4c0c89bfa84ed6e0694df2?narHash=sha256-AYqlWrX09%2BHvGs8zM6ebZ1pwUqjkfpnv8mewYwAo%2BiM%3D' (2026-02-04)
[username@hostname:/tmp/example]$ hello
Hello, world!

[username@hostname:/tmp/example]$
```
