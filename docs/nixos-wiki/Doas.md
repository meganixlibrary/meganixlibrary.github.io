---
title: "Doas"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Doas"
license: "MIT"
updated: "2026-07-19"
revision: 33778
categories: ["Applications", "Security"]
---

# Doas

[doas](https://en.wikipedia.org/wiki/Doas) is a utility to execute commands as a different user, typically the super user. It is often installed as a replacement for sudo, due to its ease of configuration and greater simplicity. It is not recommended to use doas due to compatibility issues with sudo. Flake based configurations require git to be installed as a system package in order to rebuild.

## Configuration

The following configuration will give the user `foo` the ability to execute commands as the super user via `doas`, while disabling the `sudo` command.

```nix
{ pkgs, ... }: {
  security.sudo.enable = false;

  security.doas.enable = true;
  security.doas.extraRules = [{
    users = ["foo"];
    # Optional, retains environment variables while running commands
    # e.g. retains your NIX_PATH when applying your config
    keepEnv = true;
    persist = true;  # Optional, don't ask for the password for some time, after a successfully authentication
  }];

  # If using a flakes-based configuration, you'll need `git` in your system packages for system rebuilds
  environment.systemPackages = [ pkgs.git ];
}
```

## Rebuilding without Git in system packages

If you've forgotten to add Git to your system packages, and you need to rebuild your system, you can either:

1. Reboot to select the last generation without doas
2. Enter a Nix shell as root, with the git package. Then, run your `nixos-rebuild` command with git being in your `environment.systemPackages`.

```console
$ doas su
$ nix shell nixpkgs#git  # Or you can use the legacy syntax `nix-shell -p git`
$ nixos-rebuild --flake /path/to/your/flake#your-hostname test
```

If everything looks good, you can now add your rebuild to your boot options.

```console
$ exit
$ doas nixos-rebuild --flake /path/to/your/flake#your-hostname switch
```
