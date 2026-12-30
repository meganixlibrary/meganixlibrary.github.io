---
title: "Matomo"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Matomo"
license: "MIT"
updated: "2025-08-19"
revision: 24167
categories: ["Web Applications", "Server", "NixOS Manual"]
---

# Matomo

[Matomo](https://matomo.org) ([source code](https://github.com/matomo-org)) is a real-time web analytics platform.

This article extends the documentation in the [NixOS manual](https://nixos.org/manual/nixos/stable/#module-services-matomo).

## Plugins

To use plugins one can use [matomo4nix](https://git.helsinki.tools/helsinki-systems/matomo4nix).

```nix
{ pkgs, lib, ...}:
let

  matomoPackages = (pkgs.callPackage (builtins.fetchGit {
    url = "https://git.helsinki.tools/helsinki-systems/matomo4nix";
    ref = "master";
  }) {}) // {
    withPlugins = matomoPkg: pluginPkgs: pkgs.runCommand "matomo-with-plugins" {} ''
      cp -a ${matomoPkg}/. $out
      find $out -type d -exec chmod 755 {} +
      for i in ${lib.concatStringsSep " " pluginPkgs}; do
        cp -a $i/. $out
      done
    '';
  };

in {

  services.matomo = {
    enable = true;
    hostname = "TODO";
    package = matomoPackages.withPlugins pkgs.matomo (
      with matomoPackages.plugins;
      [
        RebelOIDC
      ]
    );
  };

}
```
