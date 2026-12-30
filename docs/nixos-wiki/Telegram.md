---
title: "Telegram"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Telegram"
license: "MIT"
updated: "2026-11-04"
revision: 35326
categories: ["Applications"]
---

# Telegram

[Telegram Desktop](https://desktop.telegram.org/) is a cloud-based mobile and desktop messaging app with a focus on security.

## Installation

The telegram desktop client can be installed with the `telegram-desktop` package.

```nix
environment.systemPackages = with pkgs; [ telegram-desktop ];
```

It can then be run as `Telegram`

### Alternative clients

Nixpkgs also has [AyuGram](https://github.com/AyuGram/AyuGramDesktop) which can be installed via: `ayugram-desktop`

## Bridges

### Matrix

Nixos supports `mautrix-telegram`, the bridge between Telegram and [Matrix](Matrix.md).

```nix
services.mautrix-telegram.enable = true;
```

## Troubleshooting

### Incorrect file picker

The error occurs as a result of incorrect use of the [Qt](Qt.md) theme. To fix this behaviour, set `platformTheme` as `gtk3`.

```nix
qt = {
    enable = true;
    platformTheme = "gtk3";
};
```
