---
title: "Stream Deck"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Stream_Deck"
license: "MIT"
updated: "2025-07-22"
revision: 23668
categories: ["Hardware"]
---

# Stream Deck

## Stream Deck UI

You can use [**streamdeck-linux-gui**](https://streamdeck-linux-gui.github.io/streamdeck-linux-gui/) (also called **streamdeck-ui**) to control Elgato Stream Deck devices.

To ensure udev rules are correctly enabled, use `programs.streamdeck-ui` to enable the application:

```nix
{
  programs.streamdeck-ui = {
    enable = true;
    autoStart = true; # optional
  };
}
```

Alternatively you can use [**streamcontroller**](https://github.com/StreamController/StreamController), a more modern solution to control your Elgato Stream Deck.

To install the streamcontroller package you simply put it in your environment packages:

```nix
{
  environment.systemPackages = [
    pkgs.streamcontroller
  ];
}
```
