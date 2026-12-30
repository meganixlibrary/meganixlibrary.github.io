---
title: "Launchpad MSP430G2"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Launchpad_MSP430G2"
license: "GFDL-1.3-or-later"
categories: ["Hardware"]
revision: 885589
updated: "2026-09-13"
---

# Launchpad MSP430G2

> **This article or section is a candidate for merging with [Arduino](Arduino.md).** **Notes:** Not enough content to justify its own article. (Discuss in [Talk:Launchpad MSP430G2](https://wiki.archlinux.org/title/Talk:Launchpad_MSP430G2))

This page explains how to use Energia for the [Launchpad MSP-EXP430G2](https://www.ti.com/tool/MSP-EXP430G2) board.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [energia](https://aur.archlinux.org/packages/energia/) (AUR) package.

## Configuration

Create a udev rule to [allow regular users access to the device](Udev.md#allowing-regular-users-to-use-devices):

`/etc/udev/rules.d/10-launchpad.rules`
```
ACTION!="remove", SUBSYSTEM=="usb", ATTR{idVendor}=="0451", ATTR{idProduct}=="f432", MODE="0660", TAG+="uaccess"
```

Add yourself to the `lock` and `uucp` [user groups](Users_and_groups.md#group-management).

Plug your launchpad and start *energia*.
