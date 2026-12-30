---
title: "Soundmodem"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Soundmodem"
license: "GFDL-1.3-or-later"
categories: ["Networking"]
revision: 878513
updated: "2026-06-08"
---

# Soundmodem

**Related articles**

- [Amateur radio](Amateur_radio.md)

Written by Tom Sailer (HB9JNX/AE4WA) to allow a standard PC sound card to act as a packet radio modem for use with the various AX.25 communication modes. The data rate can be as high as 9600 baud depending on the hardware and application.

> **Note:**
> - Soundmodem can be used as a KISS modem on the serial port or as an AX.25 network device.
> - No upstream can be found for Soundmodem: the AUR package pulls the software from archive.org instead, use at your own risk.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [soundmodem](https://aur.archlinux.org/packages/soundmodem/) (AUR) package.

## Usage

Execute soundmodem as root:

```
# soundmodem
```

### Using soundmodem as a MKISS module

> **This article or section is out of date.** **Reason:** Should be updated with the [uaccess tag](Udev.md#allowing-regular-users-to-use-devices) in mind. (Discuss in [Talk:Soundmodem](https://wiki.archlinux.org/title/Talk:Soundmodem))

> **Note:** To use soundmodem as an MKISS network device, the kernel must be re-built with MKISS modules

The permissions on the interface must be changed in order to make it user-readable:

```
# chmod 666 /dev/soundmodem0
```
