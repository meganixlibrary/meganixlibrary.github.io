---
title: "dm-crypt/Encrypting an entire system: LUKS on a partition with TPM2 and Secure Boot"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Dm-crypt/Encrypting_an_entire_system#LUKS_on_a_partition_with_TPM2_and_Secure_Boot"
license: "GFDL-1.3-or-later"
aliases: ["Full disk encryption"]
categories: ["Data-at-rest encryption", "Installation process"]
revision: 886861
updated: "2026-10-04"
part_of: "Dm-crypt/Encrypting_an_entire_system.md"
---

# dm-crypt/Encrypting an entire system: LUKS on a partition with TPM2 and Secure Boot

This example is similar to [#LUKS on a partition](luks-on-a-partition.md), but integrates the use of [Secure Boot](../../Unified_Extensible_Firmware_Interface/Secure_Boot.md) and a [Trusted Platform Module](../../Trusted_Platform_Module.md) (TPM), enhancing the overall security of the boot process.

In this configuration, only the [EFI system partition](../../EFI_system_partition.md) remains unencrypted, housing a [unified kernel image](../../Unified_kernel_image.md) and [systemd-boot](../../Systemd-boot.md) (or alternatively another compatible boot loader of your choice)—both signed for use with Secure Boot. If Secure Boot is disabled or its key databases are tampered with, the TPM will not release the key to unlock the encrypted partition. This approach is akin to BitLocker on Windows or FileVault on macOS. A recovery-key will also be created to make sure the data remains accessible in case of a problem with the TPM unlocking mechanism (unsigned boot loader or kernel update, firmware update, etc.). Optionally, a TPM pin can be set to be required during boot time to prevent fully automatic unlocking.

Make sure to thoroughly read the discussion and warnings in [Trusted Platform Module#LUKS encryption](../../Trusted_Platform_Module.md#luks-encryption).

In this example, partitions are created respecting [systemd#GPT partition automounting](../../Systemd.md#gpt-partition-automounting), there is no need for an fstab or crypttab file.

```
+-----------------------+---------------------------------+
| EFI system partition  | LUKS encrypted root partition   |
|                       |                                 |
|                       |                                 |
| /boot                 | /                               |
|                       |                                 |
|                       | /dev/mapper/root                |
|                       |---------------------------------|
| /dev/sda1             | /dev/sda2                       |
+-----------------------+---------------------------------+
```

Follow the [Installation guide](https://wiki.archlinux.org/title/Installation_guide) up to step [Installation guide#Partition the disks](https://wiki.archlinux.org/title/Installation_guide#Partition_the_disks).

## Preparing the disk

Prior to creating any partitions, you should inform yourself about the importance and methods to securely erase the disk, described in [dm-crypt/Drive preparation](../Drive_preparation.md).

[Partition](../../Partitioning.md) the drive with the [GUID Partition Table](../../Partitioning.md#guid-partition-table) (GPT).

Create an [EFI system partition](../../EFI_system_partition.md#gpt-partitioned-disks) (e.g., `/dev/sda1`) with an appropriate size. This will be mounted at `/boot`.

In the remaining space, create a root partition (e.g., `/dev/sda2`) that will be encrypted and mounted at `/`. Set the partition type GUID for the root partition using type "Linux root (x86-64)" in [fdisk](../../Fdisk.md) or type code `8304` in [gdisk](../../GPT_fdisk.md).

Check the output of `fdisk -l` to make sure partition types are properly set.

## Preparing the root partition

The following commands create and mount the encrypted root partition. They correspond to the procedure described in detail in [dm-crypt/Device encryption#Encrypting devices with LUKS mode](../Device_encryption.md#encrypting-devices-with-luks-mode).

If you want to use particular non-default encryption options (e.g. cipher, key length), or if you don't want to use TPM based decryption, see the [encryption options](../Device_encryption.md#encryption-options-for-luks-mode) before executing the first command.

> **Warning:** Use a sufficiently secure password. Even though the keyslot will be wiped later, SSD wear-leveling can cause it to persist after removal for an indefinite amount of time.

Create the LUKS volume and mount it:

```
# cryptsetup luksFormat /dev/sda2
# cryptsetup open /dev/sda2 root
```

[Create a file system](../../File_systems.md#create-a-file-system) on unlocked LUKS device. For example, to create an [Ext4](../../Ext4.md) file system, run:

```
# mkfs.ext4 /dev/mapper/root
```

Mount the root volume to `/mnt`:

```
# mount /dev/mapper/root /mnt
```

## Preparing the EFI system partition

Format the newly created EFI system partition as instructed in [EFI system partition#Format the partition](../../EFI_system_partition.md#format-the-partition) and mount it afterwards.

```
# mount --mkdir /dev/sda1 /mnt/boot
```

Continue the installation process until [Installation guide#Initramfs](https://wiki.archlinux.org/title/Installation_guide#Initramfs). You can skip [Installation guide#Fstab](https://wiki.archlinux.org/title/Installation_guide#Fstab).

## Configuring mkinitcpio

To build a working systemd based initramfs, modify the `HOOKS=` line in [mkinitcpio.conf](../../Mkinitcpio.md#configuration) as follows:

```
HOOKS=(base systemd autodetect microcode modconf kms keyboard sd-vconsole block sd-encrypt filesystems fsck)
```

Next, see [Unified kernel image#mkinitcpio](../../Unified_kernel_image.md#mkinitcpio) to configure mkinitcpio for [Unified kernel images](../../Unified_kernel_image.md).

## Installing the boot loader

You can configure your system to directly boot the UEFI image without any boot loader, see [Unified kernel image#Directly from UEFI](../../Unified_kernel_image.md#directly-from-uefi).

If a boot loader is desired, the easiest option is to use [systemd-boot](../../Systemd-boot.md) which does not require installing additional packages. Install [systemd-boot](../../Systemd-boot.md) in your EFI system partition with

```
# bootctl install
```

The [Unified kernel image](../../Unified_kernel_image.md) generated by mkinitcpio will be automatically recognized and does not need an entry in `/boot/loader/entries/`.

See [systemd-boot#Updating the UEFI boot manager](../../Systemd-boot.md#updating-the-uefi-boot-manager) and [systemd-boot#Loader configuration](../../Systemd-boot.md#loader-configuration) for further configuration. Alternative options to [systemd-boot](../../Systemd-boot.md) compatible with [Unified kernel images](../../Unified_kernel_image.md) are listed in [Unified_kernel_image#Booting](../../Unified_kernel_image.md#booting).

## Finalizing the installation

First, [Regenerate the initramfs](../../Mkinitcpio.md#image-creation-and-activation), and make sure the image generation is successful.

Make sure you did not forget to [set a root password](https://wiki.archlinux.org/title/Installation_guide#Root_password), [reboot](https://wiki.archlinux.org/title/Installation_guide#Reboot) to finish the installation.

## Secure Boot

You can now sign the boot loader executables and the EFI binary, in order to enable [Secure Boot](../../Unified_Extensible_Firmware_Interface/Secure_Boot.md). For a quick and easy way, see [Unified Extensible Firmware Interface/Secure Boot#Assisted process with sbctl](../../Unified_Extensible_Firmware_Interface/Secure_Boot/implementing-secure-boot.md#assisted-process-with-sbctl).

## Enrolling the TPM

After signing the boot loader executables and enabling Secure Boot, you can now enroll the TPM in order to use it to unlock the LUKS volume. The following commands will remove the empty passphrase created during the LUKS format process, create a key bound to the TPM [PCR 7](../../Trusted_Platform_Module.md#accessing-pcr-registers) ([Secure Boot](../../Unified_Extensible_Firmware_Interface/Secure_Boot.md) state and enrolled certificates) and create a recovery key to be used in case of any problems. The TPM will automatically release the key as long as the boot chain is not tampered with. See [systemd-cryptenroll#Trusted Platform Module](../../Systemd-cryptenroll.md#trusted-platform-module) and [systemd-cryptenroll(1)](https://man.archlinux.org/man/systemd-cryptenroll.1).

```
# systemd-cryptenroll /dev/sda2 --recovery-key
# systemd-cryptenroll /dev/sda2 --wipe-slot=empty --tpm2-device=auto --tpm2-pcrs=7+15:sha256=0000000000000000000000000000000000000000000000000000000000000000
```

> **Note:**
> - If a passphrase was set during the LUKS format process, the corresponding keyslot should be wiped (e.g. `--wipe-slot=0`).
> - You can list keyslots using `systemd-cryptenroll /dev/sda2`. See [systemd-cryptenroll#List keyslots](../../Systemd-cryptenroll.md#list-keyslots).

> **Tip:** Add `--tpm2-with-pin=yes` to require an additional PIN to unlock at boot time.

> **Warning:**
> - Make sure [Secure Boot](../../Unified_Extensible_Firmware_Interface/Secure_Boot.md) is active and in user mode when binding to PCR 7, otherwise, unauthorized boot devices could unlock the encrypted volume.
> - The state of PCR 7 can change if firmware certificates change, which can risk locking the user out. This can be implicitly done by [fwupd](../../Fwupd.md)[\[2\]](https://raw.githubusercontent.com/systemd/systemd/ed272a9ff59a26beedaab508dd3c9d631de67165/TODO) or explicitly by rotating Secure Boot keys.
