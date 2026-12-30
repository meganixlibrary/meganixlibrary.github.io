---
title: "Lenovo Yoga 2 11"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lenovo_Yoga_2_11"
license: "GFDL-1.3-or-later"
categories: ["Lenovo"]
revision: 831192
updated: "2025-04-05"
---

# Lenovo Yoga 2 11

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Touchpad |  | Yes |
| Touchscreen |  | Yes |
| Keyboard |  | Yes |
| Video |  | Yes |
| Webcam |  | Yes |
| Bluetooth |  | Yes |
| Card reader |  | Yes |
| Audio |  | Yes |
| Wireless |  | Yes |

## Installation

To access the boot menu and BIOS, use the "alternative" power button: a small circular one on the right, next to the main power button.

Disable secure boot from the BIOS. Only the UEFI boot mode appears to be available, but the Arch Linux install ISO used supports UEFI boot.

## Power management

The power button works out of the box, however the system reboots after shutdown. This appears to be an [xhci-hcd kernel module bug](https://bugzilla.kernel.org/show_bug.cgi?id=66171) and can be worked around by unloading the xhci_hcd module before shutdown. This can be done via [systemd](Systemd.md) by creating a unit file /etc/systemd/system/xhci.service containing

```
[Unit]
Description=rmmod xhci_hcd

[Service]
Type=oneshot
ExecStart=/bin/true
ExecStop=/usr/bin/rmmod xhci_pci && /usr/bin/rmmod xhci_hcd
RemainAfterExit=yes

[Install]
WantedBy=default.target
```

and [enable/start](Help/Reading.md#control-of-systemd-units) `xhci.service`.

## Function keys

There is a Windows button by the screen, however key down events are only reported when the button is released (in tandem with the key release event).
