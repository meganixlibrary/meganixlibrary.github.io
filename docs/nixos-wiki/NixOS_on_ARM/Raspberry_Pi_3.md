---
title: "NixOS on ARM/Raspberry Pi 3"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/NixOS_on_ARM/Raspberry_Pi_3"
license: "MIT"
updated: "2026-07-18"
revision: 33756
categories: ["NixOS on ARM"]
---

# NixOS on ARM/Raspberry Pi 3

| Raspberry Pi 3 family | |
|---|---|
| [Image: A Raspberry Pi 3 with enclosure.](https://wiki.nixos.org/wiki/File:Raspberry_pi_3_glamour.jpg) | |
| **Manufacturer** | Raspberry Pi Ltd |
| **Architecture** | AArch64, with ARMv7 as a best-effort alternative |
| **Boot method** | Raspberry Pi firmware, U-Boot, and extlinux |
| **SoC** | BCM2837 or BCM2837B0 |

The **Raspberry Pi 3** works with the generic AArch64 SD image. AArch64 is the usual choice because NixOS publishes binary packages for it. ARMv7 remains buildable, but NixOS does not publish an ARMv7 binary cache. Import the Raspberry Pi 3 profile from `nixos-hardware` for the Raspberry Pi downstream kernel and board defaults.

## Installation

Use the generic AArch64 SD image described on the [family page](Raspberry_Pi.md#installation). It contains Raspberry Pi 3 firmware, device trees, U-Boot, and an extlinux configuration.[^1] In a flake, import `nixos-hardware.nixosModules.raspberry-pi-3`. With channels, import `<nixos-hardware/raspberry-pi/3>`. The [family page](Raspberry_Pi.md#board-profiles) provides complete examples and explains that a profile does not partition storage or install U-Boot.

## Profile defaults

The profile selects a pinned kernel from Raspberry Pi's downstream Linux tree. It disables GRUB and enables generation of `/boot/extlinux/extlinux.conf`. The shared `config.txt` defaults request full VC4 KMS, and the profile adds both serial and display kernel-console parameters.[^2][^3]

The kernel package installs BCM2837-named copies of device trees for Pi 3A+, Pi 3B, Pi 3B+, CM3, and Zero 2 W. These files provide boot-time device-tree coverage. They do not create a separate Zero 2 W profile or imply equal hardware test coverage for every variant.

See [Board profiles](Raspberry_Pi.md#board-profiles) for Wi-Fi firmware requirements on custom systems.

## Serial console

The profile adds these kernel parameters:

```nix
{
  boot.kernelParams = [
    "console=ttyS0,115200n8"
    "console=tty0"
  ];
}
```

It also defaults `enable_uart=1` in `config.txt`. On Pi 3 boards with onboard Bluetooth, `ttyS0` is normally the mini UART routed to GPIO 14 and GPIO 15, which are physical pins 8 and 10. Use pin 6 for ground and a 3.3 V serial adapter. A 5 V serial adapter can damage the board.[^4]

After Linux starts, use `/dev/serial0` to address the primary UART without depending on its hardware name. Override `boot.kernelParams` declaratively to use different console parameters. Do not edit `extlinux.conf` manually because NixOS regenerates it.

## Memory

Pi 3 models have 512 MB or 1 GB of RAM. Cached packages generally fit in this memory, but a local kernel build or another large derivation may exhaust it. If a rebuild fails for lack of memory, add disk or compressed-RAM swap, or use an AArch64 remote builder.

## See also

- [NixOS on ARM/Raspberry Pi](Raspberry_Pi.md)
- [NixOS on ARM/Installation](Installation.md)
- [Raspberry Pi USB boot documentation](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html#usb-mass-storage-boot)

## References

[^1]: [Nixpkgs generic AArch64 SD image module](https://github.com/NixOS/nixpkgs/blob/master/nixos/modules/installer/sd-card/sd-image-aarch64.nix)
[^2]: [nixos-hardware Raspberry Pi 3 profile](https://github.com/NixOS/nixos-hardware/blob/master/raspberry-pi/3/default.nix)
[^3]: [nixos-hardware Raspberry Pi config.txt defaults](https://github.com/NixOS/nixos-hardware/blob/master/raspberry-pi/common/config-txt-defaults.nix)
[^4]: [Raspberry Pi UART documentation](https://www.raspberrypi.com/documentation/computers/configuration.html#configure-uarts)
