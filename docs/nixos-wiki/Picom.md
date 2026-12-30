---
title: "Picom"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Picom"
license: "MIT"
updated: "2024-12-30"
revision: 19382
categories: ["Window managers", "Applications"]
---

# Picom

[picom](https://github.com/yshui/picom) is a standalone compositor for [Xorg](Xorg.md), suitable for use with window managers that do not provide compositing. picom is a fork of [compton](https://github.com/chjj/compton/), which is a fork of [xcompmgr-dana](https://web.archive.org/web/20150429182855/http://oliwer.net/xcompmgr-dana/), which in turn is a fork of xcompmgr.

## Installation

Put the following line into your system or [home-manager](Home_Manager.md) config to install picom and enable it's service:

```nix
services.picom.enable = true;
```

If you just want to install picom without automatically running it every time your system boots, use this instead:

```nix
packages.picom.enable = true;
```

## Installing a custom fork

Picom is known for having multiple forks, each having their own features such as animations, better performance or fixes that the most popular forks don't implement. Usually these forks are not available in [nixpkgs](Nixpkgs.md). But with the following code you can compile and build custom versions from any source. [Nurl](https://github.com/nix-community/nurl) can be used to generate fetch calls.

```nix
environment.systemPackages = with pkgs; [
  (picom.overrideAttrs (oldAttrs: rec {
    src = fetchFromGitHub {
      owner = "pijulius";
      repo = "picom";
      rev = "da21aa8ef70f9796bc8609fb495c3a1e02df93f9";
      hash = "sha256-rxGWAot+6FnXKjNZkMl1uHHHEMVSxm36G3VoV1vSXLA=";
    };
  }))
];
```

## Troubleshooting

### Issues with Nvidia proprietary drivers

See [Nvidia#Fix_app_flickering_with_Picom](NVIDIA.md)
