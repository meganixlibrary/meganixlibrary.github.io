---
title: "Unified Extensible Firmware Interface/Secure Boot: Tips and tricks"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Unified_Extensible_Firmware_Interface/Secure_Boot#Tips_and_tricks"
license: "GFDL-1.3-or-later"
aliases: ["Secure Boot"]
categories: ["Boot process"]
revision: 888685
updated: "2026-10-25"
part_of: "Unified_Extensible_Firmware_Interface/Secure_Boot.md"
---

# Unified Extensible Firmware Interface/Secure Boot: Tips and tricks

## ISO repacking

It is possible to unpack and repack the official installation image using [libisoburn](https://archlinux.org/packages/?name=libisoburn) and [mtools](https://archlinux.org/packages/?name=mtools). This way, you can create an image that supports Secure Boot, either with custom keys or with a signed boot loader.

### Sign the official ISO with custom keys

Support for Secure Boot using custom keys can be added to the official ISO by simply extracting the boot loader (`BOOTx64.EFI` and `BOOTIA32.EFI`), kernel, UEFI shell, signing them and then repacking the ISO with the signed files. Follow the steps below, or use [gsai-git](https://aur.archlinux.org/packages/gsai-git/) (AUR) for an automated alternative.

First extract the relevant files and El Torito boot images:

```
$ osirrox -indev archlinux-YYYY.MM.DD-x86_64.iso \
	-extract_boot_images ./ \
	-cpx /arch/boot/x86_64/vmlinuz-linux \
	/EFI/BOOT/BOOTx64.EFI \
	/EFI/BOOT/BOOTIA32.EFI \
	/shellx64.efi ./
```

[xorrisofs(1)](https://man.archlinux.org/man/xorrisofs.1) option `-rational-rock` as used by *mkarchiso* makes the files on ISO 9660 read-only which persists after extracting them. Make the files writable so that they can be modified:

```
$ chmod +w BOOTx64.EFI BOOTIA32.EFI shellx64.efi vmlinuz-linux
```

Sign the files. To do so with [sbsigntools](https://archlinux.org/packages/?name=sbsigntools), for example:

```
$ sbsign --key db.key --cert db.crt --output BOOTx64.EFI BOOTx64.EFI
$ sbsign --key db.key --cert db.crt --output BOOTIA32.EFI BOOTIA32.EFI
$ sbsign --key db.key --cert db.crt --output shellx64.efi shellx64.efi
$ sbsign --key db.key --cert db.crt --output vmlinuz-linux vmlinuz-linux
```

Copy the signed EFI binaries to `eltorito_img2_uefi.img`. It will be used as the EFI system partition and will be listed as an El Torito UEFI boot image. The size of `eltorito_img2_uefi.img` is fixed, but there are 8 MiB free space added by *mkarchiso* (for the purposes of rounding/alignment, to account for reserved sectors, etc.), so the size increase from the signatures should not be an issue.

```
$ mcopy -D oO -i eltorito_img2_uefi.img vmlinuz-linux ::/arch/boot/x86_64/vmlinuz-linux
$ mcopy -D oO -i eltorito_img2_uefi.img BOOTx64.EFI BOOTIA32.EFI ::/EFI/BOOT/
$ mcopy -D oO -i eltorito_img2_uefi.img shellx64.efi ::/
```

Repack the ISO using the modified El Torito UEFI boot image and add the signed EFI binaries to ISO 9660:

```
$ xorriso -indev archlinux-YYYY.MM.DD-x86_64.iso \
	-outdev archlinux-YYYY.MM.DD-x86_64-Secure_Boot.iso \
	-map vmlinuz-linux /arch/boot/x86_64/vmlinuz-linux \
	-map_l ./ /EFI/BOOT/ BOOTx64.EFI BOOTIA32.EFI -- \
	-map_l ./ / shellx64.efi -- \
	-boot_image any replay \
	-append_partition 2 0xef eltorito_img2_uefi.img
```

Boot the resulting `archlinux-YYYY.MM.DD-x86_64-Secure_Boot.iso`.

### Replacing the boot loader with PreLoader

Another way to add Secure Boot support to the official ISO is by extracting the boot loader and replacing it with [#PreLoader](implementing-secure-boot.md#preloader).

First, extract the boot loader and the El Torito boot image:

```
$ osirrox -indev archlinux-YYYY.MM.DD-x86_64.iso \
	-extract_boot_images ./ \
	-extract /EFI/BOOT/BOOTx64.EFI loader.efi
```

Replace the `BOOTx64.efi` file with PreLoader:

```
$ cp /usr/share/preloader-signed/PreLoader.efi BOOTx64.EFI
$ cp /usr/share/preloader-signed/HashTool.efi HashTool.efi
```

Add the new files to the boot image:

```
$ mcopy -D oO -i eltorito_img2_uefi.img BOOTx64.EFI loader.efi HashTool.efi ::/EFI/BOOT/
```

Finally, repack the ISO using the modified boot image and the new boot loader files:

```
$ xorriso -indev archlinux-YYYY.MM.DD-x86_64.iso \
	-outdev archlinux-YYYY.MM.DD-x86_64-Secure_Boot.iso \
	-map_l ./ /EFI/BOOT/ BOOTx64.EFI loader.efi HashTool.efi -- \
	-boot_image any replay \
	-append_partition 2 0xef eltorito_img2_uefi.img
```

### Sign the official ISO with a Machine Owner Key for shim

Support for Secure Boot using shim with a Machine Owner Key (MOK) can be added to the official ISO by extracting the boot loader, kernel and UEFI shell, signing them and then repacking the ISO with the signed files and shim.

First extract the relevant files and El Torito boot images. The boot loader file name will need to be `grubx64.efi` so that shim can find it.

```
$ osirrox -indev archlinux-YYYY.MM.DD-x86_64.iso \
	-extract_boot_images ./ \
	-extract /EFI/BOOT/BOOTx64.EFI grubx64.efi \
	-extract /shellx64.efi shellx64.efi \
	-extract /arch/boot/x86_64/vmlinuz-linux vmlinuz-linux
```

[xorrisofs(1)](https://man.archlinux.org/man/xorrisofs.1) option `-rational-rock` as used by *mkarchiso* makes the files on ISO 9660 read-only which persists after extracting them. Make the files writable so that they can be modified:

```
$ chmod +w grubx64.efi shellx64.efi vmlinuz-linux
```

Sign the files with your MOK:

```
$ sbsign --key MOK.key --cert MOK.crt --output grubx64.efi grubx64.efi
$ sbsign --key MOK.key --cert MOK.crt --output shellx64.efi shellx64.efi
$ sbsign --key MOK.key --cert MOK.crt --output vmlinuz-linux vmlinuz-linux
```

Acquire pre-signed shim EFI binaries, e.g. by installing [shim-signed-bin](https://aur.archlinux.org/packages/shim-signed-bin/) (AUR). Place shim and MokManager in the current directory and change the shim EFI binary's file name to `BOOTx64.EFI`:

```
$ cp /usr/share/shim-signed/shimx64.efi BOOTx64.EFI
$ cp /usr/share/shim-signed/mmx64.efi ./
```

Copy shim, MokManager, the signed EFI binaries and the DER format MOK to `eltorito_img2_uefi.img`. It will be used as the EFI system partition and will be listed as an El Torito UEFI boot image. The size of `eltorito_img2_uefi.img` is fixed, but there are 8 MiB free space added by mkarchiso (for the purposes of rounding/alignment, to account for reserved sectors, etc.), so the size increase from the added files should not be an issue.

```
$ mcopy -D oO -i eltorito_img2_uefi.img vmlinuz-linux ::/arch/boot/x86_64/vmlinuz-linux
$ mcopy -D oO -i eltorito_img2_uefi.img MOK.cer shellx64.efi ::/
$ mcopy -D oO -i eltorito_img2_uefi.img BOOTx64.EFI grubx64.efi mmx64.efi ::/EFI/BOOT/
```

Repack the ISO using the modified El Torito UEFI boot image and add shim, MokManager, the signed EFI binaries and the DER format MOK to ISO 9660:

```
$ xorriso -indev archlinux-YYYY.MM.DD-x86_64.iso \
	-outdev archlinux-YYYY.MM.DD-x86_64-Secure_Boot.iso \
	-map vmlinuz-linux /arch/boot/x86_64/vmlinuz-linux \
	-map_l ./ / shellx64.efi MOK.cer -- \
	-map_l ./ /EFI/BOOT/ BOOTx64.EFI grubx64.efi mmx64.efi -- \
	-boot_image any replay \
	-append_partition 2 0xef eltorito_img2_uefi.img
```

Boot the resulting `archlinux-YYYY.MM.DD-x86_64-Secure_Boot.iso`. When MokManager launches, select *Enroll key from disk* > *ARCHISO_EFI* > *MOK.cer*. After enrolling the key, reboot and at the next boot, the live environment will successfully boot.

## Enrolling Option ROM digests

[Option ROMs](https://en.wikipedia.org/wiki/Option_ROM) (OpROMs), i.e. device firmware that is executed during boot, must be signed for Secure Boot otherwise the devices will not be initialized. Typically OpROMs are signed with the Microsoft 3rd Party UEFI CA certificate which may prevent implementing Secure Boot with only your own keys. To solve this, the SHA256 digests of OpROMs can be enrolled instead.

> **Warning:** Preventing essential devices from initializing by removing the Microsoft 3rd Party UEFI CA certificate can end up bricking hardware on some machines, including laptops, making it impossible to get into the firmware settings to rectify the situation.

On systems with a [TPM](../../Trusted_Platform_Module.md), it is possible to acquire Option ROM SHA256 digests from the [TPM event log](https://docs.kernel.org/security/tpm/tpm_event_log.html).

[Install](../../Help/Reading.md#installation-of-packages) [tpm2-tools](https://archlinux.org/packages/?name=tpm2-tools) and [digest-to-efi-sig-list](https://aur.archlinux.org/packages/digest-to-efi-sig-list/) (AUR).

Use [tpm2_eventlog(1)](https://man.archlinux.org/man/tpm2_eventlog.1) to read `/sys/kernel/security/tpm0/binary_bios_measurements` and look for the digests of `BOOT_SERVICES_DRIVER`.[\[12\]](https://github.com/Foxboron/sbctl/wiki/FAQ#option-rom)

For example:

`# tpm2_eventlog /sys/kernel/security/tpm0/binary_bios_measurements`
```
...
- EventNum: 9
  PCRIndex: 2
  EventType: EV_EFI_BOOT_SERVICES_DRIVER
  DigestCount: 1
  Digests:
  - AlgorithmId: sha256
    Digest: "0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef"
...
- EventNum: 10
  PCRIndex: 2
  EventType: EV_EFI_BOOT_SERVICES_DRIVER
  DigestCount: 1
  Digests:
  - AlgorithmId: sha256
    Digest: "fedcba9876543210fedcba9876543210fedcba9876543210fedcba9876543210"
...
```

This will print an easy to parse list of digests:

```
# tpm2_eventlog /sys/kernel/security/tpm0/binary_bios_measurements | grep -o 'Digest: "[a-f0-9]\{64\}"' | sed 's/Digest: "//;s/"$//'
```

Use [digest-to-efi-sig-list](https://aur.archlinux.org/packages/digest-to-efi-sig-list/) (AUR) to create an EFI signature list for each OpROM digest you find:

```
$ digest-to-efi-sig-list 0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef OpROM1.esl
$ digest-to-efi-sig-list fedcba9876543210fedcba9876543210fedcba9876543210fedcba9876543210 OpROM2.esl
```

In case you have multiple OpROMs, combine their EFI signature lists into one so that it could be signed as a single file:

```
$ cat OpROM1.esl OpROM2.esl > OpROM.esl
```

You could use a [bash script like this](https://gist.github.com/Strykar/5d57145962bb1bcc00ef52f380697e55) if you have a lot of digests.

Sign the EFI signature list for appending to the Signature Database:

```
$ sign-efi-sig-list -a -g "$(< GUID.txt)" -k KEK.key -c KEK.crt db OpROM.esl OpROM.auth
```

[Enroll it](implementing-secure-boot.md#enrolling-keys-in-firmware).

The final and most dangerous step is to remove Microsoft 3rd Party UEFI CA certificate from the Signature Database and see if the system still boots and all devices still work.

## Signing with TPM sealed keys

The keys used for signing EFI binaries can be sealed to a [TPM](../../Trusted_Platform_Module.md) by using the [OpenSSL provider for TPM2](../../Trusted_Platform_Module.md#openssl). [Install](../../Help/Reading.md#installation-of-packages) the [tpm2-openssl](https://archlinux.org/packages/?name=tpm2-openssl) package.

When generating the keys, add `-provider tpm2 -provider default -propquery '?provider=tpm2'` to the [openssl-req(1ssl)](https://man.archlinux.org/man/openssl-req.1ssl) commands. Make sure your TPM supports the desired RSA bit size, because not all TPMs support 4096 bit RSA keys. For example:

```
$ openssl req -provider tpm2 -provider default -propquery '?provider=tpm2' -newkey rsa:3072 -noenc -keyout PK.key -new -x509 -sha256 -days 3650 -subj "/CN=my Platform Key/" -out PK.crt
```

Alternatively, create a OpenSSL configuration file and use the `OPENSSL_CONF` [environment variable](../../Environment_variables.md) when invoking OpenSSL commands:

`/etc/ssl/openssl-tpm2.cnf`
```
.include = /etc/ssl/openssl.cnf

[openssl_init]
providers = provider_sect

[provider_sect]
default = default_sect
tpm2 = tpm2_sect

[default_sect]
activate = 1

[tpm2_sect]
activate = 1

[cms]
default_md = sha256
md = sha256
digest = sha256
```

```
$ OPENSSL_CONF=/etc/ssl/openssl-tpm2.cnf openssl req -newkey rsa:3072 -noenc -keyout PK.key -new -x509 -sha256 -days 3650 -subj "/CN=my Platform Key/" -out PK.crt
```

To sign EFI binaries, use the appropriate option to specify a OpenSSL provider for each signing tool.

[sbsign(1)](https://man.archlinux.org/man/sbsign.1) does not have an option for choosing a OpenSSL provider, so you must use the `OPENSSL_CONF` environment variable with the above custom configuration files instead. For example:

```
# OPENSSL_CONF=/etc/ssl/openssl-tpm2.cnf sbsign --key db.key --cert db.crt --output esp/EFI/BOOT/BOOTx64.EFI esp/EFI/BOOT/BOOTx64.EFI
```

In shell scripts, you can add `export OPENSSL_CONF=/etc/ssl/openssl-tpm2.cnf` near the start of the file.

For [systemd-sbsign(1)](https://man.archlinux.org/man/systemd-sbsign.1), use the `--private-key-source=provider:tpm2` option. For example:

```
# /usr/lib/systemd/systemd-sbsign --output=esp/EFI/BOOT/BOOTx64.EFI --private-key=db.key --certificate=db.crt --private-key-source=provider:tpm2 sign esp/EFI/BOOT/BOOTx64.EFI
```
