---
title: "Noctalia Shell"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Noctalia_Shell"
license: "MIT"
updated: "2026-10-25"
revision: 35253
---

# Noctalia Shell

[Noctalia Shell](https://github.com/noctalia-dev/noctalia) is a sleek and minimal desktop shell thoughtfully crafted for Wayland.

Noctalia provides native support for [Niri](Niri.md), [Hyprland](Hyprland.md), [Sway](Sway.md), Scroll, Labwc and MangoWC. Other Wayland compositors may work but could require additional configuration for compositor-specific features like workspaces and window management.[^1]

## Installation

A Nix package for Noctalia is currently available on the unstable channel.

`/etc/nixos/configuration.nix`
```nix
environment.systemPackages = with pkgs; [
  noctalia
];
```

### Noctalia Shell Flake

You can also get the latest Git version of Noctalia by using [flakes](Flakes.md).

`flake.nix`
```nix
{
  description = "NixOS configuration with Noctalia";

  inputs = {
    nixpkgs.url = "https://channels.nixos.org/nixos-unstable/nixexprs.tar.zst";

    noctalia = {
      url = "github:noctalia-dev/noctalia";
      inputs.nixpkgs.follows = "nixpkgs";
    };
  };

  outputs = inputs@{ self, nixpkgs, ... }: {
    nixosConfigurations.awesomebox = nixpkgs.lib.nixosSystem {
      specialArgs = { inherit inputs; };
      modules = [
        # ... other modules
        ./noctalia.nix
      ];
    };
  };
}
```

If not using the NixOS or Home Manager module, we can install Noctalia using:

`noctalia.nix`
```nix
{ pkgs, inputs, ... }:
{
  environment.systemPackages = with pkgs; [
    inputs.noctalia.packages.${pkgs.stdenv.hostPlatform.system}.default
  ];
}
```

Alternatively, we can just enable Noctalia using the NixOS or Home Manager module. For example, for Home Manager:

`noctalia.nix`
```nix
{ pkgs, inputs, ... }:
{
  home-manager.users.foobar = {
    # import the home manager module
    imports = [
      inputs.noctalia.homeModules.default
    ];

    programs.noctalia = {
      enable = true;
      settings = {
        # configure options
      };
    };
  };
}
```

## Configuration

Noctalia's settings can be declared through the Home Manager module's `programs.noctalia.settings` option, which writes `~/.config/noctalia/config.toml` from the Nix store. The file is generated only when `settings` is non-empty, so leaving it unset is one way to keep that file under your own control — for example by managing `~/.config/noctalia` as an out-of-store symlink.[^2] Note that `customPalettes` is written to `~/.config/noctalia/palettes/` independently of this option.

## See also

- [Noctalia Architecture — Volatile NixOS Configuration](https://wiki.infernalcode.com/desktop/noctalia/) — a worked v5 configuration: bar and plugin layout, and a generated Material 3 palette shared with the terminal and prompt.

[^1]: [https://github.com/noctalia-dev/noctalia/blob/d1c0374f73ea687ae33b30fe6c4257dc0995d4f3/README.md](https://github.com/noctalia-dev/noctalia-shell/blob/d1c0374f73ea687ae33b30fe6c4257dc0995d4f3/README.md)
[^2]: [Noctalia Architecture — Volatile NixOS Configuration](https://wiki.infernalcode.com/desktop/noctalia/)
