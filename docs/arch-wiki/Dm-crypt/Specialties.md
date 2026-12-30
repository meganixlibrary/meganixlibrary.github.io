---
title: "dm-crypt/Specialties"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Dm-crypt/Specialties"
license: "GFDL-1.3-or-later"
categories: ["Data-at-rest encryption"]
revision: 886347
updated: "2026-09-27"
---

# dm-crypt/Specialties

## Securing the unencrypted boot partition

The `/boot` partition and the [Master Boot Record](../Partitioning.md#master-boot-record) are the two areas of the disk that are not encrypted, even in an [encrypted root](Encrypting_an_entire_system.md) configuration. They cannot usually be encrypted because the [boot loader](../Arch_boot_process.md#boot-loader) and BIOS (respectively) are unable to unlock a dm-crypt container in order to continue the boot process. An exception is [GRUB](../GRUB.md), which gained a feature to unlock a LUKS encrypted `/boot` - see [dm-crypt/Encrypting an entire system#Encrypted boot partition (GRUB)](Encrypting_an_entire_system/encrypted-boot-partition-grub.md).

This section describes steps that can be taken to make the boot process more secure.

> **Warning:** Note that securing the `/boot` partition and MBR can mitigate numerous attacks that occur during the boot process, but systems configured this way may still be vulnerable to BIOS/UEFI/firmware tampering, hardware keyloggers, cold boot attacks, and many other threats that are beyond the scope of this article. For an overview of system-trust issues and how these relate to full-disk encryption, refer to [\[1\]](https://www.youtube.com/watch?v=pKeiKYA03eE).

> **Note:** When using [UEFI](../Unified_Extensible_Firmware_Interface.md), only an [ESP](../EFI_system_partition.md) needs to remain unencrypted, if using [Unified kernel images](../Unified_kernel_image.md) for example. You can then use [Secure Boot](../Unified_Extensible_Firmware_Interface/Secure_Boot.md) to make sure the boot chain has not been tampered with, which is an easy way to achieve the same result as the below methods. See [dm-crypt/Encrypting an entire system#LUKS on a partition with TPM2 and Secure Boot](Encrypting_an_entire_system/luks-on-a-partition-with-tpm2-and-secure-boot.md).

### Booting from a removable device

Using a separate device to boot a system is a fairly straightforward procedure, and offers a significant security improvement against some kinds of attacks. Two vulnerable parts of a system employing an [encrypted root filesystem](Encrypting_an_entire_system.md) are

- the [Master Boot Record](../Partitioning.md#master-boot-record), and
- the `/boot` partition.

These must be stored unencrypted in order for the system to boot. In order to protect these from tampering, it is advisable to store them on a removable medium, such as a USB drive, and boot from that drive instead of the hard disk. As long as you keep the drive with you at all times, you can be certain that those components have not been tampered with, making authentication far more secure when unlocking your system.

It is assumed that you already have your system configured with a dedicated partition mounted at `/boot`. If you do not, please follow the steps in [dm-crypt/System configuration#Kernel parameters](System_configuration.md#kernel-parameters), substituting your hard disk for a removable drive.

> **Note:** You must make sure your system supports booting from the chosen medium, be it a USB drive, an external hard drive, an SD card, or anything else.

Prepare the removable drive (`/dev/sdx`).

```
# gdisk /dev/sdx #format if necessary. Alternatively, cgdisk, fdisk, cfdisk, gparted...
# mkfs.ext2 /dev/sdx1 #for BIOS systems
# mkfs.fat -F 32 /dev/sdx1 #for UEFI systems
# mount /dev/sdx1 /mnt
```

Copy your existing `/boot` contents to the new one.

```
# cp -ai /boot/* /mnt/
```

Mount the new partition. Do not forget to update your [fstab](../Fstab.md) file accordingly.

```
# umount /boot
# umount /mnt
# mount /dev/sdx1 /boot
# genfstab -p -U / > /etc/fstab
```

Update [GRUB](../GRUB.md). `grub-mkconfig` should detect the new partition UUID automatically, but custom menu entries may need to be updated manually.

```
# grub-mkconfig -o /boot/grub/grub.cfg
# grub-install /dev/sdx #install to the removable device, not the hard disk. for BIOS systems
# grub-install --target=x86_64-efi --efi-directory=/boot --bootloader-id=grub #for UEFI systems
```

Reboot and test the new configuration. Remember to set your device boot order accordingly in your BIOS or [UEFI](../Unified_Extensible_Firmware_Interface.md). If the system fails to boot, you should still be able to boot from the hard drive in order to correct the problem.

### chkboot

> **Warning:** chkboot makes a `/boot` partition **tamper-evident**, not **tamper-proof**. By the time the chkboot script is run, you have already typed your password into a potentially compromised boot loader, kernel, or initramfs. If your system fails the chkboot integrity test, no assumptions can be made about the security of your data.

Referring to an article from the ct-magazine (Issue 3/12, page 146, 01.16.2012, [\[2\]](https://www.heise.de/ct/inhalt/2012/03/6/)) the following script checks files under `/boot` for changes of SHA-1 hash, inode, and occupied blocks on the hard drive. It also checks the [Master Boot Record](../Partitioning.md#master-boot-record). The script cannot prevent certain type of attacks, but a lot are made harder. No configuration of the script itself is stored in unencrypted `/boot`. With a locked/powered-off encrypted system, this makes it harder for some attackers because it is not apparent that an automatic checksum comparison of the partition is done upon boot. However, an attacker who anticipates these precautions can manipulate the firmware to run their own code on top of your kernel and intercept file system access, e.g. to `boot`, and present the untampered files. Generally, no security measures below the level of the firmware are able to guarantee trust and tamper evidence.

The script with installation instructions is [available](https://ftp.heise.de/pub/ct/listings/1203-146.zip) (Author: Juergen Schmidt, ju at heisec.de; License: GPLv2). There is also package [chkboot](https://aur.archlinux.org/packages/chkboot/) (AUR) to [install](../Help/Reading.md#installation-of-packages). The AUR package is recommended, as it has additional helpful scripts.

#### Juergen Schmidt's script

As `/usr/local/bin/chkboot_user.sh` needs to be executed right after login, you need to [autostart](../Autostarting.md) it.

With Arch Linux, changes to `/boot` are pretty frequent, for example by new kernels rolling-in. Therefore it may be helpful to use the scripts with every full system update. One way to do so:

```
#!/bin/sh
#
# Note: Insert your <user> and execute it with sudo for pacman & chkboot to work automagically
#
echo "Pacman update [1] Quickcheck before updating" &
sudo -u <user> /usr/local/bin/chkboot_user.sh
/usr/local/bin/chkboot.sh
sudo -u <user> /usr/local/bin/chkboot_user.sh
echo "Pacman update [2] Syncing repos for pacman"
pacman -Syu
/usr/local/bin/chkboot.sh
sudo -u <user> /usr/local/bin/chkboot_user.sh
echo "Pacman update [3] All done, let us roll on ..."
```

#### AUR package

After installing, [enable](../Help/Reading.md#control-of-systemd-units) `chkboot.service`.

You may want to add `chkboot` to the end of your [mkinitcpio hooks](../Mkinitcpio.md#hooks), so that your chkboot hashes get updated every time mkinitcpio regenerates your initramfs. You can do this by adding `chkboot` to the end of the `HOOKS` array in `/etc/mkinitcpio.conf`.

The AUR package also comes with an `chkboot-desktopalert` script, which will cause a graphical window to pop up with a warning if `/boot` changes are detected. You can make use of this script by adding it to the startup scripts of your graphical environment.

### mkinitcpio-chkcryptoboot

> **Warning:** This hook does **not** encrypt [GRUB](../GRUB.md)'s core (MBR) code or EFI stub, nor does it protect against situations where an attacker is able to modify the behaviour of the boot loader to compromise the kernel and/or initramfs at run-time.

[mkinitcpio-chkcryptoboot](https://aur.archlinux.org/packages/mkinitcpio-chkcryptoboot/) (AUR) is a [mkinitcpio](../Mkinitcpio.md) hook that performs integrity checks during early-userspace and advises the user not to enter their root partition password if the system appears to have been compromised. Security is achieved through an [encrypted boot partition](Encrypting_an_entire_system/encrypted-boot-partition-grub.md), which is unlocked using [GRUB](../GRUB/configuration.md#encrypted-boot)'s `cryptodisk.mod` module, and a root filesystem partition, which is encrypted with a password different from the former. This way, the [initramfs](../Arch_boot_process.md#initramfs) and [kernel](../Kernel.md) are secured against offline tampering, and the root partition can remain secure even if the `/boot` partition password is entered on a compromised machine (provided that the chkcryptoboot hook detects the compromise, and is not itself compromised at run-time).

This hook requires [grub](https://archlinux.org/packages/?name=grub) release >=2.00 to function, and a dedicated, LUKS encrypted `/boot` partition with its own password in order to be secure.

#### Installation

[Install](../Help/Reading.md#installation-of-packages) [mkinitcpio-chkcryptoboot](https://aur.archlinux.org/packages/mkinitcpio-chkcryptoboot/) (AUR) and edit `/etc/default/chkcryptoboot.conf`. If you want the ability of detecting if your boot partition was bypassed, edit the `CMDLINE_NAME` and `CMDLINE_VALUE` variables, with values known only to you. You can follow the advice of using two hashes as is suggested right after the installation. Also, be sure to make the appropriate changes to the [kernel command line](../Kernel_parameters.md) in `/etc/default/grub`. Edit the `HOOKS=` line in `/etc/mkinitcpio.conf`, and insert the `chkcryptoboot` hook **before** `encrypt`. When finished, [regenerate the initramfs](../Mkinitcpio.md#image-creation-and-activation).

#### Technical overview

[mkinitcpio-chkcryptoboot](https://aur.archlinux.org/packages/mkinitcpio-chkcryptoboot/) (AUR) consists of an install hook and a run-time hook for mkinitcpio. The install hook runs every time the initramfs is rebuilt, and hashes the GRUB [EFI](../Unified_Extensible_Firmware_Interface.md) stub (`$esp/EFI/grub_uefi/grubx64.efi`) (in the case of [UEFI](../Unified_Extensible_Firmware_Interface.md) systems) or the first 446 bytes of the disk on which GRUB is installed (in the case of BIOS systems), and stores that hash inside the initramfs located inside the encrypted `/boot` partition. When the system is booted, GRUB prompts for the `/boot` password, then the run-time hook performs the same hashing operation and compares the resulting hashes before prompting for the root partition password. If they do not match, the hook will print an error like this:

```
CHKCRYPTOBOOT ALERT!
CHANGES HAVE BEEN DETECTED IN YOUR BOOT LOADER EFISTUB!
YOU ARE STRONGLY ADVISED NOT TO ENTER YOUR ROOT CONTAINER PASSWORD!
Please type uppercase yes to continue:
```

In addition to hashing the boot loader, the hook also checks the parameters of the running kernel against those configured in `/etc/default/chkcryptoboot.conf`. This is checked both at run-time and after the boot process is done. This allows the hook to detect if GRUB's configuration was not bypassed at run-time and afterwards to detect if the entire `/boot` partition was not bypassed.

For BIOS systems the hook creates a hash of GRUB's first stage boot loader (installed to the first 446 bytes of the bootdevice) to compare at the later boot processes. The main second-stage GRUB boot loader `core.img` is not checked.

### AIDE

Alternatively to above scripts, a hash check can be set up with [AIDE](../AIDE.md) which can be customized via a very flexible configuration file.

## Using GPG, LUKS, or OpenSSL encrypted keyfiles

The following forum posts give instructions to use two factor authentication, gpg or openssl encrypted keyfiles, instead of a plaintext keyfile described earlier in this wiki article [System Encryption using LUKS with GPG encrypted keys](https://bbs.archlinux.org/viewtopic.php?id=120243):

- GnuPG: [Post regarding GPG encrypted keys](https://bbs.archlinux.org/viewtopic.php?pid=943338#p943338) This post has the generic instructions.
- OpenSSL: [Post regarding OpenSSL encrypted keys](https://bbs.archlinux.org/viewtopic.php?pid=947805#p947805) This post only has the `ssldec` hooks.
- OpenSSL: [Post regarding OpenSSL salted bf-cbc encrypted keys](https://bbs.archlinux.org/viewtopic.php?id=155393) This post has the `bfkf` initcpio hooks, install, and encrypted keyfile generator scripts.
- LUKS: [Post regarding LUKS encrypted keys](https://bbs.archlinux.org/viewtopic.php?pid=1502651#p1502651) with a `lukskey` initcpio hook. Or [#Encrypted /boot and a detached LUKS header on USB](Specialties.md#encrypted-boot-and-a-detached-luks-header-on-usb) below with a custom encrypt hook for initcpio.

Note that:

- You can follow the above instructions with only two primary partitions, one boot partition (required because of encryption) and one primary LVM partition. Within the LVM partition you can have as many partitions as you need, but most importantly it should contain at least root, swap, and home logical volume partitions. This has the added benefit of having only one keyfile for all your partitions, and having the ability to hibernate your computer (suspend to disk) where the swap partition is encrypted. If you decide to do so your hooks in `/etc/mkinitcpio.conf` should look like this:
  ```
  HOOKS=( ... usb usbinput (etwo or ssldec) encrypt (if using openssl) lvm2 resume ... )
  ```

  and you should add
  ```
  resume=/dev/<VolumeGroupName>/<LVNameOfSwap>
  ```

  to your [kernel parameters](../Kernel_parameters.md).
- If you need to temporarily store the unencrypted keyfile somewhere, do not store them on an unencrypted disk. Even better make sure to store them to RAM such as `/dev/shm`.
- If you want to use a GPG encrypted keyfile, you need to use a statically compiled GnuPG version 1.4 or you could edit the hooks and use [gnupg1](https://aur.archlinux.org/packages/gnupg1/) (AUR)
- It is possible that an update to OpenSSL could break the custom `ssldec` mentioned in the second forum post.

## Remote unlocking of root (or other) partition

Imagine a headless system or a system not physically accessible. Additionally, one or more LUKS encrypted partitions (root or others) or volumes need to be unlocked during startup. In this case you need to be able to connect via network and provide a password during early boot (initramfs) phase. This can be achieved by using one or more [mkinitcpio](../Mkinitcpio.md) hook(s) that configure a network interface and start some kind of SSH server. Some packages listed below contribute various [mkinitcpio build hooks](../Mkinitcpio.md#build-hooks) to ease the configuration. The following tutorials add a remote unlocking method in addition to the existing local console password prompt.

### systemd based initramfs (built with mkinitcpio)

For systemd based initramfs the AUR package [mkinitcpio-systemd-extras](https://aur.archlinux.org/packages/mkinitcpio-systemd-extras/) (AUR) provides a collection of build hooks (aka install hooks) to achieve network connectivity and SSH login during early boot. Depending on the concrete setup this either gives you access to the initramfs environment via busybox' dash or just a password prompt.

A minimal setup:

`/etc/mkinitcpio.conf`
```
HOOKS=(base systemd autodetect microcode modconf kms keyboard sd-vconsole block sd-network sd-tinyssh sd-encrypt filesystems fsck)
SD_TINYSSH_COMMAND="systemd-tty-ask-password-agent --query"
```

When building the initramfs with `mkinitcpio` this setup copies the already existing configuration of [systemd-networkd](../Systemd-networkd.md) from the main system and also tries to copy / convert existing SSH server keys from an existing TinySSH or OpenSSH installation. [tinyssh](https://archlinux.org/packages/?name=tinyssh) needs to be installed (but not necessarily enabled) on the main system. There are some more configuration parameters to cover more use cases. See the [documentation](https://github.com/wolegis/mkinitcpio-systemd-extras/wiki) of [mkinitcpio-systemd-extras](https://aur.archlinux.org/packages/mkinitcpio-systemd-extras/) (AUR) for further details.

> **Warning:** By default you have 90 seconds to unlock the device containing your root filesystem. After that systemd will give up waiting for this device and enter some emergency mode. You are then effectively locked out! To avoid this painful situation define the kernel parameter `rootflags=x-systemd.device-timeout=0` in the configuration of your [boot loader](../Arch_boot_process.md#boot-loader). With this setting systemd will wait forever.

> **Note:**
> - *Predictable network interface names* such as `enp2s0` are not present during initramfs phase by default, so many [systemd-networkd](../Systemd-networkd.md) configuration files will not work during initramfs phase. See the [mkinitcpio-systemd-extras wiki](https://github.com/wolegis/mkinitcpio-systemd-extras/wiki/Networking#predictable-network-interface-names) for information on how to address this issue.
> - This section used to mention [mkinitcpio-systemd-tool](https://archlinux.org/packages/?name=mkinitcpio-systemd-tool) as another alternative to achieve remote login and LUKS unlocking during early startup. The approach is completely different as it requires only one additional hook `systemd-tool` and all further setup is done in special `[X-SystemdTool]` sections in systemd service files. Unfortunately, documentation about this approach and how to use the tool itself is very limited.

### Busybox based initramfs (built with mkinitcpio)

> **Note:** This section used to recommend the [mkinitcpio-netconf](https://archlinux.org/packages/?name=mkinitcpio-netconf), [mkinitcpio-dropbear](https://archlinux.org/packages/?name=mkinitcpio-dropbear) and [mkinitcpio-tinyssh](https://archlinux.org/packages/?name=mkinitcpio-tinyssh) packages but no longer does so as they are unmaintained. See [this discussion](https://wiki.archlinux.org/title/Talk:Dm-crypt/Specialties#Recommending_a_fork_should_not_be_a_warning) for more info.

For busybox based initramfs the [mkinitcpio-extras](https://aur.archlinux.org/packages/mkinitcpio-extras/) (AUR) package provides the `dropbear`, `tinyssh` and `netconf` hooks needed for network connectivity and SSH access during the boot process. After installing the package, check its optional dependencies and manually [install](../Help/Reading.md#installation-of-packages) those required by the hooks you plan to use. E.g. to use the `netconf` and `dropbear` hooks, you have to install [mkinitcpio-nfs-utils](https://archlinux.org/packages/?name=mkinitcpio-nfs-utils) and [dropbear](https://archlinux.org/packages/?name=dropbear). You also need to install the [mkinitcpio-utils](https://archlinux.org/packages/?name=mkinitcpio-utils) package which provides the `encryptssh` hook, a drop-in replacement for the `encrypt` hook that prompts for the passphrase upon SSH login.

1. If you don't have an SSH key pair yet, [generate one](../SSH_keys.md#generating-an-ssh-key-pair) on the client system (the one which will be used to unlock the remote machine).

   > **Note:** `tinyssh` only supports [Ed25519](../SSH_keys.md#ed25519) and [ECDSA](../SSH_keys.md#ecdsa) key types without passphrase.
2. Add your SSH public key(s) or copy an existing `~/.ssh/authorized_keys` file to the remote machine's `/etc/dropbear/root_key` or `/etc/tinyssh/root_key` file.

   > **Tip:** Remember to [regenerate the initramfs](../Mkinitcpio.md#image-creation-and-activation) whenever you add or remove keys from the `root_key` file.
3. Add the `<netconf> <dropbear or tinyssh> encryptssh` hooks to the [HOOKS](../Mkinitcpio.md#hooks) array in `/etc/mkinitcpio.conf`, before `filesystems`, and [regenerate the initramfs](../Mkinitcpio.md#image-creation-and-activation). The `encryptssh` hook replaces the `encrypt` hook.
   ```
   HOOKS=(... netconf <tinyssh>|<dropbear> encryptssh filesystems ...)
   ```
4. Configure the required `cryptdevice=` [parameter](System_configuration.md#kernel-parameters) and add the `ip=` [kernel parameter](../Kernel_parameters.md) to your boot loader configuration. E.g. if you use DHCP for network configuration:
   ```
   ip=dhcp
   ```

   The hook will wait up to 120 seconds for a response from the DHCP server. This can be adjusted with the `netconf_timeout=` [kernel parameter](../Kernel_parameters.md). Alternatively, configure a static IP:
   ```
   ip=192.168.1.1:::::eth0:none
   ```

   You can also specify the subnet mask and gateway if necessary:
   ```
   ip=192.168.1.1::192.168.1.254:255.255.255.0::eth0:none
   ```

   The `ip=` parameter supports many more options, e.g configuring multiple interfaces, etc. For more info see the hook's documentation:
   ```
   mkinitcpio -H netconf
   ```

   The examples above assume an Ethernet connection. If using Wi-Fi instead, [install](../Help/Reading.md#installation-of-packages) the [mkinitcpio-wifi](https://aur.archlinux.org/packages/mkinitcpio-wifi/) (AUR) package and create a *wpa_supplicant* configuration:
   ```
   wpa_passphrase "ESSID" "passphrase" > /etc/wpa_supplicant/initcpio.conf
   ```

   Then add the `wifi` hook before `netconf` in `/etc/mkinitcpio.conf`, make sure your Wi-Fi related modules are in the [MODULES](../Mkinitcpio.md#modules) array, and use `ip=:::::wlan0:dhcp` as the kernel parameter.

   > **Note:**
   > - Keep in mind to use kernel device names for the network interface (e.g. `eth0`) and not [udev](../Udev.md)'s names (e.g. `enp1s0`), as those aren't available during early userspace. Use [dmesg](../Core_utilities.md#essentials) to find the kernel device name.
   > - It may be necessary to add the module for your [ethernet](../Network_configuration/Ethernet.md#device-driver) or [wireless](../Network_configuration/Wireless/device-driver.md) network card to the [MODULES](../Mkinitcpio.md#modules) array.
   > - Don't forget to update the configuration of your [boot loader](../Arch_boot_process.md#boot-loader) after making any changes to kernel parameters.
5. Restart the remote system and [ssh to it](../OpenSSH/client-usage.md) on port 222 as the `root` user. The SSH server in the initramfs generates its own set of host keys and listens on a non-standard port by default to allow your SSH client to verify a separate set of host keys for the initramfs and the main SSH server. Reusing host keys from the main SSH server isn't recommended as the initramfs image may be world-readable which would expose them and make the system vulnerable to MITM attacks. Both the listening port and the host key types can be configured, see the hook documentation for details (`mkinitcpio -H dropbear` or `mkinitcpio -H tinyssh`). You will be prompted for the passphrase to unlock the encrypted device. After unlocking, the system will complete its boot process and you can ssh to it [as you normally would](../OpenSSH/client-usage.md).

### systemd based initramfs (built with dracut)

If you are using [dracut](../Dracut.md) instead of [mkinitcpio](../Mkinitcpio.md), you might want to check out [dracut-sshd](https://github.com/gsauthof/dracut-sshd) as an alternative to the above options.

## One-time password-less reboot

Another method that can be used to reboot a remote, headless or otherwise inaccessible system whilst not needing to be at the terminal to type the encrypted root drive password, is to use a temporary [keyfile](System_configuration.md#unlocking-with-a-keyfile). This will need to be placed in a location that is accessible to the kernel at boot, the [cryptkey](System_configuration.md#cryptkey) boot parameter will be needed, and that particular keyfile will need to be registered as a valid key by way of the "cryptsetup luksAddKey" command.

This can be done conveniently with the help of [passless-boot](https://aur.archlinux.org/packages/passless-boot/) (AUR). The procedure described to setup that tool on [the script's readme file](https://gitlab.com/Marcool04/passless-boot) might serve as a template for setting up a home-made solution also. Do take a look at the discussion in the [Security considerations](https://gitlab.com/Marcool04/passless-boot#security-considerations-and-threat-model) section.

## Discard/TRIM support for solid state drives (SSD)

[Solid state drive](../Solid_state_drive.md) users should be aware that, by default, TRIM commands are not enabled by the device-mapper, i.e. block-devices are mounted without the `discard` option unless you override the default.

The device-mapper maintainers have made it clear that TRIM support will never be enabled by default on dm-crypt devices because of the potential security implications.[\[3\]](http://www.saout.de/pipermail/dm-crypt/2011-September/002019.html)[\[4\]](http://www.saout.de/pipermail/dm-crypt/2012-April/002420.html) Minimal data leakage in the form of freed block information, perhaps sufficient to determine the filesystem in use, may occur on devices with TRIM enabled. An illustration and discussion of the issues arising from activating TRIM is available in the [blog](https://asalor.blogspot.de/2011/08/trim-dm-crypt-problems.html) of a *cryptsetup* developer. If you are worried about such factors, keep also in mind that threats may add up: for example, if your device is still encrypted with the previous (cryptsetup \<1.6.0) default cipher `--cipher aes-cbc-essiv`, more information leakage may occur from trimmed sector observation than with the current [default](Device_encryption.md#encryption-options-for-luks-mode). The following cases can be distinguished:

- The device is encrypted with default dm-crypt LUKS mode:
  - By default the LUKS header is stored at the beginning of the device and using TRIM is useful to protect header modifications. If for example a compromised LUKS password is revoked, without TRIM the old header will in general still be available for reading until overwritten by another operation; if the drive is stolen in the meanwhile, the attackers could in theory find a way to locate the old header and use it to decrypt the content with the compromised password. See [cryptsetup FAQ, section 5.19 What about SSDs, Flash and Hybrid Drives?](https://gitlab.com/cryptsetup/cryptsetup/wikis/FrequentlyAskedQuestions#5-security-aspects) and [Full disk encryption on an ssd](https://www.reddit.com/r/archlinux/comments/2f370s/full_disk_encryption_on_an_ssd/ck5p5c5).
  - TRIM can be left disabled if the security issues stated at the top of this section are considered a worse threat than the above bullet. See also [Securely wipe disk#Flash memory](../Securely_wipe_disk.md#flash-memory).
- The device is encrypted with dm-crypt plain mode, or the LUKS header is stored [separately](Specialties.md#encrypted-system-using-a-detached-luks-header):
  - If plausible deniability is required, TRIM should **never** be used because of the considerations at the top of this section, or the use of encryption will be given away.
  - If plausible deniability is not required, TRIM can be used for its performance gains, provided that the security dangers described at the top of this section are not of concern.

> **Warning:** Before enabling TRIM on a drive, make sure the device fully supports TRIM commands, or data loss can occur. See [Solid state drive#TRIM](../Solid_state_drive.md#trim).

Besides enabling discard support in dm-crypt, it is also required to periodically run [fstrim(8)](https://man.archlinux.org/man/fstrim.8) or mount the filesystem (e.g. `/dev/mapper/root` in this example) with the `discard` option in `/etc/fstab`. For details, please refer to the [TRIM](../Solid_state_drive.md#trim) page.

### LUKS2

For a LUKS2 device, TRIM support can be enabled by using the `--allow-discards --persistent` options when opening it. The `allow-discards` flag will be written into the LUKS2 header and the option will be automatically used whenever the LUKS2 device is opened.

> **Note:**
> - Setting new persistent flags via `cryptsetup --persistent` replaces old flags with new ones instead of adding a new flag to the already set flags. This means if you want to enable other flags too, you have to set them all at once.
> - When using OPAL encryption without dm-crypt ([cryptsetup-luksFormat(8)](https://man.archlinux.org/man/cryptsetup-luksFormat.8) option `--hw-opal-only`), discard support does not need to be enabled since there is no dm-crypt layer between the file system and the disk. The mapped device will always pass through discard requests.

```
# cryptsetup --allow-discards --persistent open /dev/sdaX root
```

If the device is already opened, the `open` action will raise an error, in which case, use the [cryptsetup-refresh(8)](https://man.archlinux.org/man/cryptsetup-refresh.8) command instead:

```
# cryptsetup --allow-discards --persistent refresh root
```

You can confirm the flag is persistently set in the LUKS2 header by looking at the `cryptsetup luksDump` output:

`# cryptsetup luksDump /dev/sdaX | grep Flags`
```
Flags:          allow-discards
```

### LUKS1 and plain dm-crypt

For LUKS1 and plain dm-crypt, TRIM support needs to be explicitly enabled when opening the device.

To enable TRIM support during boot, set the following [kernel parameters](../Kernel_parameters.md).

If using the [encrypt](System_configuration.md#using-encrypt-hook) hook:

```
cryptdevice=/dev/sdaX:root:allow-discards
```

If using the [sd-encrypt](System_configuration.md#using-systemd-cryptsetup-generator) hook with systemd-based initramfs:

```
rd.luks.options=discard
```

> **Note:** The `rd.luks.options=discard` kernel option does not have any effect on devices included in the initramfs image's `/etc/crypttab` file (`/etc/crypttab` entries with the `x-initrd.attach` option). You must additionally specify the `discard` option in `/etc/crypttab`.

For devices unlocked via `/etc/crypttab` use option `discard`, e.g.:

`/etc/crypttab`
```
luks-123abcdef-etc UUID=123abcdef-etc none discard
```

When manually unlocking devices on the console use `--allow-discards`.

For example, you can open a device with the `--allow-discards` option to execute a manual *fstrim* command:

```
# cryptsetup --allow-discards open /dev/sdaX root
```

In any case, you can verify whether the device actually was opened with discards by inspecting the `dmsetup table` output:

`# dmsetup table`
```
luks-123abcdef-etc: 0 1234567 crypt aes-xts-plain64 000etc000 0 8:2 4096 1 allow_discards
```

## Disable workqueue for increased solid state drive (SSD) performance

[Solid state drive](../Solid_state_drive.md) users should be aware that, by default, discarding internal read and write workqueue commands are not enabled by the device-mapper, i.e. block-devices are mounted without the `no_read_workqueue` and `no_write_workqueue` option unless you override the default.

The `no_read_workqueue` and `no_write_workqueue` flags were introduced by internal Cloudflare research [Speeding up Linux disk encryption](https://blog.cloudflare.com/speeding-up-linux-disk-encryption/) made while investigating overall encryption performance. One of the conclusions is that internal dm-crypt read and write queues decrease performance for SSD drives. While queuing disk operations makes sense for spinning drives, bypassing the queue and writing data synchronously doubled the throughput and cut the SSD drives' IO await operations latency in half. The patches were upstreamed and are available since [linux](https://archlinux.org/packages/?name=linux) 5.9 and up [\[5\]](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/drivers/md/dm-crypt.c?id=39d42fa96ba1b7d2544db3f8ed5da8fb0d5cb877).

To disable workqueue for LUKS devices unlocked via [crypttab](System_configuration.md#crypttab) use one or more of the desired `no-read-workqueue` or `no-write-workqueue` options. E.g.:

`/etc/crypttab`
```
luks-123abcdef-etc UUID=123abcdef-etc none no-read-workqueue
```

To disable both read and write workqueue add both flags:

`/etc/crypttab`
```
luks-123abcdef-etc UUID=123abcdef-etc none no-read-workqueue,no-write-workqueue
```

With LUKS2 you can set `--perf-no_read_workqueue` and `--perf-no_write_workqueue` as default flags for a device by opening it once with the option `--persistent`. For example:

```
# cryptsetup --perf-no_read_workqueue --perf-no_write_workqueue --persistent open /dev/sdaX root
```

When the device is already opened, the `open` action will raise an error. You can use the `refresh` option in these cases, e.g.:

```
# cryptsetup --perf-no_read_workqueue --perf-no_write_workqueue --persistent refresh root
```

You can confirm which flags are persistently set in the LUKS2 header by looking at the `cryptsetup luksDump` output:

`# cryptsetup luksDump /dev/sdaX | grep Flags`
```
Flags:          no-read-workqueue
```

In any case, you can verify whether the device actually was opened with these flags by inspecting the `dmsetup table` output:

`# dmsetup table`
```
luks-123abcdef-etc: 0 1234567 crypt aes-xts-plain64 000etc000 0 8:2 4096 1 no_read_workqueue
```

> **Note:** Setting new persistent flags via `cryptsetup --persistent` replaces old flags with new ones instead of adding a new flag to the already set flags. This means if you want to enable both `--perf-no_read_workqueue` and `--perf-no_write_workqueue` (or more) you have to set them all at once.

Example for setting both `no_read_workqueue` and `no_write_workqueue` with `cryptsetup`:

```
# cryptsetup --perf-no_read_workqueue --perf-no_write_workqueue --persistent refresh root
```

You can confirm both flags being set by inspecting the LUKS2 `cryptsetup luksDump` output:

`# cryptsetup luksDump /dev/sdaX | grep Flags`
```
Flags:          no-read-workqueue no-write-workqueue
```

## The encrypt hook and multiple disks

> **Note:** This section only concerns unlocking in early userspace (in the initramfs phase). For unlocking devices in late userspace (after switch root), see [dm-crypt/System configuration#Unlocking in late userspace](System_configuration.md#unlocking-in-late-userspace).

> **Tip:** `sd-encrypt` hook supports unlocking multiple devices. They can be specified on the kernel command line or in `/etc/crypttab` with the `x-initrd.attach` option . See [dm-crypt/System configuration#Using systemd-cryptsetup-generator](System_configuration.md#using-systemd-cryptsetup-generator).

The `encrypt` hook only allows for a **single** `cryptdevice=` entry ([archlinux/mkinitcpio/mkinitcpio#231](https://gitlab.archlinux.org/archlinux/mkinitcpio/mkinitcpio/-/issues/231)). In system setups with multiple drives this may be limiting, because *dm-crypt* has no feature to exceed the physical device. For example, take "LVM on LUKS": The entire LVM exists inside a LUKS mapper. This is perfectly fine for a single-drive system, since there is only one device to decrypt. But what happens when you want to increase the size of the LVM? You cannot, at least not without modifying the `encrypt` hook.

The following sections briefly show alternatives to overcome the limitation. The first deals with how to expand a [LUKS on LVM](Encrypting_an_entire_system/luks-on-lvm.md) setup to a new disk. The second with modifying the `encrypt` hook to unlock multiple disks in LUKS setups without LVM.

### Expanding LVM on multiple disks

The management of multiple disks is a basic [LVM](../LVM.md) feature and a major reason for its partitioning flexibility. It can also be used with *dm-crypt*, but only if LVM is employed as the first mapper. In such a [LUKS on LVM](Encrypting_an_entire_system/luks-on-lvm.md) setup the encrypted devices are created inside the logical volumes (with a separate passphrase/key per volume). The following covers the steps to expand that setup to another disk.

> **Warning:** Back up! While resizing filesystems may be standard, keep in mind that operations **may** go wrong and the following might not apply to a particular setup. Generally, extending a filesystem to free disk space is less problematic than shrinking one. This in particular applies when stacked mappers are used, as it is the case in the following example.

#### Adding a new drive

First, it may be desired to prepare a new disk according to [dm-crypt/Drive preparation](Drive_preparation.md). Second, it is partitioned as a LVM, e.g. all space is allocated to `/dev/sdY1` with partition type `8E00` (Linux LVM). Third, the new disk/partition is attached to the existing LVM volume group, e.g.:

```
# pvcreate /dev/sdY1
# vgextend MyStorage /dev/sdY1
```

#### Extending the logical volume

For the next step, the final allocation of the new diskspace, the logical volume to be extended has to be unmounted. It can be performed for the `cryptdevice` root partition, but in this case the procedure has to be performed from an Arch Install ISO.

In this example, it is assumed that the logical volume for `/home` (lv-name `homevol`) is going to be expanded with the fresh disk space:

```
# umount /home
# fsck /dev/mapper/home
# cryptsetup close /dev/mapper/home
# lvextend -l +100%FREE MyStorage/homevol
```

Now the logical volume is extended and the LUKS container comes next:

```
# cryptsetup open /dev/MyStorage/homevol home
# umount /home      # as a safety, in case it was automatically remounted
# cryptsetup --verbose resize home
```

Finally, the filesystem itself is resized:

```
# e2fsck -f /dev/mapper/home
# resize2fs /dev/mapper/home
```

Done! If it went to plan, `/home` can be remounted and now includes the span to the new disk:

```
# mount /dev/mapper/home /home
```

Note that the `cryptsetup resize` action does not affect encryption keys, and these have not changed.

### Modifying the encrypt hook for multiple partitions

Note that [sd-encrypt](System_configuration.md#using-systemd-cryptsetup-generator) supports multiple partitions out of the box. If several (or all) partitions opened this way share the same passphrase, sd-encrypt will try it for each and not ask for it multiple times. This may be an easier alternative to the following.

#### Root filesystem spanning multiple partitions

It is possible to modify the encrypt hook to allow multiple hard drive decrypt root (`/`) at boot. One way:

```
# cp /usr/lib/initcpio/install/encrypt /etc/initcpio/install/encrypt2
# cp /usr/lib/initcpio/hooks/encrypt  /etc/initcpio/hooks/encrypt2
# sed -i "s/cryptdevice/cryptdevice2/" /etc/initcpio/hooks/encrypt2
# sed -i "s/cryptkey/cryptkey2/" /etc/initcpio/hooks/encrypt2
```

Add `cryptdevice2=` to your boot options (and `cryptkey2=` if needed), and add the `encrypt2` hook to your [mkinitcpio.conf](../Mkinitcpio.md#configuration) before rebuilding it. See [dm-crypt/System configuration](System_configuration.md).

#### Multiple non-root partitions

Maybe you have a requirement for using the `encrypt` hook on a non-root partition. Arch does not support this out of the box, however, you can easily change the cryptdev and cryptname values in `/lib/initcpio/hooks/encrypt` (the first one to your `/dev/sd*` partition, the second to the name you want to attribute). That should be enough.

The big advantage is you can have everything automated, while setting up `/etc/crypttab` with an external key file (i.e. the keyfile is not on any internal hard drive partition) can be a pain - you need to make sure the USB/FireWire/... device gets mounted before the encrypted partition, which means you have to change the order of `/etc/fstab` (at least).

Of course, if the [cryptsetup](https://archlinux.org/packages/?name=cryptsetup) package gets upgraded, you will have to change this script again. Unlike `/etc/crypttab`, only one partition is supported, but with some further hacking one should be able to have multiple partitions unlocked.

> **This article or section is out of date.** **Reason:** Update to Grub2 is needed. See [GRUB#RAID](../GRUB/configuration.md#raid), [RAID#Configure mkinitcpio](../RAID.md#configure-mkinitcpio) (Discuss in [Talk:Dm-crypt/Specialties](https://wiki.archlinux.org/title/Talk:Dm-crypt/Specialties))

If you want to do this on a software RAID partition, there is one more thing you need to do. Just setting the `/dev/mdX` device in `/lib/initcpio/hooks/encrypt` is not enough; the `encrypt` hook will fail to find the key for some reason, and not prompt for a passphrase either. It looks like the RAID devices are not brought up until after the `encrypt` hook is run. You can solve this by putting the RAID array in `/boot/grub/menu.lst`, like

```
kernel /boot/vmlinuz-linux md=1,/dev/hda5,/dev/hdb5
```

If you set up your root partition as a RAID, you will notice the similarities with that setup. [GRUB](../GRUB.md) can handle multiple array definitions just fine:

```
kernel /boot/vmlinuz-linux root=/dev/md0 ro md=0,/dev/sda1,/dev/sdb1 md=1,/dev/sda5,/dev/sdb5,/dev/sdc5
```

## Encrypted system using a detached LUKS header

This example follows the same setup as in [dm-crypt/Encrypting an entire system#Plain dm-crypt](Encrypting_an_entire_system/plain-dm-crypt.md), which should be read first before following this guide.

By using a detached header the encrypted blockdevice itself only carries encrypted data, which gives [deniable encryption](https://en.wikipedia.org/wiki/Deniable_encryption) as long as the existence of a header is unknown to the attackers. It is similar to using [plain dm-crypt](Encrypting_an_entire_system/plain-dm-crypt.md), but with the LUKS advantages such as multiple passphrases for the masterkey and key derivation. Further, using a detached header offers a form of two factor authentication with an easier setup than [using GPG or OpenSSL encrypted keyfiles](Specialties.md#using-gpg-luks-or-openssl-encrypted-keyfiles), while still having a built-in password prompt for multiple retries. See [Data-at-rest encryption#Cryptographic metadata](../Data-at-rest_encryption.md#cryptographic-metadata) for more information.

See [dm-crypt/Device encryption#Encryption options for LUKS mode](Device_encryption.md#encryption-options-for-luks-mode) for encryption options before performing the first step to setup the encrypted system partition and creating a header file to use with `cryptsetup`:

```
# dd if=/dev/zero of=header.img bs=16M count=1
# cryptsetup luksFormat --offset 32768 --header header.img /dev/sdX
```

> **Tip:** The `--offset` option allows specifying the start of encrypted data on a device. By reserving a space at the beginning of device you have the option of later [reattaching the LUKS header](Device_encryption.md#restore-using-cryptsetup). The value is specified in 512-byte sectors, see [cryptsetup-luksFormat(8)](https://man.archlinux.org/man/cryptsetup-luksFormat.8) for more details.

Open the container:

```
# cryptsetup open --header header.img /dev/sdX enc
```

Now follow the [LVM on LUKS setup](Encrypting_an_entire_system/plain-dm-crypt.md#preparing-the-non-boot-partitions) to your requirements. The same applies for [preparing the boot partition](Encrypting_an_entire_system.md) on the removable device (because if not, there is no point in having a separate header file for unlocking the encrypted disk). Next move the `header.img` onto it:

```
# mv header.img /mnt/boot
```

Follow the installation procedure up to the mkinitcpio step (you should now be `arch-chroot`ed inside the encrypted system).

> **Tip:** You will notice that since the system partition only has "random" data, it does not have a partition table and by that an `UUID` or a `LABEL`. But you can still have a consistent mapping using the [Persistent block device naming#by-id and by-path](../Persistent_block_device_naming.md#by-id-and-by-path). E.g. using disk id from `/dev/disk/by-id/`.

There are two options for initramfs to support a detached LUKS header.

### Using systemd hook

Set the following [kernel parameters](../Kernel_parameters.md):

```
rd.luks.name=XXXXXXXX-XXXX-XXXX-XXXX-XXXXXXXXXXXX=enc rd.luks.options=XXXXXXXX-XXXX-XXXX-XXXX-XXXXXXXXXXXX=header=/header.img:UUID=ZZZZZZZZ-ZZZZ-ZZZZ-ZZZZ-ZZZZZZZZZZZZ rd.luks.data=XXXXXXXX-XXXX-XXXX-XXXX-XXXXXXXXXXXX=/dev/disk/by-id/your-disk_id
```

- Replace `XXXXXXXX-XXXX-XXXX-XXXX-XXXXXXXXXXXX` with the LUKS super block UUID. It can be acquired with `cryptsetup luksDump header.img` or `blkid -s UUID -o value header.img`.
- Replace `UUID=ZZZZZZZZ-ZZZZ-ZZZZ-ZZZZ-ZZZZZZZZZZZZ` with the block device of volume in which the header file is located.

Alternatively, instead of using the `rd.luks` kernel parameters, the options can be specified in a `/etc/crypttab` file:

`/etc/crypttab`
```
enc	/dev/disk/by-id/your-disk_id	none	x-initrd.attach,header=/header.img:UUID=ZZZZZZZZ-ZZZZ-ZZZZ-ZZZZ-ZZZZZZZZZZZZ
```

Next, modify `/etc/mkinitcpio.conf` [to use systemd](../Mkinitcpio.md) and to include the [file system](../File_systems.md) module for the volume in which the header is located. For example, if it is a [FAT](../FAT.md) volume:

`/etc/mkinitcpio.conf`
```
...
MODULES=(vfat)
...
HOOKS=(base systemd autodetect microcode modconf kms keyboard sd-vconsole block sd-encrypt lvm2 filesystems fsck)
...
```

[Regenerate the initramfs](../Mkinitcpio.md#image-creation-and-activation) and you are done.

> **Note:**
> - When using `/etc/crypttab` entries with the `x-initrd.attach` option, no cryptsetup parameters need to be passed to the kernel command line, since those enties will be added to `/etc/crypttab` in the initramfs.
> - Refrain from using the `luks` and `rd.luks` kernel parameters together with `/etc/crypttab` as it can cause conflicts. See the warning in [dm-crypt/System configuration#Using systemd-cryptsetup-generator](System_configuration.md#using-systemd-cryptsetup-generator) for details.

### Modifying encrypt hook

This method shows how to modify the `encrypt` hook in order to use a detached LUKS header. Now the `encrypt` hook has to be modified to let `cryptsetup` use the separate header ([archlinux/mkinitcpio/mkinitcpio#234](https://gitlab.archlinux.org/archlinux/mkinitcpio/mkinitcpio/-/issues/234); base source and idea for these changes [published on the BBS](https://bbs.archlinux.org/viewtopic.php?pid=1076346#p1076346)). Make a copy so it is not overwritten on a [mkinitcpio](../Mkinitcpio.md) update:

```
# cp /usr/lib/initcpio/hooks/encrypt /etc/initcpio/hooks/encrypt2
# cp /usr/lib/initcpio/install/encrypt /etc/initcpio/install/encrypt2
```

`/etc/initcpio/hooks/encrypt2 (around line 52)`
```
warn_deprecated() {
    echo "The syntax 'root=${root}' where '${root}' is an encrypted volume is deprecated"
    echo "Use 'cryptdevice=${root}:root root=/dev/mapper/root' instead."
}

local headerFlag=false
for cryptopt in ${cryptoptions//,/ }; do
    case ${cryptopt} in
        allow-discards)
            cryptargs="${cryptargs} --allow-discards"
            ;;
        header)
            cryptargs="${cryptargs} --header /boot/header.img"
            headerFlag=true
            ;;
        *)
            echo "Encryption option '${cryptopt}' not known, ignoring." >&2
            ;;
    esac
done

if resolved=$(resolve_device "${cryptdev}" ${rootdelay}); then
    if $headerFlag || cryptsetup isLuks ${resolved} >/dev/null 2>&1; then
        [ ${DEPRECATED_CRYPT} -eq 1 ] && warn_deprecated
        dopassphrase=1
```

Now edit the [mkinitcpio.conf](../Mkinitcpio.md#configuration) to add the `encrypt2` and `lvm2` hooks, the `header.img` to `FILES` and the `loop` to `MODULES`, apart from other configuration the system requires:

`/etc/mkinitcpio.conf`
```
...
MODULES=(loop)
...
FILES=(/boot/header.img)
...
HOOKS=(base udev autodetect microcode modconf kms keyboard keymap consolefont block encrypt2 lvm2 filesystems fsck)
...
```

This is required so the LUKS header is available on boot allowing the decryption of the system, exempting us from a more complicated setup to mount another separate USB device in order to access the header. After this set up [the initramfs](../Mkinitcpio.md#image-creation-and-activation) is created.

Next the [boot loader is configured](Encrypting_an_entire_system.md) to specify the `cryptdevice=` also passing the new `header` option for this setup:

```
cryptdevice=/dev/disk/by-id/your-disk_id:enc:header
```

To finish, following [dm-crypt/Encrypting an entire system#Post-installation](Encrypting_an_entire_system/plain-dm-crypt.md#post-installation) is particularly useful with a `/boot` partition on an USB storage medium.

## Encrypted /boot and a detached LUKS header on USB

> **This article or section is being considered for removal.** **Reason:** This scenario was based on [\[6\]](https://wiki.archlinux.org/index.php?title=Dm-crypt/Encrypting_an_entire_system&oldid=562642#Encrypted_boot_partition_%28GRUB%29), whose structure was then changed with [\[7\]](https://wiki.archlinux.org/index.php?title=Dm-crypt/Encrypting_an_entire_system&diff=next&oldid=562642). (Discuss in [Talk:Dm-crypt/Specialties#Encrypted /boot and a detached LUKS header on USB](https://wiki.archlinux.org/title/Talk:Dm-crypt/Specialties#Encrypted_/boot_and_a_detached_LUKS_header_on_USB))

Rather than embedding the `header.img` and keyfile into the [initramfs](../Arch_boot_process.md#initramfs) image, this setup will make your system depend entirely on the usb key rather than just the image to boot, and on the encrypted keyfile inside of the encrypted boot partition. Since the header and keyfile are not included in the [initramfs](../Arch_boot_process.md#initramfs) image and the custom encrypt hook is specifically for the usb's [by-id](../Persistent_block_device_naming.md#by-id-and-by-path), you will literally need the usb key to boot.

For the usb drive, since you are encrypting the drive and the keyfile inside, it is preferred to cascade the ciphers as to not use the same one twice. Whether a [meet-in-the-middle](https://en.wikipedia.org/wiki/Meet-in-the-middle_attack) attack would actually be feasible is debatable. You can do twofish-serpent or serpent-twofish.

### Preparing the disk devices

`sdb` will be assumed to be the USB drive, `sda` will be assumed to be the main hard drive.

Prepare the devices according to [dm-crypt/Drive preparation](Drive_preparation.md).

#### Preparing the USB key

Use [gdisk](../GPT_fdisk.md) to partition the disk according to the layout [shown here](Encrypting_an_entire_system.md), with the exception that it should only include the first two partitions. So as follows:

`# gdisk /dev/sdb`
```
Number  Start (sector)    End (sector)  Size       Code  Name
   1            2048         1050623   512.0 MiB   EF00  EFI System
   2         1050624         1460223   200.0 MiB   8300  Linux filesystem
```

Before running `cryptsetup`, look at the [Encryption options for LUKS mode](Device_encryption.md#encryption-options-for-luks-mode) and [Ciphers and modes of operation](../Data-at-rest_encryption.md#ciphers-and-modes-of-operation) first to select your desired settings.

[Prepare the boot partition](Encrypting_an_entire_system/luks-on-a-partition.md#preparing-the-boot-partition) but do not `mount` any partition yet and [Format the EFI system partition](../EFI_system_partition.md#format-the-partition).

```
# mount /dev/mapper/cryptboot /mnt
# dd if=/dev/urandom of=/mnt/key.img bs=filesize count=1 iflag=fullblock
# cryptsetup luksFormat /mnt/key.img
# cryptsetup open /mnt/key.img lukskey
```

*filesize* is in bytes but can be followed by a suffix such as `M`. Having too small of a file will get you a nasty `Requested offset is beyond real size of device /dev/loop0` error. As a rough reference, creating a 4M file will encrypt it successfully. You should make the file larger than the space needed since the encrypted loop device will be a little smaller than the file's size.

With a big file, you can use `--keyfile-offset=offset` and `--keyfile-size=size` to navigate to the correct position (see [Gentoo:Custom Initramfs#Encrypted keyfile](https://wiki.gentoo.org/wiki/Custom_Initramfs#Encrypted_keyfile)).

Now you should have `lukskey` opened in a loop device (underneath `/dev/loop1`), mapped as `/dev/mapper/lukskey`.

#### The main drive

```
# truncate -s 16M /mnt/header.img
# cryptsetup --key-file=/dev/mapper/lukskey --keyfile-offset=offset --keyfile-size=size luksFormat /dev/sda --offset 32768 --header /mnt/header.img
```

Pick an *offset* and *size* in bytes (8192 KiB is the maximum keyfile size for `cryptsetup`).

```
# cryptsetup open --header /mnt/header.img --key-file=/dev/mapper/lukskey --keyfile-offset=offset --keyfile-size=size /dev/sda enc
# cryptsetup close lukskey
# umount /mnt
```

Follow [Preparing the logical volumes](Encrypting_an_entire_system/lvm-on-luks.md#preparing-the-logical-volumes) to set up LVM on LUKS.

See [Partitioning#Discrete partitions](../Partitioning.md#discrete-partitions) for recommendations on the size of your partitions.

Once your root partition is mounted, `mount` your encrypted boot partition as `/mnt/boot` and your EFI system partition as `/mnt/efi`.

### Installation procedure and custom encrypt hook

Follow the [installation guide](https://wiki.archlinux.org/title/Installation_guide) up to the `mkinitcpio` step but do not do it yet, and skip the partitioning, formatting, and mounting steps as they have already been done.

In order to get the encrypted setup to work, you need to build your own hook, which is thankfully easy to do and here is the code you need. You will have to follow [Persistent block device naming#by-id and by-path](../Persistent_block_device_naming.md#by-id-and-by-path) to figure out your own `by-id` values for the usb and main hard drive (they are linked -> to `sda` or `sdb`).

You should be using the `by-id` instead of just `sda` or `sdb` because `sdX` can change and this ensures it is the correct device.

You can name `customencrypthook` anything you want, and custom build hooks can be placed in the `hooks` and `install` folders of `/etc/initcpio`. Keep a backup of both files (`cp` them over to the `/home` partition or your user's `/home` directory after you make one). `/usr/bin/ash` is not a typo.

`/etc/initcpio/hooks/customencrypthook`
```
#!/usr/bin/ash

run_hook() {
    modprobe -a -q dm-crypt >/dev/null 2>&1
    modprobe loop
    [ "${quiet}" = "y" ] && CSQUIET=">/dev/null"

    while [ ! -L '/dev/disk/by-id/usbdrive-part2' ]; do
     echo 'Waiting for USB'
     sleep 1
    done

    cryptsetup open /dev/disk/by-id/usbdrive-part2 cryptboot
    mount --mkdir /dev/mapper/cryptboot /mnt
    cryptsetup open /mnt/key.img lukskey
    cryptsetup --header /mnt/header.img --key-file=/dev/mapper/lukskey --keyfile-offset=''offset'' --keyfile-size=''size'' open /dev/disk/by-id/harddrive enc
    cryptsetup close lukskey
    umount /mnt
}
```

`usbdrive` is your USB drive `by-id`, and `harddrive` is your main hard drive `by-id`.

> **Tip:** You could also close `cryptboot` using `cryptsetup close`, but having it open makes it easier to mount for system updates using [Pacman](https://wiki.archlinux.org/title/Pacman) and regenerating the initramfs with [mkinitcpio](../Mkinitcpio.md). The `/boot` partition must be mounted for updates that affect the [kernel](../Kernel.md) or [Initramfs](../Arch_boot_process.md#initramfs), and the initramfs will be automatically regenerated after these updates.

```
# cp /usr/lib/initcpio/install/encrypt /etc/initcpio/install/customencrypthook
```

Now edit the copied file and remove the `help()` section as it is not necessary.

`/etc/mkinitcpio.conf (edit this only do not replace it, these are just excerpts of the necessary parts)`
```
MODULES=(loop)
...
HOOKS=(base udev autodetect microcode modconf kms keyboard keymap consolefont block customencrypthook lvm2 filesystems fsck)
```

The `files=()` and `binaries=()` arrays are empty, and you should not have to replace `HOOKS=(...)` array entirely just edit in `customencrypthook lvm2` after `block` and before `filesystems`, and make sure `systemd` and `encrypt` are removed.

#### Boot loader

Finish the [Installation Guide](https://wiki.archlinux.org/title/Installation_guide#Initramfs) from the `mkinitcpio` step. To boot you would need either [GRUB](../GRUB.md) or [efibootmgr](../Unified_Extensible_Firmware_Interface.md#efibootmgr). Note you can use [GRUB](../GRUB.md) to support the encrypted disks by [Configuring the boot loader](Encrypting_an_entire_system/luks-on-a-partition.md#configuring-the-boot-loader) but editing the `GRUB_CMDLINE_LINUX` is not necessary for this set up.

Or use direct UEFI Secure Boot by generating keys with [cryptboot](https://aur.archlinux.org/packages/cryptboot/) (AUR) then signing the initramfs and kernel and creating a bootable *.efi* file for your EFI system partition with [sbupdate-git](https://aur.archlinux.org/packages/sbupdate-git/) (AUR). Before using cryptboot or sbupdate note this excerpt from [Secure Boot#Using your own keys](../Unified_Extensible_Firmware_Interface/Secure_Boot/implementing-secure-boot.md#using-your-own-keys):

> **Tip:** Note that [cryptboot](https://aur.archlinux.org/packages/cryptboot/) (AUR) requires the encrypted boot partition to be specified in `/etc/crypttab` before it runs, and if you are using it in combination with [sbupdate-git](https://aur.archlinux.org/packages/sbupdate-git/) (AUR), sbupdate expects the `/boot/efikeys/db.*` files created by cryptboot to be capitalized like `DB.*` unless otherwise configured in `/etc/default/sbupdate`. Users who do not use systemd to handle encryption may not have anything in their `/etc/crypttab` file and would need to create an entry.

```
# efibootmgr --create --disk /dev/device --part partition_number --label "Arch Linux Signed" --loader "EFI\Arch\linux-signed.efi" --unicode
```

See [efibootmgr(8)](https://man.archlinux.org/man/efibootmgr.8) for an explanation of the options.

Make sure the boot order puts `Arch Linux Signed` first. If not change it with `efibootmgr --bootorder XXXX,YYYY,ZZZZ --unicode`.

### Changing the LUKS keyfile

> **This article or section is a candidate for merging with [dm-crypt/Device encryption#Keyfiles](Device_encryption.md#keyfiles).** **Notes:** Changing the keyfile is not a required action in this setup. (Discuss in [Talk:Dm-crypt/Specialties](https://wiki.archlinux.org/title/Talk:Dm-crypt/Specialties))

```
# cryptsetup --header /boot/header.img --key-file=/dev/mapper/lukskey --keyfile-offset=offset --keyfile-size=size luksChangeKey /dev/mapper/enc /dev/mapper/lukskey2 --new-keyfile-size=newsize --new-keyfile-offset=newoffset
```

Afterwards, `cryptsetup close lukskey` and [shred](../Securely_wipe_disk.md#shred) or [dd](../Securely_wipe_disk.md#dd) the old keyfile with random data before deleting it, then make sure that the new keyfile is renamed to the same name of the old one: `key.img` or other name.
