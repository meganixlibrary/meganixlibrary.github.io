---
title: "Limine"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Limine"
license: "MIT"
updated: "2026-08-23"
revision: 34534
categories: ["Booting", "Secure Boot"]
---

# Limine

> **This article or section needs to be expanded.**

[**Limine**](https://limine-bootloader.org/) ([lē-mi-ne](https://www.merriam-webster.com/dictionary/in%20limine)) is a modern, advanced, portable, multi-protocol bootloader and boot manager. It aims to be a more robust alternative to bootloaders like [GNU GRUB](GNU_GRUB.md) and [Systemd-boot](Systemd/boot.md).

## Usage

To install and enable Limine, add this to your system configuration:

`/etc/nixos/configuration.nix`
```nix
boot.loader.limine.enable = true;
```

For additional Limine module configuration options, refer to  [boot.loader.limine.](https://search.nixos.org/options?channel=unstable&show=boot.loader.limine.)

## Secure Boot

Limine Secure Boot support is principally controlled by the [module options](https://search.nixos.org/options?channel=unstable&show=boot.loader.limine.secureBoot.enable&query=boot.loader.limine.secureBoot.enable).

### Prerequisites

Before trying to set up secure boot, ensure that:

1. Limine is enabled as the current bootloader using `boot.loader.limine.enable = true`. You may find the existing [Bootloader](Bootloader.md) documentation helpful.
2. `sbctl` is installed as a system level package (using `environment.systemPackages`).

### Generate Secure Boot keys

`sbctl` is used to securely generate & store the Secure Boot keys. Generating the keys is as simple as:

```console
$ sudo sbctl create-keys
```

This stores your secure boot keys at `/var/lib/sbctl` and sets the permissions so that they can only be read by the root user.

### Enable UEFI Secure Boot Setup Mode

This usually involves entering the UEFI firmware menu (BIOS) and enabling the relevant option under Secure Boot named "Reset to Setup Mode" or "Erase all Secure Boot settings".

On some UEFI firmware implementations, there is not an explicit option to enter Setup Mode, instead the user must chose the option(s) to erase existing Secure Boot keys.

> **Warning:** On Thinkpad devices, do not select "Clear All Secure Boot Keys" as it will drop the Forbidden Signature Database (dbx). Make sure to only select "Reset to Setup Mode". On the Framework 13 Core Ultra Series 1, do not select "Erase all Secure Boot Settings" in the firmware. This firmware is bugged, instead delete all keys from the "PK", "KEK" and "DB" sections manually. See [this](https://community.frame.work/t/cant-enable-secure-boot-setup-mode/57683/5) thread on the Framework forum.

After entering Setup Mode or clearing the keys, reboot back into NixOS.

### Enroll Secure Boot keys

Once in Setup Mode, your generated keys can be enrolled using `sbctl` again.

```console
$ sudo sbctl enroll-keys --microsoft --firmware-builtin
```

The `--microsoft` option is required for some devices which have hardware OptionROMS signed by Microsoft keys. The `--firmware-builtin` option ensures your OEM certificates are also installed.

If this is successful, you can now rebuild with `boot.loader.limine.secureBoot.enable` set to true and reboot. Secure Boot should be enabled after reboot, but some devices will require it to be re-enabled manually in the UEFI firmware.

Once rebooted, you can verify the Secure Boot status using, `bootctl status`.

```console
$ bootctl status
systemd-boot not installed in ESP.
System:
      Firmware: n/a (n/a)
 Firmware Arch: x64
   Secure Boot: enabled (user)
...
```

## See Also

[Secure Boot](Secure_Boot.md)

[Bootloader](Bootloader.md)

[Limine GitHub Repository](https://github.com/Limine-Bootloader/Limine)
