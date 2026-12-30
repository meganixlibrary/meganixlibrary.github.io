---
title: "Nitrokey"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Nitrokey"
license: "GFDL-1.3-or-later"
categories: ["OpenPGP", "Smartcards", "Universal 2nd Factor"]
revision: 879838
updated: "2026-06-22"
---

# Nitrokey

**Related articles**

- [Universal 2nd Factor](Universal_2nd_Factor.md)
- [GnuPG](GnuPG.md)
- [OpenPGP-card-tools](OpenPGP-card-tools.md)
- [Smartcards](Smartcards.md)

[Nitrokey](https://www.nitrokey.com/products/nitrokeys) is an open-source USB [security token](https://en.wikipedia.org/wiki/Security_token) series used to enable the secure encryption and signing of data. The secret keys are always stored inside the Nitrokey which protects against malware (such as computer viruses) and attackers. A user-chosen PIN and a tamper-proof smart card protect the Nitrokey in case of loss and theft. The hardware design and software of Nitrokey are open-source. The free software and open hardware enables independent parties to verify the security of the device.

## Software

Packages designed to help configure Nitrokey products are [nitrocli](https://archlinux.org/packages/?name=nitrocli) (Nitrokey Pro and Nitrokey Storage), [nitrokey-app](https://archlinux.org/packages/?name=nitrokey-app) (Nitrokey Pro and Nitrokey Storage), [nitrokey-app2](https://aur.archlinux.org/packages/nitrokey-app2/) (AUR) (Nitrokey 3) and [python-pynitrokey](https://archlinux.org/packages/?name=python-pynitrokey) (providing the `nitropy` command).

For hardware encryption devices in general, it is important to have [gnupg](https://archlinux.org/packages/?name=gnupg) installed. Secure login to a shell and [various websites](https://www.dongleauth.com/) are also supported by the Nitrokey 3 and Nitrokey FIDO2. For this to work, [libfido2](https://archlinux.org/packages/?name=libfido2) is required, see [Universal 2nd Factor](Universal_2nd_Factor.md).

## Setup

Device nodes for a Nitrokey will be created by the udev rules which are part of the [nitrokey-udev-rules](https://archlinux.org/packages/?name=nitrokey-udev-rules) package, previously they were part of the [libnitrokey](https://archlinux.org/packages/?name=libnitrokey) package. The rules rely on the `uaccess` tag to [allow regular users to use the devices](Udev.md#allowing-regular-users-to-use-devices). For use by [GnuPG](GnuPG.md), the newly created `/dev/bus/usb/*/*` device (as determined by `lsusb`) must be accessible by an unprivileged user. For [WebAuthn](WebAuthn.md), the `/dev/hidraw*` device must also be. If they are only accessible by root, you can change the default by adding `MODE="0666"` to the appropriate lines in `41-nitrokey.rules`. Instead of 41, one might need to symlink to a higher number if `50-udev-default.rules` interferes.

To setup the udev rules manually (without the [nitrokey-udev-rules](https://archlinux.org/packages/?name=nitrokey-udev-rules) package), please refer to <https://docs.nitrokey.com/software/nitropy/linux/udev>.

Nitrokeys are empty when they first arrive. The [official instructions](https://docs.nitrokey.com/start/linux/openpgp-keygen-backup.html) explain how to create a new secret key and transfer it to the device. Backing up the key must be done before the transfer but only do this if you have a secure place to store the backup. The official site also has [instructions](https://docs.nitrokey.com/u2f/linux/desktop-login) for how to interface with [sudo](https://archlinux.org/packages/?name=sudo) and such using [pam-u2f](https://archlinux.org/packages/?name=pam-u2f).

## Tips and tricks

### KeePassXC

To get Nitrokey 3 working with KeePassXC you need to install [ccid](https://archlinux.org/packages/?name=ccid) and [start](Help/Reading.md#control-of-systemd-units) and/or [enable](Help/Reading.md#control-of-systemd-units) `pcscd.service`. Open the [nitrokey-app2](https://aur.archlinux.org/packages/nitrokey-app2/) (AUR) and create a new HMAC key. See [Nitrokey KeepassXC](https://docs.nitrokey.com/software/nk-app2/keepassxc) for details; it also explains how to setup a backup HMAC key (in case the primary is lost/broken).

Now you should be able to select your Nitrokey 3 after restarting KeePassXC.

## See also

- [Nitrokeys Official Website](https://www.nitrokey.com/)
- [Nitrokey Wikipedia Entry](https://en.wikipedia.org/wiki/Nitrokey)
