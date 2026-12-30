---
title: "Using Home Manager"
source: "home-manager-manual"
url: "https://nix-community.github.io/home-manager/usage.html"
license: "MIT"
---

# Using Home Manager

Your use of Home Manager is centered around the configuration file, which is typically found at `~/.config/home-manager/home.nix` in the standard installation or `~/.config/home-manager/flake.nix` in a Nix flake based installation.

> **Note:** The default configuration used to be placed in `~/.config/nixpkgs`, so you may see references to that elsewhere. Home Manager no longer looks for configurations there; move them to `~/.config/home-manager`.

This configuration file can be *built* and *activated*.

Building a configuration produces a directory in the Nix store that contains all files and programs that should be available in your home directory and Nix user profile, respectively. The build step also checks that the configuration is valid and it will fail with an error if you, for example, assign a value to an option that does not exist or assign a value of the wrong type. Some modules also have custom assertions that perform more detailed, module specific, checks.

Concretely, if your configuration contains

```nix
programs.emacs.enable = "yes";
```

then building it, for example using `home-manager build`, will result in an error message saying something like

```console
$ home-manager build
error: A definition for option `programs.emacs.enable' is not of type `boolean'. Definition values:
- In `/home/jdoe/.config/home-manager/home.nix': "yes"
(use '--show-trace' to show detailed location information)
```

The message indicates that you must provide a Boolean value for this option, that is, either `true` or `false`. The documentation of each option will state the expected type, for [programs.emacs.enable](https://nix-community.github.io/home-manager/options/home-manager/programs/emacs.html#opt-programs.emacs.enable) you will see "Type: boolean". You there also find information about the default value and a description of the option. You can find the complete option documentation in [Home Manager Configuration Options](https://nix-community.github.io/home-manager/options/home-manager/index.html) or directly in the terminal by running

```shell
man home-configuration.nix
```

Once a configuration is successfully built, it can be activated. The activation performs the steps necessary to make the files, programs, and services available in your user environment. The `home-manager switch` command performs a combined build and activation.

- [Configuration Example](usage/configuration.md)
- [Rollbacks](usage/rollbacks.md)
- [Keeping your ~ safe from harm](usage/dotfiles.md)
- [Graphical services](usage/graphical.md)
- [GPU on non-NixOS systems](usage/gpu-non-nixos.md)
- [Modular Services](usage/modular-services.md)
- [Updating](usage/updating.md)
- [Upgrading to a new Home Manager release](usage/upgrading.md)
