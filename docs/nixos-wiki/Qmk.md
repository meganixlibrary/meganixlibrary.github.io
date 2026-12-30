---
title: "Qmk"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Qmk"
license: "MIT"
updated: "2026-12-09"
revision: 35722
categories: ["Hardware"]
aliases: ["QMK"]
---

# Qmk

[QMK](https://qmk.fm/) (Quantum Mechanical Keyboard) is an open-source firmware project for mechanical keyboards that enables users to customize and program various aspects of their keyboards. It provides a rich set of features for customization, including keymaps, macros, LED backlighting, and layers.

QMK runs on popular AVR and ARM microcontrollers, making it compatible with a wide range of keyboards, including custom and commercial keyboards. It allows users to create fully programmable keyboard layouts, which can then be saved, shared, and reused across different boards or devices.

## NixOS configuration

To access the keyboard for configuration as a normal non-root user, add the following NixOS configuration:

`/etc/nixos/configuration.nix`
```nix
hardware.keyboard.qmk.enable = true;
```

## Flashing custom firmware

The QMK command-line application is fully supported in nixpkgs. After running `nix-shell -p qmk`, you can follow the [upstream documentation](https://docs.qmk.fm/#/newbs_building_firmware) for building, customizing, and flashing your keyboard.

## QMK configuration tools

VIA is a configurator for compatible QMK firmware. Vial is a QMK firmware fork with a companion configurator. Both let users customize compatible keyboards through a GUI without needing to re-flash firmware. Use the tool your keyboard supports.

### VIA

Users can configure their keyboard using either the [VIA web app](https://www.caniusevia.com/) or the desktop app.

#### Installation

The VIA package in Nixpkgs disables its usual prompt to install udev rules on NixOS, where system configuration is managed declaratively. To let the app detect your keyboard, add the VIA package to \`services.udev.packages\` in your NixOS configuration:

`/etc/nixos/configuration.nix`
```nix
environment.systemPackages = with pkgs; [ via ];
services.udev.packages = with pkgs; [ via ];
```

After updating udev rules, a system restart is required for the changes to take effect.

### Vial

Vial is a feature-rich, open-source, cross-platform (Windows, Linux and macOS) GUI for configuring keyboards in real time. Your keyboard must support Vial in order for it to work.

Users can configure their keyboard settings using either the [Vial web app](https://vial.rocks/) or the desktop app.

#### Installation

Install the Vial package and add it to \`services.udev.packages\` in your NixOS configuration:

`/etc/nixos/configuration.nix`
```nix
environment.systemPackages = with pkgs; [ vial ];
services.udev.packages = with pkgs; [ vial ];
```

After updating udev rules, a system restart is required for the changes to take effect.
