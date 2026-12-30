---
title: "Declarative Package Management"
source: "nixos-manual"
url: "https://nixos.org/manual/nixos/stable/#sec-declarative-package-mgmt"
license: "MIT"
---

# Declarative Package Management

With declarative package management, you specify which packages you want on your system by setting the option [`environment.systemPackages`](../../nixos-options/environment.md#environmentsystempackages). For instance, adding the following line to `configuration.nix` enables the Mozilla Thunderbird email application:

```nix
{ environment.systemPackages = [ pkgs.thunderbird ]; }
```

The effect of this specification is that the Thunderbird package from Nixpkgs will be built or downloaded as part of the system when you run `nixos-rebuild switch`.

> **Note:** Some packages require additional global configuration such as D-Bus or systemd service registration so adding them to [`environment.systemPackages`](../../nixos-options/environment.md#environmentsystempackages) might not be sufficient. You are advised to check the [list of options](../../nixos-options/index.md) whether a NixOS module for the package does not exist.

You can get a list of the available packages as follows:

```ShellSession
$ nix-env -qaP '*' --description
nixos.firefox   firefox-23.0   Mozilla Firefox - the browser, reloaded
...
```

The first column in the output is the *attribute name*, such as `nixos.thunderbird`.

Note: the `nixos` prefix tells us that we want to get the package from the `nixos` channel and works only in CLI tools. In declarative configuration, use `pkgs` prefix (variable).

To "uninstall" a package, remove it from [`environment.systemPackages`](../../nixos-options/environment.md#environmentsystempackages) and run `nixos-rebuild switch`.
