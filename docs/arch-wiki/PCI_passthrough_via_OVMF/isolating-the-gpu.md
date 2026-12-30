---
title: "PCI passthrough via OVMF: Isolating the GPU"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/PCI_passthrough_via_OVMF#Isolating_the_GPU"
license: "GFDL-1.3-or-later"
categories: ["Virtualization"]
revision: 883556
updated: "2026-08-18"
part_of: "PCI_passthrough_via_OVMF.md"
---

# PCI passthrough via OVMF: Isolating the GPU

In order to assign a device to a virtual machine, this device and all those sharing the same IOMMU group must have their driver replaced by a stub driver or a VFIO driver in order to prevent the host machine from interacting with them. In the case of most devices, this can be done on the fly right before the virtual machine starts.

However, due to their size and complexity, GPU drivers do not tend to support dynamic rebinding very well, so you cannot just have some GPU you use on the host be transparently passed to a virtual machine without having both drivers conflict with each other. Because of this, it is generally advised to bind those placeholder drivers manually before starting the virtual machine, in order to stop other drivers from attempting to claim it.

The following section details how to configure a GPU so those placeholder drivers are bound early during the boot process, which makes said device inactive until a virtual machine claims it or the driver is switched back. This is the preferred method, considering it has less caveats than switching drivers once the system is fully online.

> **Warning:** Once you reboot after this procedure, whatever GPU you have configured will no longer be usable on the host until you reverse the manipulation. Make sure the GPU you intend to use on the host is properly configured before doing this - your motherboard should be set to display using the host GPU.

Starting with Linux 4.1, the kernel includes vfio-pci. This is a VFIO driver, meaning it fulfills the same role as pci-stub did, but it can also control devices to an extent, such as by switching them into their D3 state when they are not in use.

## Binding vfio-pci via device ID

Vfio-pci normally targets PCI devices by ID, meaning you only need to specify the IDs of the devices you intend to passthrough. For the following IOMMU group, you would want to bind vfio-pci with `10de:13c2` and `10de:0fbb`, which will be used as example values for the rest of this section.

```
IOMMU Group 13:
	 06:00.0 VGA compatible controller: NVIDIA Corporation GM204 [GeForce GTX 970] [10de:13c2] (rev a1)
	 06:00.1 Audio device: NVIDIA Corporation GM204 High Definition Audio Controller [10de:0fbb] (rev a1)
```

> **Note:**
> - You cannot specify which device to isolate using vendor-device ID pairs if the host GPU and the guest GPU share the same pair (i.e : if both are the same model). If this is your case, read [#Using identical guest and host GPUs](special-procedures.md#using-identical-guest-and-host-gpus) instead.
> - If, as noted in [#Plugging your guest GPU in an unisolated CPU-based PCIe slot](setting-up-iommu.md#plugging-your-guest-gpu-in-an-unisolated-cpu-based-pcie-slot), your pci root port is part of your IOMMU group, you **must not** pass its ID to `vfio-pci`, as it needs to remain attached to the host to function properly. Any other device within that group, however, should be left for `vfio-pci` to bind with.
> - Binding the audio device (`10de:0fbb` in above's example) is optional. Libvirt is able to unbind it from the `snd_hda_intel` driver on its own.

Providing the device IDs is done via the [kernel module parameter](../Kernel_module.md#setting-module-options) `ids=10de:13c2,10de:0fbb` for `vfio-pci`.

In case of wanting to keep the HDAudio in the host it can be detached by using the kernel module parameters `gpu_bind=0` for `snd-hda-core` and `enable_acomp=n` for `snd-hda-codec-hdmi`.

You can use this bash script without kernel `vfio-pci` ID. GPU can function in host after calling `unbind_vfio`.

```
#!/bin/bash

gpu="0000:06:00.0"
aud="0000:06:00.1"
gpu_vd="$(cat /sys/bus/pci/devices/$gpu/vendor) $(cat /sys/bus/pci/devices/$gpu/device)"
aud_vd="$(cat /sys/bus/pci/devices/$aud/vendor) $(cat /sys/bus/pci/devices/$aud/device)"

function bind_vfio {
  echo "$gpu" > "/sys/bus/pci/devices/$gpu/driver/unbind"
  echo "$aud" > "/sys/bus/pci/devices/$aud/driver/unbind"
  echo "$gpu_vd" > /sys/bus/pci/drivers/vfio-pci/new_id
  echo "$aud_vd" > /sys/bus/pci/drivers/vfio-pci/new_id
}

function unbind_vfio {
  echo "$gpu_vd" > "/sys/bus/pci/drivers/vfio-pci/remove_id"
  echo "$aud_vd" > "/sys/bus/pci/drivers/vfio-pci/remove_id"
  echo 1 > "/sys/bus/pci/devices/$gpu/remove"
  echo 1 > "/sys/bus/pci/devices/$aud/remove"
  echo 1 > "/sys/bus/pci/rescan"
}
```

## Loading vfio-pci early

Since Arch's [linux](https://archlinux.org/packages/?name=linux) has vfio-pci built as a module, we need to force it to load before the graphics drivers have a chance to bind to the card. There are two methods: modprobe configuration, or adding the modules to initramfs.

> **Note:** When troubleshooting this step, to make sure all other conditions are fulfilled, verify the initramfs method works, since it is the stronger guarantee for isolating the card.

### modprobe.d

This method loads `vfio` when udev loads GPU drivers. This avoids bloating initramfs and slowing boot times unnecessarily.

`/etc/modprobe.d/vfio.conf`
```
softdep drm pre: vfio-pci
```

If you are passing through an NVIDIA GPU and have the proprietary [NVIDIA](../NVIDIA.md) driver installed, use the following instead:

`/etc/modprobe.d/vfio.conf`
```
softdep nvidia pre: vfio-pci
```

### initramfs

> **Warning:** Since kernel 6.0, framebuffer output will freeze after loading VFIO modules and until GPU drivers are loaded. When using disk encryption, this will prevent the password prompt from showing. Make sure to add GPU drivers to initramfs when choosing this method. See [this forum thread](https://bbs.archlinux.org/viewtopic.php?pid=2070655#p2070655).

#### mkinitcpio

Add `vfio_pci`, `vfio`, and `vfio_iommu_type1` to [mkinitcpio](../Mkinitcpio.md):

`/etc/mkinitcpio.conf`
```
MODULES=(... vfio_pci vfio vfio_iommu_type1 ...)
```

> **Note:**
> - As of kernel 6.2, the `vfio_virqfd` functionality has been folded into the base `vfio` module.
> - If you also have another driver loaded this way for [early modesetting](../Kernel_mode_setting.md#early-kms-start) (such as `nouveau`, `radeon`, `amdgpu`, `i915`, etc.), all of the aforementioned VFIO modules **must** precede it.
> - If you are modesetting the `nvidia` driver, the `vfio-pci.ids` must be embedded in the initramfs image. If given via kernel arguments, they will be read too late to take effect. Follow the instructions in [#Binding vfio-pci via device ID](isolating-the-gpu.md#binding-vfio-pci-via-device-id) for adding the ids to a modprobe conf file.

Also, ensure that the modconf hook is included in the HOOKS list of `mkinitcpio.conf`:

`/etc/mkinitcpio.conf`
```
HOOKS=(... modconf ...)
```

Since new modules have been added to the initramfs configuration, you must [regenerate the initramfs](../Mkinitcpio.md#image-creation-and-activation).

#### booster

Similar to mkinitcpio you need to specify modules to load early:

`/etc/booster.yaml`
```
modules_force_load: vfio_pci,vfio,vfio_iommu_type1
```

and then [regenerate booster images](../Booster.md#usage).

#### dracut

Following the same idea, we need to ensure all vfio drivers are in the initramfs. Add the following file to `/etc/dracut.conf.d`:

`10-vfio.conf`
```
force_drivers+=" vfio_pci vfio vfio_iommu_type1 "
```

Note that we used `force_drivers` instead the usual `add_drivers` option, which will ensure that the drivers are tried to be loaded early via modprobe ([Dracut#Early kernel module loading](../Dracut.md#early-kernel-module-loading)).

As with mkinitcpio, you must regenerate the initramfs afterwards. See [dracut](../Dracut.md) for more details.

## Verifying that the configuration worked

Reboot and verify that vfio-pci has loaded properly and that it is now bound to the right devices.

`# dmesg | grep -i vfio`
```
[    0.329224] VFIO - User Level meta-driver version: 0.3
[    0.341372] vfio_pci: add [10de:13c2[ffff:ffff]] class 0x000000/00000000
[    0.354704] vfio_pci: add [10de:0fbb[ffff:ffff]] class 0x000000/00000000
[    2.061326] vfio-pci 0000:06:00.0: enabling device (0100 -> 0103)
```

It is not necessary for all devices (or even expected device) from `vfio.conf` to be in *dmesg* output. Even if a device does not appear, it might still be visible and usable in the guest virtual machine.

`$ lspci -nnk -d 10de:13c2`
```
06:00.0 VGA compatible controller: NVIDIA Corporation GM204 [GeForce GTX 970] [10de:13c2] (rev a1)
	Kernel driver in use: vfio-pci
	Kernel modules: nouveau nvidia
```

`$ lspci -nnk -d 10de:0fbb`
```
06:00.1 Audio device: NVIDIA Corporation GM204 High Definition Audio Controller [10de:0fbb] (rev a1)
	Kernel driver in use: vfio-pci
	Kernel modules: snd_hda_intel
```
