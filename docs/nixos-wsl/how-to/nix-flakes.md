---
title: "How to configure NixOS-WSL with flakes"
source: "nixos-wsl"
url: "https://github.com/nix-community/NixOS-WSL/blob/bd3c54998610e86ff6531b879fb8d70b6cfda271/docs/src/how-to/nix-flakes.md"
license: "Apache-2.0"
---

# How to configure NixOS-WSL with flakes

First add a `nixos-wsl` input, then add `nixos-wsl.nixosModules.default` to your nixos configuration in `/etc/nixos/configuration.nix`.

Below is a minimal `flake.nix` for you to get started:

```nix
{
  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";
    nixos-wsl.url = "github:nix-community/NixOS-WSL/main";
  };

  outputs = { self, nixpkgs, nixos-wsl, ... }: {
    nixosConfigurations = {
      nixos = nixpkgs.lib.nixosSystem {
        system = "x86_64-linux";
        modules = [
          nixos-wsl.nixosModules.default
          {
            system.stateVersion = "25.05";
            wsl.enable = true;
          }
        ];
      };
    };
  };
}
```
