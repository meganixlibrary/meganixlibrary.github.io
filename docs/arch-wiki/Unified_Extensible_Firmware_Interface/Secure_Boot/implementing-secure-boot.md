---
title: "Unified Extensible Firmware Interface/Secure Boot: Implementing Secure Boot"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Unified_Extensible_Firmware_Interface/Secure_Boot#Implementing_Secure_Boot"
license: "GFDL-1.3-or-later"
aliases: ["Secure Boot"]
categories: ["Boot process"]
revision: 888685
updated: "2026-10-25"
part_of: "Unified_Extensible_Firmware_Interface/Secure_Boot.md"
---

# Unified Extensible Firmware Interface/Secure Boot: Implementing Secure Boot

There are certain conditions making for an ideal setup of *Secure boot*:

1. UEFI considered mostly trusted (despite having some well known [criticisms](https://en.wikipedia.org/wiki/Unified_Extensible_Firmware_Interface#Criticism) and vulnerabilities[\[1\]](https://www.uefi.org/sites/default/files/resources/UEFI%20Firmware%20-%20Security%20Concerns%20and%20Best%20Practices.pdf)) and necessarily [protected by a strong password](protecting-secure-boot.md)
2. Default manufacturer/third party keys are not in use, as they have been shown to weaken the security model of Secure Boot by a great margin[\[2\]](https://habr.com/ru/post/446238/) [\[3\]](https://www.zdnet.com/article/lenovo-patches-uefi-vulnerabilities-impacting-millions-of-device-users-worldwide/) [\[4\]](https://hivesecurity.gitlab.io/blog/forgotten-uefi-shims-secure-boot-bypass/)
3. UEFI directly loads a user-signed [EFI boot stub](../../EFI_boot_stub.md)-compatible [unified kernel image](../../Unified_kernel_image.md) (no boot manager), including microcode (if applicable) and initramfs so as to maintain throughout the boot process the chain of trust established by Secure Boot and reduce the attack surface
4. Use of [full drive encryption](../../Dm-crypt/Encrypting_an_entire_system.md), so that the tools and files involved in the kernel image creation and signing process cannot be accessed and tampered with by someone having physical access to the machine.
5. Some further improvements may be obtained by using a [TPM](../../Trusted_Platform_Module.md).

A simple and fully self-reliant setup is described in [#Using your own keys](implementing-secure-boot.md#using-your-own-keys), while [#Using a signed boot loader](implementing-secure-boot.md#using-a-signed-boot-loader) makes use of intermediate tools signed by a third-party.

Using the [GRUB](../../GRUB.md) boot loader requires extra steps before enabling secure boot, see [GRUB#Secure Boot support](../../GRUB/uefi-systems.md#secure-boot-support) for details.

> **Note:** Versions \<6.17 of the [kernel_lockdown(7)](https://man.archlinux.org/man/kernel_lockdown.7) man page incorrectly state that "[lockdown](../../Security/kernel-hardening.md#kernel-lockdown-mode) will be automatically enabled if the system boots in EFI Secure Boot mode". This is not the behaviour of the upstream kernel, nor Arch's packaged [kernels](../../Kernel.md).

## Using your own keys

> **Warning:** Replacing the hardware platform's keys with your own can end up bricking devices on some machines, including laptops, making it impossible to get into the firmware settings to rectify the situation. This is due to the fact that some device (e.g GPU) firmware ([OpROMs](https://en.wikipedia.org/wiki/OpROM)), that get executed during boot, [are signed using Microsoft 3rd Party UEFI CA certificate](implementing-secure-boot.md#dual-booting-with-microsoft-windows) or vendor certificates. This is the case in many [Lenovo Thinkpad X, P and T series laptops](https://forums.lenovo.com/t5/Other-Linux-Discussions/Reports-of-custom-secure-boot-keys-bricking-recent-X-P-and-T-series-laptops/m-p/5105571), as well as ASUS TUF Gaming laptops.

Secure Boot implementations use these keys:

- **Platform Key (PK)**: Top-level key.
- **Key Exchange Key (KEK)**: Keys used to sign Signatures Database and Forbidden Signatures Database updates.
- **Signature Database (db)**: Contains keys and/or hashes of allowed EFI binaries.
- **Forbidden Signatures Database (dbx)**: Contains keys and/or hashes of denylisted EFI binaries.

See [The Meaning of all the UEFI Keys](https://blog.hansenpartnership.com/the-meaning-of-all-the-uefi-keys/) for a more detailed explanation.

To use Secure Boot you need at least **PK**, **KEK** and **db** keys. While you can add multiple KEK, db and dbx certificates, only one Platform Key is allowed.

Once Secure Boot is in "User Mode" keys can only be updated by signing the update (using *sign-efi-sig-list*) with a higher level key. Platform key can be signed by itself.

### Determine OpROM signature

Use the following steps to check if you have any signed OpROM.

List all of your devices with OpROM:

`$ find /sys/devices/ -name rom`
```
/sys/devices/pci0000:80/0000:80:01.0/0000:81:00.0/rom
 ...
```

This shows an example of Intel DC SSD with signed EFI ROM. Repeat the following steps for each device.

`$ lspci -s 81:00.0`
```
81:00.0 Non-Volatile memory controller: Intel Corporation PCIe Data Center SSD (rev 01)
```

Enable its ROM resource and attempt to read it:

```
# echo 1 > /sys/devices/pci0000:80/0000:80:01.0/0000:81:00.0/rom
# cat /sys/devices/pci0000:80/0000:80:01.0/0000:81:00.0/rom > ~/intel_ssd.rom
# echo 0 > /sys/devices/pci0000:80/0000:80:01.0/0000:81:00.0/rom
```

> **Note:** If `cat` fails with an I/O error, check the kernel log with `journalctl -ke` for `Invalid PCI ROM header signature` messages. Only devices for which an OpROM is actually present and used need to be considered for the steps below.

Retrieve and compile TianoCore's [EDK II Tools](https://github.com/tianocore/edk2.git):

```
$ make -C BaseTools
```

Parse ROM file:

`$ ./BaseTools/Source/C/bin/EfiRom -d ~/intel_ssd.rom`
```
Image 1 -- Offset 0x0
  ROM header contents
    Signature              0xAA55
    PCIR offset            0x001C
    Signature               PCIR
    Vendor ID               0x8086
    Device ID               0x0953
    Length                  0x001C
    Revision                0x0003
    DeviceListOffset        0x00
    Class Code              0x000000
    Image size              0x6A00
    Code revision:          0x0000
    MaxRuntimeImageLength   0x00
    ConfigUtilityCodeHeaderOffset 0x00
    DMTFCLPEntryPointOffset 0x00
    Indicator               0x80   (last image)
    Code type               0x03   (EFI image)
  EFI ROM header contents
    EFI Signature          0x0EF1
    Compression Type       0x0001 (compressed)
    Machine type           0x8664 (X64)
    Subsystem              0x000B (EFI boot service driver)
    EFI image offset       0x0038 (@0x38)
```

It indicates that the OpROM has a compressed EFI image at offset 0x0038 of Image 1 at Offset 0x0.

Get the EFI section:

```
$ dd if=intel_ssd.rom ibs=1 skip=$(( 0x00 + 0x38 )) of=intel_ssd.rom.efi.compressed
```

Decompress the image:

```
$ ./BaseTools/Source/C/bin/TianoCompress -d --uefi -v ~/intel_ssd.rom.efi.compressed -o ~/intel_ssd.rom.efi
```

`$ file ../intel_ssd.rom.efi`
```
../intel_ssd.rom.efi: PE32+ executable for EFI (boot service driver), x86-64, 6 sections
```

Examine the signatures with [sbsigntools](https://archlinux.org/packages/?name=sbsigntools) and you can see it is signed with Microsoft's DB certs:

`$ sbverify --list ~/intel_ssd.rom.efi`
```
signature 1
image signature issuers:
 - /C=US/ST=Washington/L=Redmond/O=Microsoft Corporation/CN=Microsoft Corporation UEFI CA 2011
image signature certificates:
 - subject: /C=US/ST=Washington/L=Redmond/O=Microsoft Corporation/OU=MOPR/CN=Microsoft Windows UEFI Driver Publisher
   issuer:  /C=US/ST=Washington/L=Redmond/O=Microsoft Corporation/CN=Microsoft Corporation UEFI CA 2011
 - subject: /C=US/ST=Washington/L=Redmond/O=Microsoft Corporation/CN=Microsoft Corporation UEFI CA 2011
   issuer:  /C=US/ST=Washington/L=Redmond/O=Microsoft Corporation/CN=Microsoft Corporation Third Party Marketplace Root
```

> **Warning:** To avoid soft bricking your device, if you find yourself with a graphics card with signed ROM, make sure your Secure Boot DB retains the necessary issuers after enrolling your own keys.

### Backing up current variables

Before creating new keys and modifying EFI variables, it is advisable to backup the current variables, so that they may be restored in case of error.

[Install](../../Help/Reading.md#installation-of-packages) the [efitools](https://archlinux.org/packages/?name=efitools) package, then run the following commands to backup all four of the principal Secure Boot variables:

```
$ for var in PK KEK db dbx ; do efi-readvar -v $var -o old_${var}.esl ; done
```

If you perform this command on a new computer or motherboard, the variables you extract will most likely be the ones provided by Microsoft.

### Putting firmware in "Setup Mode"

Secure Boot is in Setup Mode when the Platform Key is removed. To put firmware in Setup Mode, enter firmware setup utility and find an option to delete or clear certificates. How to enter the setup utility is described in [#Before booting the OS](checking-secure-boot-status.md#before-booting-the-os).

### Assisted process with systemd

As of v257, you can easily set up Secure Boot with [systemd](../../Systemd.md) and [systemd-boot](../../Systemd-boot.md). Install [systemd-ukify](https://archlinux.org/packages/?name=systemd-ukify).

> **Note:** This method does not include Microsoft's certificates. See [#Enrolling Option ROM digests](tips-and-tricks.md#enrolling-option-rom-digests) and [#Dual booting with other operating systems](../Secure_Boot.md).

First set up your desired configuration as in [Unified kernel image#ukify](../../Unified_kernel_image.md#ukify-1) (you can use the template from `/usr/lib/kernel/uki.conf`), then generate your signing keys:

```
# ukify genkey --config /etc/kernel/uki.conf
Using config file: /etc/kernel/uki.conf
Writing SecureBoot private key to /etc/kernel/secure-boot-private-key.pem
Writing SecureBoot certificate to /etc/kernel/secure-boot-certificate.pem
```

> **Tip:** [kernel-install](../../Kernel-install.md) will automatically use this configuration to sign [UKIs](../../Unified_kernel_image.md).

Sign the boot loader with the newly created keys (see [systemd-boot#Signing for Secure Boot](../../Systemd-boot.md#signing-for-secure-boot) for automation):

```
# /usr/lib/systemd/systemd-sbsign sign \
--private-key /etc/kernel/secure-boot-private-key.pem \
--certificate /etc/kernel/secure-boot-certificate.pem \
--output /usr/lib/systemd/boot/efi/systemd-bootx64.efi.signed \
/usr/lib/systemd/boot/efi/systemd-bootx64.efi
```

Next, configure the [ESP](../../EFI_system_partition.md) for auto-enrollment:

```
# bootctl install --secure-boot-auto-enroll yes \
--certificate /etc/kernel/secure-boot-certificate.pem \
--private-key /etc/kernel/secure-boot-private-key.pem
```

This installs (or updates) the signed [systemd-boot](../../Systemd-boot.md) boot loader to the [ESP](../../EFI_system_partition.md), and creates three files `PK.auth`, `KEK.auth` and `db.auth` in `esp/loader/keys/auto/`. No separate platform or key exchange keys are generated, instead the signing key is enrolled at all three levels.

Finally, set `secure-boot-enroll force` in `esp/loader/loader.conf`, and reboot to enroll the keys in the firmware. See [loader.conf(5)](https://man.archlinux.org/man/loader.conf.5).

### Assisted process with sbctl

[sbctl](https://github.com/Foxboron/sbctl) is a user-friendly way of setting up secure boot and signing files.

> **Note:** sbctl does not work with all hardware. How well it will work depends on the manufacturer.

To use it, [install](../../Help/Reading.md#installation-of-packages) [sbctl](https://archlinux.org/packages/?name=sbctl). See also the [upstream README](https://github.com/Foxboron/sbctl#sbctl---secure-boot-manager) and [sbctl(8)](https://man.archlinux.org/man/sbctl.8).

#### Using sbctl with GRUB

See [GRUB#Secure Boot support](../../GRUB/uefi-systems.md#secure-boot-support) for instructions.

#### Creating and enrolling keys

Before starting, go to your firmware settings and set secure boot mode to [Setup mode](implementing-secure-boot.md#putting-firmware-in-setup-mode). This is different for each device: see [sbctl(8) § USAGE](https://man.archlinux.org/man/sbctl.8#USAGE).

Once you log back in, check the secure boot status:

```
$ sbctl status
```

You should see that sbctl is not installed and secure boot is disabled.

Then create your custom secure boot keys:

```
# sbctl create-keys
```

Enroll your keys, with Microsoft's and your OEM's keys, to the UEFI:

```
# sbctl enroll-keys -m -f
```

> **Warning:** Some firmware is signed and verified with Microsoft's or your OEM's (for example, Framework laptops) keys when secure boot is enabled. Not validating devices could prevent you from upgrading the firmware, boot other applications (especially [Windows](../../Dual_boot_with_Windows.md)), or - in extreme cases - even brick your device. To enroll your keys without enrolling Microsoft's, drop the `-m` option. To enroll without the keys your OEM has built into your PC's firmware, drop the `-f` option. Only do this if you know what you are doing.

Check the secure boot status again:

```
$ sbctl status
```

sbctl should be installed now, but secure boot will not work until the boot files have been signed with the keys you just created.

#### Signing

Check what files need to be signed for secure boot to work:

```
# sbctl verify
```

Now sign all the unsigned files that belong to your Arch installation. Usually the [kernel](../../Kernel.md) and the [boot loader](../../Arch_boot_process.md#boot-loader) need to be signed. For example:

```
# sbctl sign -s /boot/vmlinuz-linux
# sbctl sign -s /boot/EFI/BOOT/BOOTX64.EFI
```

The files that need to be signed will depend on your system's layout, kernel and boot loader. If you have installed 3rd-party tools like [memtest86+-efi](https://archlinux.org/packages/?name=memtest86%2B-efi) or [edk2-shell](https://archlinux.org/packages/?name=edk2-shell), you might want to sign their EFI binaries, too.

Now you are done! Reboot your system and turn secure boot back on in the firmware settings. If the boot loader and OS load, secure boot should be working. Check with:

```
$ sbctl status
```

#### Automatic signing with the pacman hook

sbctl comes with a [pacman hook](https://wiki.archlinux.org/title/Pacman#Hooks) that automatically signs all new files whenever the [Linux kernel](../../Kernel.md), [systemd](../../Systemd.md) or the [boot loader](../../Arch_boot_process.md#boot-loader) is updated.

> **Tip:** If you use [systemd-boot](../../Systemd-boot.md) and `systemd-boot-update.service`, the [boot loader](../../Arch_boot_process.md#boot-loader) is only updated after a reboot, and the sbctl [pacman hook](https://wiki.archlinux.org/title/Pacman#Hooks) will therefore not sign the new file. As a workaround, it can be useful to sign the [boot loader](../../Arch_boot_process.md#boot-loader) directly in `/usr/lib/`, as `bootctl install` and `update` will automatically recognize and copy *.efi.signed* files to the [ESP](../../EFI_system_partition.md) if present, instead of the normal *.efi* file. See [bootctl(1)](https://man.archlinux.org/man/bootctl.1).
> ```
> # sbctl sign -s -o /usr/lib/systemd/boot/efi/systemd-bootx64.efi.signed /usr/lib/systemd/boot/efi/systemd-bootx64.efi
> ```

### Manual process

#### Install efitools

Nearly all of the following sections require you to [install](../../Help/Reading.md#installation-of-packages) the [efitools](https://archlinux.org/packages/?name=efitools) package.

#### Creating keys

You will need private keys and certificates in various formats:

- PEM format private keys (*.key*) for EFI binary and EFI signature list signing.
- PEM format certificates (*.crt*) for [sbsign(1)](https://man.archlinux.org/man/sbsign.1), [sbvarsign(1)](https://man.archlinux.org/man/sbvarsign.1) and [sign-efi-sig-list(1)](https://man.archlinux.org/man/sign-efi-sig-list.1).
- DER format certificates (*.cer*) for firmware.
- Certificates in an EFI Signature List (*.esl*) for [sbvarsign(1)](https://man.archlinux.org/man/sbvarsign.1), [efi-updatevar(1)](https://man.archlinux.org/man/efi-updatevar.1), *KeyTool* and firmware.
- Certificates in an EFI Signature List with an authentication header (*.auth*) (i.e. a signed certificate update file) for [efi-updatevar(1)](https://man.archlinux.org/man/efi-updatevar.1), *sbkeysync*, *KeyTool* and firmware.

Create a [GUID](https://en.wikipedia.org/wiki/Globally_unique_identifier) for owner identification:

```
$ uuidgen --random > GUID.txt
```

Platform key:

```
$ openssl req -newkey rsa:4096 -noenc -keyout PK.key -new -x509 -sha256 -days 3650 -subj "/CN=my Platform Key/" -out PK.crt
$ openssl x509 -outform DER -in PK.crt -out PK.cer
$ cert-to-efi-sig-list -g "$(< GUID.txt)" PK.crt PK.esl
$ sign-efi-sig-list -g "$(< GUID.txt)" -k PK.key -c PK.crt PK PK.esl PK.auth
```

Sign an empty file to allow removing Platform Key when in "User Mode":

```
$ sign-efi-sig-list -g "$(< GUID.txt)" -c PK.crt -k PK.key PK /dev/null noPK.auth
```

Key Exchange Key:

```
$ openssl req -newkey rsa:4096 -noenc -keyout KEK.key -new -x509 -sha256 -days 3650 -subj "/CN=my Key Exchange Key/" -out KEK.crt
$ openssl x509 -outform DER -in KEK.crt -out KEK.cer
$ cert-to-efi-sig-list -g "$(< GUID.txt)" KEK.crt KEK.esl
$ sign-efi-sig-list -g "$(< GUID.txt)" -k PK.key -c PK.crt KEK KEK.esl KEK.auth
```

Signature Database key:

```
$ openssl req -newkey rsa:4096 -noenc -keyout db.key -new -x509 -sha256 -days 3650 -subj "/CN=my Signature Database key/" -out db.crt
$ openssl x509 -outform DER -in db.crt -out db.cer
$ cert-to-efi-sig-list -g "$(< GUID.txt)" db.crt db.esl
$ sign-efi-sig-list -g "$(< GUID.txt)" -k KEK.key -c KEK.crt db db.esl db.auth
```

##### Helper script

A helper/convenience script is offered by the author of the reference page on this topic[\[5\]](https://www.rodsbooks.com/efi-bootloaders/controlling-sb.html#creatingkeys) (requires [python](../../Python.md)). A mildly edited version is also packaged as [sbkeys](https://aur.archlinux.org/packages/sbkeys/) (AUR).

In order to use it, simply create a folder in a secure location (e.g. `/etc/efi-keys/` if later use of [sbupdate-git](https://aur.archlinux.org/packages/sbupdate-git/) (AUR) to automate unified kernel image creation and signing is planned) and run it:

```
# mkdir /etc/efi-keys
# cd !$
# curl -L -O https://www.rodsbooks.com/efi-bootloaders/mkkeys.sh
# chmod +x mkkeys.sh
# ./mkkeys.sh
Enter a Common Name to embed in the keys, e.g. "Secure Boot"
```

This will produce the required files in different formats.

#### Enrolling keys in firmware

Use one of the following methods to enroll **db**, **KEK** and **PK** certificates.

> **Tip:** As the **dbx** (forbidden signatures db) is empty, it can be safely left out in the following instructions.

> **Warning:** Enrolling Platform Key sets Secure Boot in "User Mode", leaving "Setup Mode", so it should be enrolled last in sequence.

##### Using sbkeysync

Install [sbsigntools](https://archlinux.org/packages/?name=sbsigntools). Create a directory `/etc/secureboot/keys` with the following directory structure -

```
/etc/secureboot/keys
├── db
├── dbx
├── KEK
└── PK
```

For example using:

```
# mkdir -p /etc/secureboot/keys/{db,dbx,KEK,PK}
```

Then copy each of the *.auth* files that were generated earlier into their respective locations (for example, `PK.auth` into `/etc/secureboot/keys/PK` and so on).

If you want to verify the changes `sbkeysync` will make to the system's UEFI keystore, use:

```
# sbkeysync --keystore /etc/secureboot/keys --pk --dry-run --verbose
```

Finally, use `sbkeysync` to enroll your keys.

```
# sbkeysync --keystore /etc/secureboot/keys --verbose
# sbkeysync --keystore /etc/secureboot/keys --verbose --pk
```

> **Tip:**
> - If `sbkeysync` returns write errors, first run `chattr -i /sys/firmware/efi/efivars/{PK,KEK,db}*` prior to issuing commands with `sbkeysync` to temporarily change file attributes, enabling writing of the EFI keys within the `efivars` directory. See [chattr(1)](https://man.archlinux.org/man/chattr.1).
> - If you get a `permission denied` error for `PK.auth`, you can enroll it with command `efi-updatevar -f /etc/secureboot/keys/PK/PK.auth PK`.
> - If this fails, it might be due to the firmware locking BIOS settings. On Dell or Lenovo systems, you may need to reset the BIOS password. See the [sysfs firmware authentication documentation](https://docs.kernel.org/admin-guide/abi-testing.html#abi-sys-class-firmware-attributes-authentication).
>
> On Lenovo systems:
> ```
> # cat > /sys/class/firmware-attributes/thinklmi/authentication/Admin/current_password
> my-super-secret-password
> ^D
> ```
>
> On Dell systems:
> ```
> # cat > /sys/class/firmware-attributes/dell-wmi-sysman/authentication/Admin/current_password
> my-super-secret-password
> ^D
> ```
>
> and try again.

On next boot the UEFI should be back in User Mode and enforcing Secure Boot policy.

##### Using firmware setup utility

Copy all `*.cer`, `*.esl`, `*.auth` files (**except** the `noPK.auth` file!) to a [FAT](../../FAT.md) formatted file system (you can use [EFI system partition](../../EFI_system_partition.md)).

> **Warning:** **Do not** copy the `noPK.auth` file to the [EFI system partition](../../EFI_system_partition.md) (ESP) of your PC! If you do this, and someone e.g. steals your PC, this person can delete the personal Platform Key in the UEFI Secure Boot firmware again, turn on "Setup Mode" on your PC again and replace your Secure Boot Keys (PK, KEK, db, dbx) with their own Platform Key, thereby defeating the whole purpose of UEFI Secure Boot. Only you should be able to replace the Platform Key, so only you should have access to the `noPK.auth` file. Therefore keep the `noPK.auth` file in a secret, safe place where only you have access to. A safe place for the noPK.auth file are:
> - an external USB stick with an [EFI system partition](../../EFI_system_partition.md) when using `KeyTool`. Unfortunately, `KeyTool` can only read files from unencrypted storage.
> - [encrypted storage on your PC](../../Data-at-rest_encryption.md) when using `sbkeysync`.
>
> The [EFI system partition](../../EFI_system_partition.md) of your PC must not be encrypted according to the UEFI specifications and can be mounted and read on another PC (if your PC is stolen and if the hard drive is taken out and connected to another PC). Copying the `noPK.auth` file to the ESP of your PC and deleting it afterwards is also not advisable, because deleted files on the FAT32 [EFI system partition](../../EFI_system_partition.md) [can be recovered with tools like PhotoRec](../../File_recovery.md#testdisk-and-photorec).

Launch firmware setup utility and enroll **db**, **KEK** and **PK** certificates. Firmwares have various different interfaces, see [Replacing Keys Using Your Firmware's Setup Utility](https://www.rodsbooks.com/efi-bootloaders/controlling-sb.html#setuputil) for example how to enroll keys.

If the used tool supports it prefer using *.auth* and *.esl* over *.cer*.

##### Using KeyTool

> **This article or section is out of date.** **Reason:** [efitools](https://archlinux.org/packages/?name=efitools) 1.9.2-6 does not ship EFI binaries anymore. This has been raised with the maintainer(s) in [archlinux/packaging/packages/efitools#3](https://gitlab.archlinux.org/archlinux/packaging/packages/efitools/-/issues/3). (Discuss in [Talk:Unified Extensible Firmware Interface/Secure Boot](https://wiki.archlinux.org/title/Talk:Unified_Extensible_Firmware_Interface/Secure_Boot))

`KeyTool.efi` is in [efitools](https://archlinux.org/packages/?name=efitools) package, copy it to ESP. To use it after enrolling keys, sign it with `sbsign`.

```
# sbsign --key db.key --cert db.crt --output esp/KeyTool-signed.efi /usr/share/efitools/efi/KeyTool.efi
```

Launch `KeyTool-signed.efi` using firmware setup utility, boot loader or [UEFI Shell](../../Unified_Extensible_Firmware_Interface.md#uefi-shell) and enroll keys.

See [Replacing Keys Using KeyTool](https://www.rodsbooks.com/efi-bootloaders/controlling-sb.html#keytool) for explanation of KeyTool menu options.

##### Using systemd-boot

[systemd-boot](../../Systemd-boot.md) can be used to enroll keys. To enroll keys, copy the `db.auth`, `KEK.auth` and `PK.auth` to the special folder on the ESP:

```
# cp db.auth KEK.auth PK.auth esp/loader/keys/NAME/
```

Where *NAME* can be any unique name you assign, such as `MYKEYS`.

After copying the keys and enabling the Secure Boot setup mode a new entry would appear in the boot menu that would read `Enroll Secure Boot keys: MYKEYS`. Activating this entry would enroll the Secure Boot keys.

#### Signing EFI binaries

When *Secure Boot* is active (i.e. in "User Mode"), only signed EFI binaries (e.g. applications, [drivers](../../Unified_Extensible_Firmware_Interface.md#uefi-drivers), [unified kernel images](../../Unified_kernel_image.md)) can be launched.

##### With sbsigntools

Install [sbsigntools](https://archlinux.org/packages/?name=sbsigntools) to sign EFI binaries with [sbsign(1)](https://man.archlinux.org/man/sbsign.1).

> **Tip:**
> - To check if a binary is signed and list its signatures use `sbverify --list /path/to/binary`.
> - The [rEFInd](../../REFInd.md) boot manager's `refind-install` script can sign rEFInd EFI binaries and copy them together with the db certificates to the ESP. See [rEFInd#Using your own keys](../../REFInd.md#using-your-own-keys) for instructions.

> **Note:** If running *sbsign* without `--output` the resulting file will be `filename.signed`. See [sbsign(1)](https://man.archlinux.org/man/sbsign.1) for more information.

To sign your kernel and boot manager use *sbsign*, e.g.:

```
# sbsign --key db.key --cert db.crt --output /boot/vmlinuz-linux /boot/vmlinuz-linux
# sbsign --key db.key --cert db.crt --output esp/EFI/BOOT/BOOTx64.EFI esp/EFI/BOOT/BOOTx64.EFI
```

> **Warning:** Signing kernel only will not protect the initramfs from tampering. See [Unified kernel image](../../Unified_kernel_image.md) to know how to produce a combined image that you can then manually sign with *sbsign*.

##### Signing the kernel with a mkinitcpio post hook

You can also use a [mkinitcpio post hook](../../Mkinitcpio.md#post-hooks) to sign the kernel when the initramfs gets generated.

[Create](../../Help/Reading.md#append-add-create-edit) the following file an make it [executable](../../Help/Reading.md#make-executable):

`/etc/initcpio/post/kernel-sbsign`
```
#!/usr/bin/env bash

kernel="$1"
[[ -n "$kernel" ]] || exit 0

# use already installed kernel if it exists
[[ ! -f "$KERNELDESTINATION" ]] || kernel="$KERNELDESTINATION"

keypairs=(/path/to/db.key /path/to/db.crt)

for (( i=0; i<${#keypairs[@]}; i+=2 )); do
    key="${keypairs[$i]}" cert="${keypairs[(( i + 1 ))]}"
    if ! sbverify --cert "$cert" "$kernel" &>/dev/null; then
        sbsign --key "$key" --cert "$cert" --output "$kernel" "$kernel"
    fi
done
```

Replace `/path/to/db.key` and `/path/to/db.crt` with the paths to the key pair you want to use for signing the kernel.

If you are using systemd-boot, there is a [dedicated pacman hook](../../Systemd-boot.md#automatic-update) doing this task semi-automatically.

##### Signing unified kernel images with a mkinitcpio post hook

See [Unified kernel image#Signing the UKIs for Secure Boot](../../Unified_kernel_image.md#signing-the-ukis-for-secure-boot).

#### Fully automated unified kernel generation and signing with sbupdate

> **This article or section is out of date.** **Reason:** *sbupdate* [upstream repository](https://github.com/andreyv/sbupdat) \[[dead link](https://en.wikipedia.org/wiki/Wikipedia:Link_rot) 2024-07-30—HTTP 404\] has been archived as of August 2023. Moreover, it was created long before [mkinitcpio](../../Mkinitcpio.md) and other [initramfs](../../Arch_boot_process.md#initramfs) generators acquired the ability to generate [unified kernel images](../../Unified_kernel_image.md), providing much appreciated ease to this formerly cumbersome process. Nowadays, consider using instead the [#Assisted process with sbctl](implementing-secure-boot.md#assisted-process-with-sbctl). (Discuss in [Talk:Unified Extensible Firmware Interface/Secure Boot](https://wiki.archlinux.org/title/Talk:Unified_Extensible_Firmware_Interface/Secure_Boot))

[sbupdate](https://github.com/andreyv/sbupdate) is a tool made specifically to automate unified kernel image generation and signing on Arch Linux. It handles installation, removal and updates of kernels through [pacman hooks](https://wiki.archlinux.org/title/Pacman#Hooks).

Install [sbupdate-git](https://aur.archlinux.org/packages/sbupdate-git/) (AUR) and configure it following the instructions given on the project's homepage.[\[6\]](https://github.com/andreyv/sbupdate#sbupdate)

> **Tip:** If using [systemd-boot](../../Systemd-boot.md), set `OUT_DIR="EFI/Linux"` to get your signed kernel images directly recognized without needing configuration. See [systemd-boot(7) § FILES](https://man.archlinux.org/man/systemd-boot.7#FILES) and [systemd-boot#Adding loaders](../../Systemd-boot.md#adding-loaders).

Once configured, simply run `sbupdate` as root for first-time image generation.

> **Note:** *sbupdate* output often contains errors such as `warning: data remaining[26413568 vs 26423180]: gaps between PE/COFF sections?`. Those are harmless and can be safely ignored.[\[7\]](https://github.com/andreyv/sbupdate/issues/30)

### Updating keys

Once Secure Boot is in "User Mode" any changes to KEK, db and dbx need to be signed with a higher level key.

For example, if you wanted to replace your db key with a new one:

1. [Create the new key](implementing-secure-boot.md#creating-keys),
2. Convert it to EFI Signature List,
3. Sign the EFI Signature List,
4. Enroll the signed certificate update file.

```
$ cert-to-efi-sig-list -g "$(< GUID.txt)" new_db.crt new_db.esl
$ sign-efi-sig-list -g "$(< GUID.txt)" -k KEK.key -c KEK.crt db new_db.esl new_db.auth
```

If instead of replacing your db key, you want to **add** another one to the Signature Database, you need to use the option `-a` (see [sign-efi-sig-list(1)](https://man.archlinux.org/man/sign-efi-sig-list.1)):

```
$ sign-efi-sig-list -a -g "$(< GUID.txt)" -k KEK.key -c KEK.crt db new_db.esl new_db.auth
```

When `new_db.auth` is created, [enroll it](implementing-secure-boot.md#enrolling-keys-in-firmware).

### Dual booting with Microsoft Windows

> **This article or section needs expansion.** **Reason:** Is it possible to boot Windows by signing its boot loader with a [custom key](implementing-secure-boot.md#creating-keys)? (Discuss in [Talk:Unified Extensible Firmware Interface/Secure Boot#Booting Windows with custom bootloader signature](https://wiki.archlinux.org/title/Talk:Unified_Extensible_Firmware_Interface/Secure_Boot#Booting_Windows_with_custom_bootloader_signature))

It is usually **not** possible to boot Windows by signing its boot loader (`EFI/Microsoft/Boot/bootmgfw.efi`) with a [custom, personal key](implementing-secure-boot.md#creating-keys) with Secure Boot Mode enabled, without enrolling the "Microsoft Windows Production PCA 2011" key in the UEFI Secure Boot variables:

- if `bootmgfw.efi` contains a signature **both** from the "Microsoft Windows Production PCA 2011" **and** from your own Secure Boot db key (so **two signatures**), then UEFI firmware implementations like *INSYDE Corp. 4096.01 (UEFI Version 2.31, Version F.70, Release Date: 07/18/2016, BIOS Revision 15.112, Firmware Revision: 29.66)* will not launch `bootmgfw.efi` and will throw a security violation error (**`Selected boot image did not authenticate. Press ENTER to continue.`**): UEFI firmware implementation like this can probably only read the **first** signature - not the **second** one. Only the certificate for the second signature is enrolled in the UEFI Secure Boot variables, so the Secure Boot verification fails.
- if the "Microsoft Windows Production PCA 2011" signature from the `bootmgfw.efi` file is stripped/removed, and only a signature from your own Secure Boot db key is added to the file, then UEFI will launch the file - but Windows will launch a recovery/repair environment: Windows complains that the Windows installation is broken (because the "Microsoft Windows Production PCA 2011" signature on `bootmgfw.efi` file is missing).

So to [dual boot with Windows](../../Dual_boot_with_Windows.md) when you deleted Microsoft certificates built-in into your platform:

- you either have to add the hash of `bootmgfw.efi` to the list of allowed hashes in the `db` variable; and you have to update the `db` variable every time a Windows Update changes `bootmgfw.efi`. This is very tedious, error-prone and not supported by Microsoft; and for example BitLocker will not work properly anymore with this setup (BitLocker will ask for your recovery password every time to decrypt your Windows partition).
- or you have to add Microsoft's certificates to the UEFI Secure Boot variables [Microsoft has four db certificates and two KEK certificates](https://docs.microsoft.com/en-us/windows-hardware/manufacture/desktop/windows-secure-boot-key-creation-and-management-guidance#14-signature-databases-db-and-dbx):
  - The [Microsoft Windows Production PCA 2011 certificate](https://www.microsoft.com/pkiops/certs/MicWinProPCA2011_2011-10-19.crt) and [Windows UEFI CA 2023](https://www.microsoft.com/pkiops/certs/windows%20uefi%20ca%202023.crt) must be included in the `db` variable in order to allow the Windows Operating System to load.
  - The [Microsoft Corporation UEFI CA 2011 certificate](https://www.microsoft.com/pkiops/certs/MicCorUEFCA2011_2011-06-27.crt) and [Microsoft UEFI CA 2023](https://www.microsoft.com/pkiops/certs/microsoft%20uefi%20ca%202023.crt) a.k.a. the Microsoft 3rd Party UEFI CA certificates should be included in the `db` variable in order to use third-party binaries like UEFI drivers, option ROMs, [shim](https://archlinux.org/packages/?name=shim), etc.
  - The [Microsoft Corporation KEK CA 2011 certificate](https://www.microsoft.com/pkiops/certs/MicCorKEKCA2011_2011-06-24.crt) and [Microsoft Corporation KEK 2K CA 2023](https://www.microsoft.com/pkiops/certs/microsoft%20corporation%20kek%202k%20ca%202023.crt) should be included in the `KEK` variable, in order to "enable revocation of bad images by updating the `dbx` and potentially for updating `db` to prepare for newer Windows signed images". However, Windows will also boot without them.

Create EFI Signature Lists from Microsoft's DER format `db` certificates using Microsoft's GUID (`77fa9abd-0359-4d32-bd60-28f4e78f784b`) and combine them in one file for simplicity:

```
$ sbsiglist --owner 77fa9abd-0359-4d32-bd60-28f4e78f784b --type x509 --output MS_Win_db_2011.esl MicWinProPCA2011_2011-10-19.crt
$ sbsiglist --owner 77fa9abd-0359-4d32-bd60-28f4e78f784b --type x509 --output MS_Win_db_2023.esl 'windows uefi ca 2023.crt'
$ sbsiglist --owner 77fa9abd-0359-4d32-bd60-28f4e78f784b --type x509 --output MS_UEFI_db_2011.esl MicCorUEFCA2011_2011-06-27.crt
$ sbsiglist --owner 77fa9abd-0359-4d32-bd60-28f4e78f784b --type x509 --output MS_UEFI_db_2023.esl 'microsoft uefi ca 2023.crt'
$ cat MS_Win_db_2011.esl MS_Win_db_2023.esl MS_UEFI_db_2011.esl MS_UEFI_db_2023.esl > MS_db.esl
```

Optional (for strict conformity with Microsoft UEFI Secure Boot requirements): Create an EFI Signature List from Microsoft's DER format `KEK` certificates using Microsoft's GUID (`77fa9abd-0359-4d32-bd60-28f4e78f784b`):

```
$ sbsiglist --owner 77fa9abd-0359-4d32-bd60-28f4e78f784b --type x509 --output MS_Win_KEK_2011.esl MicCorKEKCA2011_2011-06-24.crt
$ sbsiglist --owner 77fa9abd-0359-4d32-bd60-28f4e78f784b --type x509 --output MS_Win_KEK_2023.esl 'microsoft corporation kek 2k ca 2023.crt'
$ cat MS_Win_KEK_2011.esl MS_Win_KEK_2023.esl > MS_Win_KEK.esl
```

Sign a `db` variable update with your `KEK`. Use `sign-efi-sig-list` with option `-a` to **add** not replace a `db` certificate:

```
$ sign-efi-sig-list -a -g 77fa9abd-0359-4d32-bd60-28f4e78f784b -k KEK.key -c KEK.crt db MS_db.esl add_MS_db.auth
```

Optional (for strict conformity with Microsoft UEFI Secure Boot requirements): Sign a `KEK` variable update with your `PK`. Use `sign-efi-sig-list` with option `-a` to **add** not replace a `KEK` certificate:

```
$ sign-efi-sig-list -a -g 77fa9abd-0359-4d32-bd60-28f4e78f784b -k PK.key -c PK.crt KEK MS_Win_KEK.esl add_MS_Win_KEK.auth
```

Follow [#Enrolling keys in firmware](implementing-secure-boot.md#enrolling-keys-in-firmware) to enroll `add_MS_db.auth` and for strict conformity with Microsoft UEFI Secure Boot requirements `add_MS_Win_KEK.auth` into the UEFI Secure Boot Database variables.

## Using a signed boot loader

Using a signed boot loader means using a boot loader signed with Microsoft's key. There are two known signed boot loaders: PreLoader and shim. Their purpose is to chainload other EFI binaries (usually [boot loaders](../../Arch_boot_process.md#boot-loader)). Since Microsoft would never sign a boot loader that automatically launches any unsigned binary, PreLoader and shim use an allowlist called Machine Owner Key list, abbreviated MokList. If the SHA256 hash of the binary (Preloader and shim) or key the binary is signed with (shim) is in the MokList they execute it, if not they launch a key management utility which allows enrolling the hash or key.

> **This article or section needs expansion.** **Reason:** The MS UEFI CA 2011 expired in June 2026. Following the expiration, Microsoft has retroactively placed 11 vulnerable Linux shims into dbx.[\[8\]](https://kb.cert.org/vuls/id/616257) A useful tool to mention can be [\[9\]](https://github.com/sei-vsarvepalli/uefi-dbx-audit/) (Discuss in [Talk:Unified Extensible Firmware Interface/Secure Boot](https://wiki.archlinux.org/title/Talk:Unified_Extensible_Firmware_Interface/Secure_Boot))

> **Warning:** What Microsoft calls "Secured-core PCs" do not ship with Microsoft 3rd Party UEFI CA certificate (Microsoft Corporation UEFI CA 2011 or Microsoft UEFI CA 2023) enrolled.[\[10\]](https://docs.microsoft.com/en-us/windows/security/information-protection/secure-the-windows-10-boot-process#secure-boot). The only enrolled DB certificate is the Microsoft Windows Production PCA 2011 certificate which is exclusively used to sign the Windows boot loader.
>
> The enrollment of the Microsoft 3rd Party UEFI CA certificate needs to be enabled in firmware settings to launch EFI binaries and OpROMs signed with this certificate.

### PreLoader

When run, PreLoader tries to launch `loader.efi`. If the hash of `loader.efi` is not in MokList, PreLoader will launch `HashTool.efi`. In HashTool you must enroll the hash of the EFI binaries you want to launch, that means your [boot loader](../../Arch_boot_process.md#boot-loader) (`loader.efi`) and kernel.

> **Note:** Each time you update any of the binaries (e.g. boot loader or kernel) you will need to enroll their new hash.

> **Tip:** The [rEFInd](../../REFInd.md) boot manager's `refind-install` script can copy the rEFInd and PreLoader EFI binaries to the ESP. See [rEFInd#Using PreLoader](../../REFInd.md#using-preloader) for instructions.

#### Set up PreLoader

> **Note:** `PreLoader.efi` and `HashTool.efi` in [efitools](https://archlinux.org/packages/?name=efitools) package are not signed, so their usefulness is limited. You can get a signed `PreLoader.efi` and `HashTool.efi` from [preloader-signed](https://aur.archlinux.org/packages/preloader-signed/) (AUR) or [download them manually](https://blog.hansenpartnership.com/linux-foundation-secure-boot-system-released/).

[Install](../../Help/Reading.md#installation-of-packages) [preloader-signed](https://aur.archlinux.org/packages/preloader-signed/) (AUR) and copy `PreLoader.efi` and `HashTool.efi` to the [boot loader](../../Arch_boot_process.md#boot-loader) directory; for [systemd-boot](../../Systemd-boot.md) use:

```
# cp /usr/share/preloader-signed/{PreLoader,HashTool}.efi esp/EFI/systemd
```

Now copy over the boot loader binary and rename it to `loader.efi`; for [systemd-boot](../../Systemd-boot.md) use:

```
# cp esp/EFI/systemd/systemd-bootx64.efi esp/EFI/systemd/loader.efi
```

Finally, create a new NVRAM entry to boot `PreLoader.efi`:

```
# efibootmgr --unicode --disk /dev/sdX --part Y --create --label "PreLoader" --loader /EFI/systemd/PreLoader.efi
```

Replace `X` with the drive letter and replace `Y` with the partition number of the [EFI system partition](../../EFI_system_partition.md).

This entry should be added to the list as the first to boot; check with the `efibootmgr` command and adjust the boot-order if necessary.

##### Fallback

If there are problems booting the custom NVRAM entry, copy `HashTool.efi` and `loader.efi` to the default loader location booted automatically by UEFI systems:

```
# cp /usr/share/preloader-signed/HashTool.efi esp/EFI/BOOT/
# cp esp/EFI/systemd/systemd-bootx64.efi esp/EFI/BOOT/loader.efi
```

Copy over `PreLoader.efi` and rename it:

```
# cp /usr/share/preloader-signed/PreLoader.efi esp/EFI/BOOT/BOOTx64.EFI
```

For particularly intransigent UEFI implementations, copy `PreLoader.efi` to the default loader location used by Windows systems:

```
# mkdir -p esp/EFI/Microsoft/Boot
# cp /usr/share/preloader-signed/PreLoader.efi esp/EFI/Microsoft/Boot/bootmgfw.efi
```

> **Note:** If dual-booting with Windows, backup the original `bootmgfw.efi` first as replacing it may cause problems with Windows updates.

As before, copy `HashTool.efi` and `loader.efi` to `esp/EFI/Microsoft/Boot/`.

When the system starts with Secure Boot enabled, follow the steps above to enroll `loader.efi` and `/vmlinuz-linux` (or whichever kernel image is being used).

#### How to use while booting?

A message will show up that says `Failed to Start loader... I will now execute HashTool.` To use HashTool for enrolling the hash of `loader.efi` and `vmlinuz.efi`, follow these steps. These steps assume titles for a remastered archiso installation media. The exact titles you will get depends on your boot loader setup.

- Select *OK*
- In the HashTool main menu, select *Enroll Hash*, choose `\loader.efi` and confirm with *Yes*. Again, select *Enroll Hash* and `archiso` to enter the archiso directory, then select `vmlinuz.efi` and confirm with *Yes*. Then choose *Exit* to return to the boot device selection menu.
- In the boot device selection menu choose *Arch Linux archiso x86_64 UEFI CD*

#### Delete enrolled hash

Every entry of hashes enrolled in the MOK database eats up a little piece of space of NVRAM. You may want to delete useless hashes to free the space and to prevent outdated programs from booting.

[Install](../../Help/Reading.md#installation-of-packages) [efitools](https://archlinux.org/packages/?name=efitools) and copy `KeyTool.efi`:

```
# cp /usr/share/efitools/efi/KeyTool.efi esp/EFI/systemd/KeyTool.efi
```

Manage to boot to Preloader and you will see the KeyTool entry. You can then edit hashes in the MOK database.

#### Remove PreLoader

> **Note:** Since you are going to remove stuff, is a good idea to backup it.

[Uninstall](https://wiki.archlinux.org/title/Pacman#Removing_packages) [preloader-signed](https://aur.archlinux.org/packages/preloader-signed/) (AUR) and simply remove the copied files and revert configuration; for [systemd-boot](../../Systemd-boot.md) use:

```
# rm esp/EFI/systemd/{PreLoader,HashTool}.efi
# rm esp/EFI/systemd/loader.efi
# efibootmgr --unicode --bootnum N --delete-bootnum
# bootctl update
```

Where `N` is the NVRAM boot entry created for booting `PreLoader.efi`. Check with the *efibootmgr* command and adjust the boot-order if necessary.

> **Note:** The above commands cover the easiest case; if you have created, copied, renamed or edited further files probably you have to handle with them, too. If PreLoader was your operational boot entry, you obviously also need to [#Disabling Secure Boot](booting-an-installation-medium.md#disabling-secure-boot).

### shim

When run, shim tries to launch an EFI binary named `grubx64.efi`. If MokList does not contain the hash of `grubx64.efi` or the key it is signed with, shim will launch MokManager (`mmx64.efi`). In MokManager you must enroll the hash of the EFI binaries you want to launch (your [boot loader](../../Arch_boot_process.md#boot-loader) (`grubx64.efi`) and kernel) or enroll the key they are signed with.

> **Note:**
> - If you use [#shim with hash](implementing-secure-boot.md#shim-with-hash), each time you update any of the binaries (e.g. boot loader or kernel) you will need to enroll their new hash.
> - Since version 15.3, shim will not launch EFI binaries without a valid `.sbat` section. Run `objdump -j .sbat -s /path/to/binary.efi` to verify if an EFI binary has it. See the [SBAT documentation](https://github.com/rhboot/shim/blob/main/SBAT.md) for details.
> - If you are not actually interested in the security brought by Secure Boot and are only enabling it to meet the requirements posed by Windows 11, you may want to consider disabling the validation process in shim with `mokutil --disable-validation`. In that case you will not need to sign grub (sbat probably still needed) or the kernel images and at the same time be able to boot Windows with `chainloader` in grub.

#### Set up shim

> **Tip:** The [rEFInd](../../REFInd.md) boot manager's `refind-install` script can sign rEFInd EFI binaries and copy them along with shim and the MOK certificates to the ESP. See [rEFInd#Using shim](../../REFInd.md#using-shim) for instructions.

[Install](../../Help/Reading.md#installation-of-packages) [shim-signed-bin](https://aur.archlinux.org/packages/shim-signed-bin/) (AUR).

Rename your current [boot loader](../../Arch_boot_process.md#boot-loader) to `grubx64.efi`, because, by default, Shim will try load and run a file named `grubx64.efi`. While this default can be overridden by passing a file path to a different EFI binary as a command line argument to shim, since some firmware have issues with UEFI boot entries that have command line arguments, it is more foolproof to rely on the default.

```
# mv esp/EFI/BOOT/BOOTx64.EFI esp/EFI/BOOT/grubx64.efi
```

Copy *shim* and *MokManager* to your boot loader directory on ESP; use previous filename of your boot loader as as the filename for `shimx64.efi`:

> **Note:** Make sure you do **not** copy `fbx64.efi` (which is under the same directory) unless you actually have a valid `bootx64.csv` to use. Otherwise shim will **not** execute `grubx64.efi` but will appear to fail to work and just reset the machine.

```
# cp /usr/share/shim-signed/shimx64.efi esp/EFI/BOOT/BOOTx64.EFI
# cp /usr/share/shim-signed/mmx64.efi esp/EFI/BOOT/
```

> **Tip:** This can be handled by [Pacman](https://wiki.archlinux.org/title/Pacman) automatically with the following script (make it [executable](../../Help/Reading.md#make-executable)) and two [pacman hooks](https://wiki.archlinux.org/title/Pacman#Hooks):
>
> `/usr/local/bin/shim-setup.sh`
> ```
> #!/bin/env sh
> set -e
>
> esp_root="esp"
>
> shim_binary="/usr/share/shim-signed/shimx64.efi"
> mm_binary="/usr/share/shim-signed/mmx64.efi"
>
> OPERATION="$1"
>
> esp_shim_binary="$esp_root/EFI/BOOT/BOOTX64.EFI"
> esp_mm_binary="$esp_root/EFI/BOOT/mmx64.efi"
>
> case "$OPERATION" in
>     install)
>         mkdir -p "$esp_root/EFI/BOOT"
>
>         cp -vf "$shim_binary" "$esp_shim_binary"
>         cp -vf "$mm_binary" "$esp_mm_binary"
>         ;;
>
>     remove)
>         for pair in \
>             "$shim_binary:$esp_shim_binary" \
>             "$mm_binary:$esp_mm_binary"
>         do
>             src=${pair%%:*}
>             dst=${pair#*:}
>
>             if [ -f "$dst" ] && cmp -s "$src" "$dst"; then
>                 rm -vf "$dst"
>             fi
>         done
>         ;;
>
>     *) exit 0 ;;
> esac
> ```
>
> `/etc/pacman.d/hooks/92-shim-copy.hook`
> ```
> [Trigger]
> Operation = Install
> Operation = Upgrade
> Type = Package
> Target = shim-signed-bin
>
> [Action]
> Depends = coreutils
> Depends = diffutils
> Description = Copying shim binaries to ESP...
> When = PostTransaction
> Exec = /usr/local/bin/shim-setup.sh install
> ```
>
> `/etc/pacman.d/hooks/92-shim-remove.hook`
> ```
> [Trigger]
> Operation = Remove
> Type = Package
> Target = shim-signed-bin
>
> [Action]
> Depends = coreutils
> Depends = diffutils
> Description = Removing shim binaries from ESP...
> When = PreTransaction
> Exec = /usr/local/bin/shim-setup.sh remove
> ```

Finally, create a new NVRAM entry to boot `BOOTx64.EFI`:

```
# efibootmgr --unicode --disk /dev/sdX --part Y --create --label "Shim" --loader /EFI/BOOT/BOOTx64.EFI
```

*shim* can authenticate binaries by Machine Owner Key or hash stored in MokList.

- **Machine Owner Key (MOK)**: A key that a user generates and uses to sign EFI binaries.
- **hash**: A SHA256 hash of an EFI binary.

Using hash is simpler, but each time you update your boot loader or kernel you will need to add their hashes in MokManager. With MOK you only need to add the key once, but you will have to sign the boot loader and kernel each time it updates.

##### shim with hash

If *shim* does not find the SHA256 hash of `grubx64.efi` in MokList it will launch MokManager (`mmx64.efi`).

In *MokManager* select *Enroll hash from disk*, find `grubx64.efi` and add it to MokList. Repeat the steps and add your kernel `vmlinuz-linux`. When done select *Continue boot* and your boot loader will launch and it will be capable launching the kernel.

##### shim with key

Install [sbsigntools](https://archlinux.org/packages/?name=sbsigntools).

You will need:

- ***.key***: PEM format **private** key for EFI binary signing.
- ***.crt***: PEM format certificate for *sbsign*.
- ***.cer***: DER format certificate for *MokManager*.

Create a Machine Owner Key:

```
$ openssl req -newkey rsa:2048 -nodes -keyout MOK.key -new -x509 -sha256 -days 3650 -subj "/CN=my Machine Owner Key/" -out MOK.crt
$ openssl x509 -outform DER -in MOK.crt -out MOK.cer
```

> **This article or section is out of date.** **Reason:** The note in the Debian wiki is from June 2022. [I](https://wiki.archlinux.org/title/User:0xMrRobot) tested [shim-signed-bin](https://aur.archlinux.org/packages/shim-signed-bin/) (AUR) version `16.1+fedora+8-1` (June 11th 2026) with RSA:4096-bit SHA512 keys and it never failed to work. I believe it would also work with previous versions that are somewhat recent (i.e. anything after 2025 or something). It should be fine to use these parameters now, but ideally more people should test this before editing the instructions and note. (Discuss in [Talk:Unified Extensible Firmware Interface/Secure Boot](https://wiki.archlinux.org/title/Talk:Unified_Extensible_Firmware_Interface/Secure_Boot))

> **Note:** It seems that shim will not support adding a 4096 RSA key to the MokList (it might freeze when loading and verifying the `grubx64.efi` binary), so make sure you use a 2048 key for now. See [Debian:SecureBoot#DKMS and Virtualbox](https://wiki.debian.org/SecureBoot#DKMS_and_Virtualbox).

Sign your boot loader (named `grubx64.efi`) and kernel:

```
# sbsign --key MOK.key --cert MOK.crt --output /boot/vmlinuz-linux /boot/vmlinuz-linux
# sbsign --key MOK.key --cert MOK.crt --output esp/EFI/BOOT/grubx64.efi esp/EFI/BOOT/grubx64.efi
```

You will need to do this each time they are updated. You can automate the kernel signing with a [mkinitcpio post hook](../../Mkinitcpio.md#post-hooks). [Create](../../Help/Reading.md#append-add-create-edit) the following script and make it [executable](../../Help/Reading.md#make-executable):

`/etc/initcpio/post/kernel-sbsign`
```
#!/usr/bin/env bash

kernel="$1"
[[ -n "$kernel" ]] || exit 0

# use already installed kernel if it exists
[[ ! -f "$KERNELDESTINATION" ]] || kernel="$KERNELDESTINATION"

key=/path/to/MOK.key
cert=/path/to/MOK.crt

if ! sbverify --cert "$cert" "$kernel" &>/dev/null; then
    sbsign "$kernel" --key "$key" --cert "$cert" --output "$kernel"
fi
```

If you are using a [unified kernel image](../../Unified_kernel_image.md), it must also be signed. [Create a mkinitcpio post hook that will sign it](../../Unified_kernel_image.md#mkinitcpio-1).

Copy `MOK.cer` to a [FAT](../../FAT.md) formatted file system (you can use the [EFI system partition](../../EFI_system_partition.md)).

Reboot and enable Secure Boot. If *shim* does not find the certificate `grubx64.efi` is signed with in MokList it will launch MokManager (`mmx64.efi`).

In *MokManager* select *Enroll key from disk*, find `MOK.cer` and add it to MokList. When done select *Continue boot* and your boot loader will launch and it will be capable launching any binary signed with your Machine Owner Key.

> **Tip:** Alternatively, you can use [mokutil](https://archlinux.org/packages/?name=mokutil) to import your new MOK to your computer's NVRAM, eliminating the necessity of copying `MOK.cer` to a [FAT](../../FAT.md) formatted file system:
> ```
> # mokutil --import MOK.cer
> ```
>
> You will be prompted to input a one-time password. After that, reboot the computer. Shim will launch MokManager. Enroll the queued MOK, provide the one-time password you typed earlier and you are done.
>
> Read [mokutil(1)](https://man.archlinux.org/man/mokutil.1) for more information.

##### shim with key and GRUB

See [GRUB#Shim-lock](../../GRUB/uefi-systems.md#shim-lock) for instructions.

#### Delete enrolled hash/key

Every entry of hash/key enrolled in the MOK database eats up a little piece of space of NVRAM. You may want to delete useless hash/key to free the space and to prevent outdated programs from booting.

MOK database can be managed with [mokutil](https://archlinux.org/packages/?name=mokutil).

List enrolled keys and hashes:

```
# mokutil --list-enrolled
```

Remove hash from database. The password entered here will be asked for confirmation to delete in MOK manager.

`# mokutil --delete-hash hash_to_remove_from_above_command`
```
Input password:
```

Remove key from database:

```
# mokutil --delete MOK.cer
```

List hashes/keys to be deleted on next reboot:

```
# mokutil --list-delete
```

On next reboot, MOK manager will be initiated with option to Enroll/Delete hashes/keys. See [mokutil(1)](https://man.archlinux.org/man/mokutil.1) for more details.

#### Remove shim

[Uninstall](https://wiki.archlinux.org/title/Pacman#Removing_packages) [shim-signed-bin](https://aur.archlinux.org/packages/shim-signed-bin/) (AUR), remove the copied *shim* and *MokManager* files and rename back your boot loader.
