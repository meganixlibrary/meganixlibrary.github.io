---
title: "fwupd"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Fwupd"
license: "GFDL-1.3-or-later"
categories: ["Hardware"]
revision: 883483
updated: "2026-08-16"
---

# fwupd

**Related articles**

- [Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md)
- [Unified Extensible Firmware Interface](Unified_Extensible_Firmware_Interface.md)

[fwupd](https://fwupd.org/) is a simple daemon to allow session software to update device firmware on your local machine. It's designed for desktops, but also usable on phones and headless servers.

Supported devices are listed [here](https://fwupd.org/lvfs/devicelist) and [more are to come](https://fwupd.org/vendorlist).

## Installation

[Install](Help/Reading.md#installation-of-packages) the [fwupd](https://archlinux.org/packages/?name=fwupd) package.

Most peripherals can be updated directly in the OS. However, BIOS/UEFI updates generally require UEFI mode (UpdateCapsule), where the firmware applies the update safely on reboot. See [#Setup for UEFI upgrade](Fwupd.md#setup-for-uefi-upgrade) if you intend such use.

### Graphical front-ends

Certain [desktop environments](Desktop_environment.md) front-end solutions have built-in *fwupd* support:

- **Discover** — Software center used with [Plasma](KDE/installation.md#plasma). With the release of KDE Plasma 5.14, a new *fwupd* backend has been implemented in KDE Discover for firmware updates. These firmware updates are shown with other system updates. Part of [plasma](https://archlinux.org/groups/x86_64/plasma/).
  <https://apps.kde.org/discover/> || [discover](https://archlinux.org/packages/?name=discover)

- **GNOME Firmware** — Application to upgrade, downgrade and reinstall firmware on devices supported by *fwupd*. It can unlock locked *fwupd* devices, verify firmware on supported devices and display all releases for a *fwupd* device.
  <https://gitlab.gnome.org/World/gnome-firmware> || [gnome-firmware](https://archlinux.org/packages/?name=gnome-firmware)

- **GNOME Software** — Will check for updates periodically and automatically download firmwares in the background on [GNOME](GNOME.md). After a firmware has been downloaded a popup will be displayed in Gnome Software to perform the update. Part of [gnome](https://archlinux.org/groups/x86_64/gnome/).
  <https://apps.gnome.org/Software/> || [gnome-software](https://archlinux.org/packages/?name=gnome-software)

## Usage

> **This article or section needs expansion.** **Reason:** Need to explain the meaning and usage of the package's other executables and systemd units. (Discuss in [Talk:Fwupd](https://wiki.archlinux.org/title/Talk:Fwupd))

The package provides a `fwupd.service` which will automatically start the *fwupd* daemon when the first query is received. [\[1\]](https://fwupd.org/lvfs/docs/users)

To display all devices detected by *fwupd*:

```
$ fwupdmgr get-devices
```

> **Note:** Listed devices may not be updatable through *fwupd* (*e.g.* Intel integrated graphics). Alternative vendor solutions may be provided instead.

To download the latest metadata from the [Linux Vendor firmware Service (LVFS)](https://fwupd.org/):

```
$ fwupdmgr refresh
```

> **Note:** This can be done automatically by [enabling](Help/Reading.md#control-of-systemd-units) `fwupd-refresh.timer`.

To list updates available for any devices on the system:

```
$ fwupdmgr get-updates
```

To install updates:

```
$ fwupdmgr update
```

> **Note:**
> - Updates that can be applied live will be done immediately.
> - Updates that run at bootup will be staged for the next reboot.
> - The [root user](Users_and_groups.md#overview) may be required to perform certain device updates.
> - Some hardware components may not be covered by *fwupd* and may require updates to be manually applied (such as downloading the required files, flashing them to a USB stick and then manually applying the update). This is specially the case for motherboard (BIOS/UEFI) firmware updates (which go through a process called "Q-Flash" or similar).

## Configuration

### Disable local cache server (passim)

fwupd [v1.9.5](https://gitlab.archlinux.org/archlinux/packaging/packages/fwupd/-/commit/285811556e145288f36ba45fc24c5e80497e9073) from September 2023 introduced a dependency on [passim](https://archlinux.org/packages/?name=passim), a local cache server intended to help reduce LVFS bandwidth usage by making each machine able to serve the metadata file it downloads everyday to others[\[2\]](https://github.com/hughsie/passim)[\[3\]](https://blogs.gnome.org/hughsie/2023/07/28/introducing-passim/).

*passimd* is a daemon which listens for connections on port `27500` from *any IP addresses* (*i.e.* it listens on `0.0.0.0:27500`). This has led to some criticism regarding the security implications[\[4\]](https://github.com/fwupd/fwupd/issues/6721)[\[5\]](https://discussion.fedoraproject.org/t/f40-change-proposal-passim-peer-to-peer-metadata-self-contained/89608/2), and indeed several vulnerabilities were reported just a few weeks later[\[6\]](https://security.opensuse.org/2023/10/27/passim-local-caching-server.html)[\[7\]](https://www.openwall.com/lists/oss-security/2023/10/27/4).

On Arch the request from [FS#79614](https://bugs.archlinux.org/task/79614) to make the dependency optional at compile-time was denied because it would require creating a split-package for a library.

As a consequence, if you wish to disable *passimd* you should follow the advice given by the author[\[8\]](https://people.freedesktop.org/~hughsient/temp/Passim.pdf): [add](Help/Reading.md#append-add-create-edit) `P2pPolicy=nothing` to `/etc/fwupd/fwupd.conf` under the `[fwupd]` section and [mask](Help/Reading.md#control-of-systemd-units) `passim.service`.

## Setup for UEFI upgrade

> **Warning:** An update to your UEFI firmware may discard the current [boot loader](Arch_boot_process.md#boot-loader) installation. It may be necessary to recreate the NVRAM entry (for example using [efibootmgr](Unified_Extensible_Firmware_Interface.md#efibootmgr)) after the firmware update has been installed successfully.

The following requirements should be met:

1. Make sure you are booted in [UEFI](Unified_Extensible_Firmware_Interface.md) mode, because it will not work in legacy boot mode.
2. Verify [your EFI variables are accessible](Unified_Extensible_Firmware_Interface.md#requirements-for-uefi-variable-support).
3. Mount your [EFI system partition](EFI_system_partition.md) (ESP) properly. `esp` is used to denote the mountpoint in this section.
4. Make sure the dependency [udisks2](https://archlinux.org/packages/?name=udisks2) is installed and the associated systemd unit is started before fwupd unit; it will provide UEFI firmware upgrade support.

### Prepare ESP

*fwupd* will copy all the necessary files over to the `esp`, but for this to work, a basic folder layout must be present on your `esp`; this constitutes the creation of an `EFI` directory on your `esp`:

> **Note:** Depending on your boot loader or the presence of other operating systems, this directory may already exist.

```
# mkdir esp/EFI/
```

> **Warning:** The `EFI` directory **must** be in all upper-case; if you used lower-case, *fwupd* may detect the `esp` as `esp/efi/` and look for `esp/efi/EFI/` instead.

[Restart](Help/Reading.md#control-of-systemd-units) the `fwupd.service` unit afterwards. You can now `fwupdmgr refresh` and `fwupdmgr update`. You will be prompted to reboot (into the firmware updater).

> **Note:** On some devices, for example the [Lenovo ThinkPad P50](Lenovo_ThinkPad_P50.md) laptop, the firmware updater displays a **black screen without any messages**—do not panic, and **do not** interrupt or force-reset the device. After a few seconds, or minutes, depending on the update—the machine will be rebooted back into the operating system.

### Secure Boot

Currently, *fwupd* relies on [shim](Unified_Extensible_Firmware_Interface/Secure_Boot/implementing-secure-boot.md#shim) to chainload the *fwupd* EFI binary on systems with [Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md) enabled; for this to work, *shim* has to be installed correctly.

#### Using your own keys

##### Assisted process with sbctl

You can sign the UEFI executable with [sbctl](https://archlinux.org/packages/?name=sbctl). For an explanation of how to setup sbctl, see [Unified Extensible Firmware Interface/Secure Boot with sbctl](Unified_Extensible_Firmware_Interface/Secure_Boot/implementing-secure-boot.md#assisted-process-with-sbctl).

```
# sbctl sign -s -o /usr/lib/fwupd/efi/fwupdx64.efi.signed /usr/lib/fwupd/efi/fwupdx64.efi
```

Then after each update of [fwupd](https://archlinux.org/packages/?name=fwupd), the UEFI executable will be automatically signed, thanks to the sbctl [pacman hook](https://wiki.archlinux.org/title/Pacman#Hooks) (`/usr/share/libalpm/hooks/zz-sbctl.hook`).

Finally, you have to set `DisableShimForSecureBoot` in `/etc/fwupd/fwupd.conf` and restart `fwupd.service`:

`/etc/fwupd/fwupd.conf`
```
...

[uefi_capsule]
DisableShimForSecureBoot=true
```

##### Manual process

Alternatively, you can manually sign the UEFI executable used to perform upgrades, which is located in `/usr/lib/fwupd/efi/fwupdx64.efi`. The signed UEFI executable is expected in `/usr/lib/fwupd/efi/fwupdx64.efi.signed`. Using [sbsigntools](https://archlinux.org/packages/?name=sbsigntools), this can be achieved by running:

```
# sbsign --key keyfile --cert certfile /usr/lib/fwupd/efi/fwupdx64.efi
```

To automatically sign this file when installed or upgraded, a [Pacman hook](https://wiki.archlinux.org/title/Pacman#Hooks) can be used:

`/etc/pacman.d/hooks/sign-fwupd-secureboot.hook`
```
[Trigger]
Operation = Install
Operation = Upgrade
Type = Path
Target = usr/lib/fwupd/efi/fwupdx64.efi

[Action]
When = PostTransaction
Exec = /usr/bin/sbsign --key keyfile --cert certfile /usr/lib/fwupd/efi/fwupdx64.efi
Depends = sbsigntools
```

Make sure to replace `keyfile` and `certfile` with the corresponding paths of your keys.

Instead of a pacman hook, you can also create a symlink from `/usr/lib/fwupd/efi/fwupdx64.efi` to `/usr/lib/fwupd/efi/fwupdx64.efi.signed`, and add the file to the `EXTRA_SIGN` list in `/etc/sbupdate.conf`.

Finally, you have to set `DisableShimForSecureBoot` in `/etc/fwupd/fwupd.conf` and restart `fwupd.service`:

`/etc/fwupd/fwupd.conf`
```
...

[uefi_capsule]
DisableShimForSecureBoot=true
```

> **Note:**
> - If you set this up before *fwupd* 1.9, this option is located in `/etc/fwupd/uefi_capsule.conf`.
> - If you set this up before *fwupd* 1.4, be aware of the subtle change to the configuration option name.

See <https://github.com/fwupd/fwupd/issues/669> for more information.

## Troubleshooting

### Stuck when rebooting

`fwupdmgr update` reports no error, but the reboot it prompts stuck and holding the power button has no response. Try switching off the power, or press the reset button (on a laptop, it might be a hole on the back) to force-reboot.

### No error but no upgrade on reboot

**Symptom:** `fwupdmgr update` reports no error and prompts for reboot (e.g., on BIOS update). However, the system reboots normally (or stuck) and the firmware update does NOT happen.

**Possible cause:** In BIOS settings changing the boot order must be allowed.

**Possible other solution if there are multiple updates pending:** Try updating packages one at a time. Use the following to select packages:

```
$ fwupdmgr update update_ID
```

(Where `update_ID` is something like `f95c9218acd12697af946874bfe4239587209232`.)

### read-only filesystem error

At least `fwupdmgr` 1.5.2 deduces the wrong mount point if [bind is used to mount the EFI system partition to /boot](EFI_system_partition.md#using-bind-mount). Consequently it fails to write the UEFI update file to `/boot/EFI/arch/fw` (`fwupdmgr` while it should be written to `esp/EFI/arch/fw`.) This results in a (misleading) `file system is read-only` error message. In case the update was performed by `Discover` (or any other fwupd-capable Update GUI), no error or misleading errors may be shown.

As a workaround, run `umount /boot` first if it was bind-mounted to `esp/EFI/arch` before, then run `fwupdmgr update` to write the UEFI update file to `esp/EFI/arch/fw`, `mount /boot` and reboot the system to perform the UEFI update.

### UEFI ESP partition not detected or configured

> **This article or section is out of date.** **Reason:** This is no longer supported by fwupd. See [this github issue](https://github.com/fwupd/fwupd/issues/8945#issuecomment-2993821262) (Discuss in [Talk:Fwupd](https://wiki.archlinux.org/title/Talk:Fwupd))

If the EFI system partition (ESP) is still not detected after all requirements in [#Setup for UEFI upgrade](Fwupd.md#setup-for-uefi-upgrade) are met, the mount point can be specified manually:

`/etc/fwupd/fwupd.conf`
```
[fwupd]
EspLocation=/efi
```

See [the relevant article](https://github.com/fwupd/fwupd/wiki/PluginFlag:esp-not-found) in the *fwupd* wiki for additional reasons that this might occur.

Setting the ESP location prevents `fwupdx64.efi` from being installed in unwanted EFI system partitions located on other disks.

### MSR plugin is failing to load

The MSR plugin allows querying the state of DCI, a debugging interface available for Intel CPUs that should be disabled on production machines according to [fwupd's documentation](https://github.com/fwupd/fwupd/blob/master/plugins/msr/README.md).

This plugin needs the `msr` kernel module loaded. `msr` is a built-in kernel module in all the official Arch Linux kernel packages, but unofficial kernel packages might have it as a loadable kernel module. In the latter case, we need to explicitly [load the module at boot](Kernel_module.md#automatic-module-loading).
