---
title: "Broadcom wireless"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Broadcom_wireless"
license: "GFDL-1.3-or-later"
aliases: ["Broadcom"]
categories: ["Wireless networking"]
revision: 884194
updated: "2026-09-02"
---

# Broadcom wireless

**Related articles**

- [Wireless](Network_configuration/Wireless.md)

This article details how to install and setup a Broadcom wireless network device.

## History

Broadcom has a noted history with its support for Wi-Fi devices regarding GNU/Linux. For a good portion of its initial history, Broadcom devices were either entirely unsupported or required the user to tinker with the firmware. The limited set of wireless devices that were supported were done so by a reverse-engineered driver. The reverse-engineered `b43` driver was introduced in the 2.6.24 kernel.

In August 2008, Broadcom released the [802.11 Linux STA driver](https://www.broadcom.com/support/802.11/linux_sta.php) officially supporting Broadcom wireless devices on GNU/Linux. This is a restrictively licensed driver and it does not work with hidden ESSIDs, but Broadcom promised to work towards a more open approach in the future.

In September 2010, Broadcom [released](https://lwn.net/Articles/404248/) a fully open source driver. The [brcm80211](https://wireless.wiki.kernel.org/en/users/drivers/brcm80211) driver was introduced in the 2.6.37 kernel and in the 2.6.39 kernel it was sub-divided into the `brcmsmac` and `brcmfmac` drivers.

The types of available drivers are:

| Driver | Description |
|---|---|
| brcm80211 | Kernel driver mainline version |
| b43 | Kernel driver reverse-engineered version |
| broadcom-wl | Broadcom driver with restricted license |

## Driver selection

To know what driver(s) are operable on the computer's Broadcom wireless network device, the [device ID](https://en.wikipedia.org/wiki/PCI_configuration_space) and chipset name will need to be detected. Cross-reference them with the driver list of devices supported by the [brcm80211](https://wireless.docs.kernel.org/en/latest/en/users/drivers/brcm80211.html#supported-chips) and [b43](https://wireless.docs.kernel.org/en/latest/en/users/drivers/b43.html#list-of-hardware) drivers.

Check if your device is supported by the builtin kernel driver [brcm80211](https://wireless.docs.kernel.org/en/latest/en/users/drivers/brcm80211.html#supported-chips) first before resorting to other drivers.

```
$ lspci -vnn -d 14e4:
```

## Installation

### brcm80211

The kernel contains two built-in open-source drivers: **brcmfmac** for native FullMAC and **brcmsmac** for mac80211-based SoftMAC. They should be automatically loaded when booting.

> **Note:**
> - **brcmfmac** supports newer chipsets, and supports AP mode, P2P mode, or hardware encryption.
> - **brcmsmac** only supports old chipsets like BCM4313, BCM43224, BCM43225.

Chips supported by the brcm80211 driver can be found in [\[1\]](https://wireless.wiki.kernel.org/en/users/drivers/brcm80211).

#### BCM43602 802.11ac Wireless LAN SoC

BCM43602 needs the `brcmfmac.feature_disable=0x82000` [kernel parameter](Kernel_parameters.md) as tested with PCI Device ID `14e4:43ba` (see [BBS#298025](https://bbs.archlinux.org/viewtopic.php?id=298025&p=2)).

### b43

Two reverse-engineered open-source drivers are built-in to the kernel: **b43** and **b43legacy**. b43 supports most newer Broadcom chipsets, while the b43legacy driver only supports the early BCM4301 and BCM4306 rev.2 chipsets. To avoid erroneous detection of your Wi-Fi cards chipset, [blacklist](Kernel_module.md#blacklisting) the unused driver.

Both of these drivers require non-free firmware to function. Install [b43-firmware](https://aur.archlinux.org/packages/b43-firmware/) (AUR), [b43-firmware-classic](https://aur.archlinux.org/packages/b43-firmware-classic/) (AUR), or [b43legacy-firmware](https://aur.archlinux.org/packages/b43legacy-firmware/) (AUR) depending on the chipset.

> **Note:**
> - If unsure which firmware package you need, check the output of [dmesg](Core_utilities.md#essentials) and search for "b43". If you see a message like `Loading firmware b43/ucode4.fw`, you need either [b43-firmware](https://aur.archlinux.org/packages/b43-firmware/) (AUR) or [b43-firmware-classic](https://aur.archlinux.org/packages/b43-firmware-classic/) (AUR). If you see a message like `Loading firmware b43legacy/ucode4.fw`, you need the [b43legacy-firmware](https://aur.archlinux.org/packages/b43legacy-firmware/) (AUR) package.
> - BCM4306 rev.3, BCM4311, BCM4312 and BCM4318 rev.2 have been noticed to experience problems with **b43-firmware**. Use [b43-firmware-classic](https://aur.archlinux.org/packages/b43-firmware-classic/) (AUR) or [b43legacy-firmware](https://aur.archlinux.org/packages/b43legacy-firmware/) (AUR) for these cards instead.
> - BCM4331 noticed to have problems with **b43-firmware-classic**. Use [b43-firmware](https://aur.archlinux.org/packages/b43-firmware/) (AUR) for this card instead, or switch to [broadcom-wl](Broadcom_wireless.md#broadcom-wl) for a more stable experience.

The `b43` should be loaded automatically, but you may need to explicitly [load the module at boot](Kernel_module.md#automatic-module-loading).

### broadcom-wl

> **Warning:** May result in [Kernel Oops and system instability](https://gitlab.archlinux.org/archlinux/packaging/packages/broadcom-wl/-/issues/1) on Linux 5.18 (or later) on systems [11th Gen and newer](https://www.intel.com/content/www/us/en/newsroom/opinion/intel-cet-answers-call-protect-common-malware-threats.html) due to an incompatibility with [Indirect Branch Tracking](https://edc.intel.com/content/www/us/en/design/ipla/software-development-platforms/client/platforms/alder-lake-desktop/12th-generation-intel-core-processors-datasheet-volume-1-of-2/007/indirect-branch-tracking/). You can disable it by setting the `ibt=off` [kernel parameter](Kernel_parameters.md) from the [boot loader](Arch_boot_process.md#boot-loader). Be aware, this security feature is responsible for [mitigating a class of exploit techniques.](https://lwn.net/Articles/889475/)

Install the [broadcom-wl-dkms](https://archlinux.org/packages/?name=broadcom-wl-dkms) package.

To compile the broadcom-wl module, it will also be necessary to install the appropriate headers package(s) for your installed kernel(s) (e.g. [linux-headers](https://archlinux.org/packages/?name=linux-headers) for [linux](https://archlinux.org/packages/?name=linux)). When either [broadcom-wl-dkms](https://archlinux.org/packages/?name=broadcom-wl-dkms) or the kernel is updated, the broadcom-wl kernel module will be automatically recompiled thanks to the [DKMS](Dynamic_Kernel_Module_Support.md) [pacman hook](https://wiki.archlinux.org/title/Pacman#Hooks).

## Known issues

### Ethernet card is not detected

Broadcom wireless module has a history of conflicting with Broadcom Ethernet module.

Due to conflicts between `wl` (wireless module) and `tg3` (Ethernet module), `tg3` is now blacklisted as of [broadcom-wl-dkms](https://archlinux.org/packages/?name=broadcom-wl-dkms) 6.30.223.271-27[\[2\]](https://gitlab.archlinux.org/archlinux/packaging/packages/broadcom-wl-dkms/-/commit/02389ab5e4c8da6fb9c7d0d51a4a175a9b57a26a). See also [FS#70476](https://bugs.archlinux.org/task/70476).

### Older Broadcom drivers not allowing connections

Broadcom chips BCM4360 or lower **do not** support modern security connection methods such as WPA3. WPA2 or alternative security methods are necessary for certain network connections to handshake.

## Troubleshooting

### Setting broadcom-wl in monitor mode

Monitor mode is used to capture 802.11 frames over the air. This can be useful for diagnosing issues on a network or testing the security of your wireless network. Often, monitor mode is required to capture certain frames for wireless penetration testing, but it may be unethical or even illegal to capture frames on any network you do not own, manage or have permission to perform penetration testing against.

To set broadcom-wl in monitor mode you have to set 1 to `/proc/brcm_monitor0`:

```
# echo 1 > /proc/brcm_monitor0
```

It will create a new network interface called `prism0`.

To work in monitor mode, use this newly created network interface.

### Device inaccessible after kernel upgrade

Since the 3.3.1 kernel the **bcma** module was introduced. If using a **brcm80211** driver be sure it has not been [blacklisted](Kernel_module.md#blacklisting). It should be blackisted if using a **b43** driver.

### Device with broadcom-wl driver not working/showing

Be sure the correct modules are blacklisted and occasionally it may be necessary to blacklist the **brcm80211** drivers if accidentally detected before the **wl** driver is loaded. Furthermore, update the modules dependencies `depmod -a`, verify the wireless interface with `ip addr`, kernel upgrades will require an upgrade of the non-[DKMS](Dynamic_Kernel_Module_Support.md) package.

### Interface is showing but not allowing connections

Append the following [kernel parameter](Kernel_parameters.md):

```
b43.allhwsupport=1
```

### Suppressing console messages

You may continuously get some verbose and annoying messages during the boot, similar to

```
phy0: brcms_ops_bss_info_changed: arp filtering: enabled true, count 0 (implement)
phy0: brcms_ops_bss_info_changed: qos enabled: false (implement)
phy0: brcms_ops_bss_info_changed: arp filtering: enabled true, count 1 (implement)
enabled, active
```

To disable those messages, increase the loglevel of printk messages that get through to the console - see [Silent boot#sysctl](Silent_boot.md#sysctl).

### Device BCM43241 not detected

This device will not display with either `lspci` nor `lsusb`; there is no known solution yet.

### Device BCM43241 EFI Vars

As per [the driver page](https://wireless.wiki.kernel.org/en/users/drivers/brcm80211) it may be necessary to copy the efi vars before the driver will operate correctly. However the expected path depends on your system.

`# dmesg | grep bcrm`
```
...
Direct firmware load for bcrm/your driver.your device failed with error -2
```

Write the efi vars into the referenced location, e.g. on a thinkpad tablet:

```
$ cat /sys/firmware/efi/efivars/nvram-74b00bd9-805a-4d61-b51f-43268123d113 > /lib/firmware/brcm/brcmfmac43241b5-sdio.LENOVO-20C1002PUK.txt
```

### Connection is unstable with some routers

If no other approaches help, install [linux-lts](https://archlinux.org/packages/?name=linux-lts), or use a [previous driver version](https://wiki.archlinux.org/title/Downgrading_packages).

### No 5GHz for BCM4360 (14e4:43a0) / BCM43602 (14e4:43ba) devices

Issue appears to be linked to a [channel issue](https://askubuntu.com/questions/749420/wireless-lost-ability-to-use-5ghz-pce-ac68). Changing the wireless channel to a lower channel number (like 40 or, if your router show MHz instead of channel numbers, like 5200 MHz or 5280 MHz) seems to allow connection to 5GHz bands. If your router has the same SSID for the 2.4GHZ and 5GHZ, this can fix problems with your wireless connection being unstable or very slow.

### Device works intermittently

In some cases (e.g. using BCM4331 and [b43-firmware](https://aur.archlinux.org/packages/b43-firmware/) (AUR)), Wi-Fi connection works intermittently. One way to fix this is to check if the card is *hard-blocked* or *soft-blocked* by kernel, and if it is, unblock it with [rfkill](Network_configuration/Wireless/tips-and-tricks.md#rfkill-caveat).

### SSH freeze for BCM4331 with b43

The [b43-firmware](https://aur.archlinux.org/packages/b43-firmware/) (AUR) driver has been observed hanging in ssh sessions with BCM4331. [Installing broadcom-wl](Broadcom_wireless.md#broadcom-wl) and removing b43 solves it.

### BRCM43430 not found during installation

If you have a brcm43430 connected via SDIO, you are unable to see the device after booting the installation ISO, because in the delivered image is missing a default parameter file for the device: `brcmfmac43430-sdio.txt`.

To overcome the problem, you have to download [brcmfmac43430-sdio.txt](https://github.com/armbian/firmware/blob/master/brcm/brcmfmac43430-sdio.txt) on another machine, and copy it on a different pendrive.

After booting the install ISO you need to copy the file to the `/lib/firmware/brcm/` directory. Then follow these steps in order to activate it:

- [stop](Help/Reading.md#control-of-systemd-units) `iwd.service`
- [unload the kernel module](Kernel_module.md#manual-module-handling): `modprobe -r brcmfmac`
- [load the kernel module](Kernel_module.md#manual-module-handling): `modprobe brcmfmac`
- [start](Help/Reading.md#control-of-systemd-units) `iwd.service`

After that you can start *iwctl* that now should find your device, and proceed with the installation as usual.

After completing the installation, do not forget to copy the file to the target disk to the same location.

### Slow (1Mbps or less) internet speeds

If you are using the kernel driver along with certain Broadcom laptop Wi-Fi cards, you may experience extremely slow or even unusable internet speeds. This can be fixed by [|installing broadcom-wl](Broadcom_wireless.md#broadcom-wl) and rebooting.

### brcmfmac suspension crash

Some users report that systems using the `brcmfmac` driver (notably the Broadcom 4352 chipset on MacBookPro12,1 and similar hardware) experience Wi-Fi failures after suspending. Symptoms may include:

- Device failing to suspend
- No Wi-Fi networks visible after suspend attempt (or no Wi-Fi networks after resume)
- Wireless interface not functioning
- *dmesg* logs showing driver errors or timeouts

This appears to be a race condition during suspend, where the driver is not properly unloaded before power state changes occur.

A workaround is unloading the `brcmfmac` module before suspend and reload it after resume by systemd service:

`/etc/systemd/system/brcmfmac-reload.service`
```
[Unit]
Before=sleep.target
[Service]
Type=oneshot
ExecStart=/bin/bash -c 'sleep 2 && exec modprobe -r brcmfmac'
ExecStop=/bin/modprobe brcmfmac
[Install]
WantedBy=sleep.target
```

### Crashes on older Apple hardware

Older Apple laptops (namely MacBookAir4,1 & MacBookAir4,2) with Broadcom chipsets (notably BCM4353) can experience complete system freezes, especially when the device is under load. This appears to be an issue with PCI MSI support and can be worked around using the `pci=nomsi` [kernel parameter](Kernel_parameters.md).
