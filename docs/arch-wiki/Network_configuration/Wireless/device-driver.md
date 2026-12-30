---
title: "Network configuration/Wireless: Device driver"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Network_configuration/Wireless#Device_driver"
license: "GFDL-1.3-or-later"
aliases: ["Wi-Fi", "Wireless", "Wireless network configuration"]
categories: ["Wireless networking", "Network configuration"]
revision: 886317
updated: "2026-09-27"
part_of: "Network_configuration/Wireless.md"
---

# Network configuration/Wireless: Device driver

The default Arch Linux kernel is *modular*, meaning many of the drivers for machine hardware reside on the hard drive and are available as [modules](../../Kernel_module.md). At boot, [udev](../../Udev.md) takes an inventory of your hardware and loads appropriate modules (drivers) for your corresponding hardware, which will in turn allow creation of a network *interface*.

Some wireless chipsets also require firmware, in addition to a corresponding driver. Many firmware images are provided by the [linux-firmware](https://archlinux.org/packages/?name=linux-firmware) package; however, proprietary firmware images are not included and have to be installed separately. This is described in [#Installing driver/firmware](device-driver.md#installing-driverfirmware).

> **Note:** If the proper module is not loaded by udev on boot, simply [load it manually](../../Kernel_module.md#manual-module-handling). If udev loads more than one driver for a device, the resulting conflict may prevent successful configuration. Make sure to [blacklist](../../Kernel_module.md#blacklisting) the unwanted module.

## Check the driver status

To check if the driver for your card has been loaded, check the output of the `lspci -k` or `lsusb -v` command, depending on if the card is connected by PCIe or USB. You should see that some kernel driver is in use, for example:

`$ lspci -knnd ::0280`
```
00:14.3 Network controller [0280]: Intel Corporation BE201 320MHz [8086:a840] (rev 10)
	Subsystem: Intel Corporation Device [8086:00e4]
	Kernel driver in use: iwlwifi
	Kernel modules: iwlwifi
```

> **Note:**
> - If the card is a USB device, running `dmesg | grep usbcore` as root should give something like `usbcore: registered new interface driver rtl8187` as output.
> - If you do not see the card at all, it may not be seated/plugged in properly in its M.2 slot/PCIe slot/USB port. Try re-plugging it in.

Also check the output of the `ip link` command to see if a wireless interface was created; usually the naming of the wireless [network interfaces](../../Network_configuration.md#network-interfaces) starts with the letters "wl", e.g. `wlan0` or `wlp2s0`. Then bring the interface up with:

```
# ip link set interface up
```

For example, assuming the interface is `wlan0`, this is `ip link set wlan0 up`.

> **Note:**
> - If you get errors like `RTNETLINK answers: Operation not possible due to RF-kill`, make sure that the device is not hard-blocked or soft-blocked. See [#Rfkill caveat](tips-and-tricks.md#rfkill-caveat) for details.
> - If you get the error message `SIOCSIFFLAGS: No such file or directory`, it most certainly means that your wireless chipset requires a firmware to function.

Check kernel messages for firmware being loaded:

`# dmesg | grep firmware`
```
[    3.347770] iwlwifi 0000:00:14.3: Direct firmware load for iwlwifi-bz-b0-fm-c0-99.ucode failed with error -2
[    3.351615] iwlwifi 0000:00:14.3: loaded firmware version 98.d661c37c.0 bz-b0-fm-c0-98.ucode op_mode iwlmld
```

If there is no relevant output, check the messages for the full output for the module you identified earlier (`iwlwifi` in this example) to identify the relevant message or further issues:

`# dmesg | grep iwlwifi`
```
[    3.330590] iwlwifi 0000:00:14.3: enabling device (0000 -> 0002)
[    3.347075] iwlwifi 0000:00:14.3: Detected crf-id 0xbadcafe, cnv-id 0x1080900 wfpm id 0x80005b20
[    3.347090] iwlwifi 0000:00:14.3: PCI dev a840/00e4, rev=0x461, rfid=0x20112200
[    3.347092] iwlwifi 0000:00:14.3: Detected Intel(R) Wi-Fi 7 BE201 320MHz
[    3.347770] iwlwifi 0000:00:14.3: Direct firmware load for iwlwifi-bz-b0-fm-c0-99.ucode failed with error -2
[    3.351213] iwlwifi 0000:00:14.3: TLV_FW_FSEQ_VERSION: FSEQ Version: 0.0.4.196
[    3.351615] iwlwifi 0000:00:14.3: loaded firmware version 98.d661c37c.0 bz-b0-fm-c0-98.ucode op_mode iwlmld
[    3.914194] iwlwifi 0000:00:14.3: Detected RF FM, rfid=0x20112200
[    3.914986] iwlwifi 0000:00:14.3: loaded PNVM version 752be616
```

If the kernel module is successfully loaded and the interface is up, you can skip the next section.

## Installing driver/firmware

Check the following lists to discover if your card is supported:

- See the table of [existing Linux wireless drivers](https://wireless.wiki.kernel.org/en/users/drivers) and follow to the specific driver's page, which contains a list of supported devices. There is also a [List of Wi-Fi Device IDs in Linux](https://wikidevi.wi-cat.ru/List_of_Wi-Fi_Device_IDs_in_Linux).
- The [Ubuntu Wiki](https://help.ubuntu.com/community/WifiDocs/WirelessCardsSupported) has a good list of wireless cards and whether or not they are supported either in the Linux kernel or by a user-space driver (includes driver name).
- [Linux Wireless Support](http://linux-wless.passys.nl/) and The Linux Questions' [Hardware Compatibility List](https://web.archive.org/web/20110711100256/http://www.linuxquestions.org/hcl/index.php?cat=10) (HCL) also have a good database of kernel-friendly hardware.

Note that some vendors ship products that may contain different chip sets, even if the product identifier is the same. Only the USB ID (for USB devices) or PCI ID (for PCIe devices) is authoritative.

If your wireless card is listed above, follow the [#Troubleshooting drivers and firmware](troubleshooting-drivers-and-firmware.md) subsection of this page, which contains information about installing drivers and firmware of some specific wireless cards. Then [check the driver status](device-driver.md#check-the-driver-status) again.

If your wireless card is not listed above, it is likely supported only under Windows (some Broadcom, 3com, etc). For these, you can try to use [ndiswrapper](troubleshooting-drivers-and-firmware.md#ndiswrapper).
