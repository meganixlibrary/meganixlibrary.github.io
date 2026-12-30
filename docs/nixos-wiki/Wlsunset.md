---
title: "Wlsunset"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Wlsunset"
license: "MIT"
updated: "2025-12-29"
revision: 29283
categories: ["Configuration", "Wayland"]
---

# Wlsunset

[wlsunset](https://sr.ht/~kennylevinsen/wlsunset/) is a service that adjusts screen temperature and gamma adjustments depending on time of day. It works specifically with Wayland compositors supporting `wlr-gamma-control-unstable-v1`.

## Installation

wlsunset can be installed simply as a package:

`/etc/nixos/configuration.nix`
```nix
environment.systemPackages = [
  pkgs.wlsunset
];
```

## Home Manager Configuration

Configuration options may be found in [Home Manager - services.wlsunset](https://nix-community.github.io/home-manager/options.xhtml#opt-services.wlsunset.enable). An example configuration:

`/etc/nixos/home.nix`
```nix
services.wlsunset = {
  enable = true;

  temperature = {
    day = 6500;
    night = 3000;
  };

  sunrise = "06:00";
  sunset = "18:00";

  #gamma = 1.0;

  #For location based sunrise/sunset
  #
  #latitude = 23.5;
  #longitude = 91.7;
};
```
