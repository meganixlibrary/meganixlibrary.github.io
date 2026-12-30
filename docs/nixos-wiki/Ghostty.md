---
title: "Ghostty"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Ghostty"
license: "MIT"
updated: "2026-12-10"
revision: 35733
categories: ["Applications", "Terminal"]
---

# Ghostty

| Ghostty | *Terminal emulator Application* |
|---|---|
| **Initial release** | 31 December 2024 |
| **Latest release** | 1.3.1; 13 March 2026. |
| **Operating System** | Linux, macOS |
| **Language(s)** | Zig |
| **Website** | <https://ghostty.org/> |
| **GitHub** | [https://github.com/ghostty-org/ghostty](https://www.github.com/https://github.com/ghostty-org/ghostty) |
| **Bug tracker** | <https://github.com/ghostty-org/ghostty/issues> |
| **Documentation** | <https://ghostty.org/docs> |

**Ghostty** is a fast, feature-rich, and cross-platform terminal emulator that uses platform-native UI and GPU acceleration.[^1]

## Installation

[Install](Adding_programs_to_PATH.md) the `ghostty` package on Linux or the `ghostty-bin` package on Darwin/macOS. If you're configuring Ghostty with Home Manager, you don't have to install the package manually.

## Configuring Ghostty with Home Manager

A quick example on how to configure and install Ghostty with [Home Manager](Home_Manager.md), full set of options can be [found here](https://ghostty.org/docs/config/reference).

`home.nix`
```nix
{ pkgs, ... }: {
  programs.ghostty = {
    enable = true;
    package = if pkgs.stdenv.hostPlatform.isDarwin then pkgs.ghostty-bin else pkgs.ghostty;

    # Enable for whichever shell you plan to use!
    enableBashIntegration = true;
    enableFishIntegration = true;
    enableZshIntegration = true;

    settings = {
      theme = "Abernathy";
      background-opacity = "0.95";
    };
  };
}
```

[^1]: <https://ghostty.org/docs/about>
