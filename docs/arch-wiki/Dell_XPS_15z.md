---
title: "Dell XPS 15z"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Dell_XPS_15z"
license: "GFDL-1.3-or-later"
categories: ["Dell"]
revision: 830980
updated: "2025-04-05"
---

# Dell XPS 15z

> **This article or section is out of date.** **Reason:** This page is ancient (Discuss in [Talk:Laptop#Old laptop pages](https://wiki.archlinux.org/title/Talk:Laptop#Old_laptop_pages))

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| Ethernet |  | Yes |
| Wireless |  | Yes |
| Audio |  | Yes |
| Bluetooth |  | Yes |
| Touchpad |  | Yes |
| GPU (Intel) |  | Yes |
| GPU (Nvidia) |  | Yes |
| Webcam |  | Yes |
| Card reader |  | Yes |

## Hangs on boot

Sometimes when booting the laptop with the default kernel it would hang at uevent detection. To prevent this from happening, append the following to the [kernel parameters](Kernel_parameters.md):

```
nox2apic
```

## Graphics

Dell XPS 15z has two graphics processors installed, Intel integrated graphics and NVIDIA GeForce GT 525M. The NVIDIA card is using [Optimus](NVIDIA_Optimus.md) technology.

See [Intel](Intel_graphics.md) for details on using the Intel GPU.

### Using Bumblebee

Another way, which allows to use Optimus technology is [Bumblebee](Bumblebee.md).

### Video Performance

Using the Intel card without any modifications can result in poor video performance. A quick fix is to edit boot options of your [boot loader](Arch_boot_process.md#boot-loader) and append the following to the [kernel parameters](Kernel_parameters.md):

```
i915.semaphores=1
```

### Boot time errors

If you encounter boot time errors with Intel graphics, add the `i915` and `intel_agp` modules to `MODULES` in `/etc/mkinitcpio.conf`:

`/etc/mkinitcpio.conf`
```
...
MODULES=(intel_agp i915)
```

Then [regenerate the initramfs](Mkinitcpio.md#image-creation-and-activation).

## Touchpad and keyboard

The touchpad is fully supported in kernels 3.9 and later. Make sure to install `xf86-input-synaptics` as well as a program such as synaptiks so that you can customize all of the features.

### Keyboard is not working

In case your keyboard is not working after installing Arch, or after upgrading older installation append the following to your [kernel parameters](Kernel_parameters.md):

```
acpi=noirq
```

As mentioned above, this problem should not occur in new installations, although may in some cases of customized installs.

## Card Reader

To make the card reader function enter the following command:

```
# echo 1 > /sys/bus/pci/rescan
```

This will allow it to auto mount cards until the next reboot.
