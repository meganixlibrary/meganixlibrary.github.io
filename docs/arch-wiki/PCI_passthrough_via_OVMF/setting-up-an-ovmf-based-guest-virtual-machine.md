---
title: "PCI passthrough via OVMF: Setting up an OVMF-based guest virtual machine"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/PCI_passthrough_via_OVMF#Setting_up_an_OVMF-based_guest_virtual_machine"
license: "GFDL-1.3-or-later"
categories: ["Virtualization"]
revision: 883556
updated: "2026-08-18"
part_of: "PCI_passthrough_via_OVMF.md"
---

# PCI passthrough via OVMF: Setting up an OVMF-based guest virtual machine

OVMF is an open-source UEFI firmware for QEMU virtual machines. While it is possible to use SeaBIOS to get similar results to an actual PCI passthrough, the setup process is different and it is generally preferable to use the EFI method if your hardware supports it.

## Configuring libvirt

[Libvirt](../Libvirt.md) is a wrapper for a number of virtualization utilities that greatly simplifies the configuration and deployment process of virtual machines. In the case of KVM and QEMU, the frontend it provides allows us to avoid dealing with the permissions for QEMU and make it easier to add and remove various devices on a live virtual machine. Its status as a wrapper, however, means that it might not always support all of the latest qemu features, which could end up requiring the use of a wrapper script to provide some extra arguments to QEMU.

Install [qemu-desktop](https://archlinux.org/packages/?name=qemu-desktop), [libvirt](https://archlinux.org/packages/?name=libvirt), [edk2-ovmf](https://archlinux.org/packages/?name=edk2-ovmf), and [virt-manager](https://archlinux.org/packages/?name=virt-manager). For the default network connection [dnsmasq](https://archlinux.org/packages/?name=dnsmasq) is required.

Follow [Libvirt#Configuration](../Libvirt/configuration.md) to configure libvirt for use.

You may also need to [activate the default libvirt network](https://wiki.libvirt.org/page/Networking#NAT_forwarding_.28aka_.22virtual_networks.22.29):

```
# virsh net-autostart default
# virsh net-start default
```

> **Note:** The default libvirt network will only be listed if the virsh command is run as root.

## Setting up the guest OS

The process of setting up a virtual machine using `virt-manager` is mostly self-explanatory, as most of the process comes with fairly comprehensive on-screen instructions.

However, you should pay special attention to the following steps:

- When the virtual machine creation wizard asks you to name your virtual machine (final step before clicking "Finish"), check the "Customize before install" checkbox.
- In the "Overview" section, [set your firmware to "UEFI"](https://i.imgur.com/73r2ctM.png). If the option is grayed out, make sure that:
  - Your hypervisor is running as a system session and not a user session. This can be verified [by clicking, then hovering](https://i.ibb.co/N1XZCdp/Deepin-Screenshot-select-area-20190125113216.png) over the session in virt-manager. If you are accidentally running it as a user session, you must open a new connection by clicking "File" > "Add Connection..", then select the option from the drop-down menu station "QEMU/KVM" and not "QEMU/KVM user session".
- In the "CPUs" section, change your CPU model to "host-passthrough". If it is not in the list, you will have to either type it by hand or by using `virt-xml vmname --edit --cpu host-passthrough`. This will ensure that your CPU is detected properly, since it causes libvirt to expose your CPU capabilities exactly as they are instead of only those it recognizes (which is the preferred default behavior to make CPU behavior easier to reproduce). Without it, some applications may complain about your CPU being of an unknown model.
- If you want to minimize IO overhead, it is easier to setup [#Virtio disk](performance-tuning.md#virtio-disk) before installing

The rest of the installation process will take place as normal using a standard QXL video adapter running in a window. At this point, there is no need to install additional drivers for the rest of the virtual devices, since most of them will be removed later on. Once the guest OS is done installing, simply turn off the virtual machine. It is possible you will be dropped into the UEFI menu instead of starting the installation upon powering your virtual machine for the first time. Sometimes the correct ISO file was not automatically detected and you will need to manually specify the drive to boot. By typing exit and navigating to "boot manager" you will enter a menu that allows you to choose between devices.

## Attaching the PCI devices

With the installation done, it is now possible to edit the hardware details in libvirt and remove virtual integration devices, such as the spice channel and virtual display, the QXL video adapter, the emulated mouse and keyboard and the USB tablet device.

> **Note:** When setting up [Looking Glass](../QEMU/Guest_graphics_acceleration.md#looking-glass) to use the guest with the host keyboard and mouse, do not do this step just yet.

For example, remove the following sections from your XML file:

```
    <channel type="spicevmc">
      ...
    </channel>
    <input type="tablet" bus="usb">
      ...
    </input>
    <input type="mouse" bus="ps2"/>
    <input type="keyboard" bus="ps2"/>
    <graphics type="spice" autoport="yes">
      ...
    </graphics>
    <video>
      <model type="qxl" .../>
      ...
    </video>
```

Since that leaves you with no input devices, you may want to bind a few USB host devices to your virtual machine as well, but remember to **leave at least one mouse and/or keyboard assigned to your host** in case something goes wrong with the guest. This may be done by using `Add Hardware > USB Host Device`.

At this point, it also becomes possible to attach the PCI device that was isolated earlier; simply click on "Add Hardware" and select the PCI Host Devices you want to passthrough. If everything went well, the screen plugged into your GPU should show the OVMF splash screen and your virtual machine should start up normally. From there, you can setup the drivers for the rest of your virtual machine.

## Video card driver virtualisation detection

Video card drivers by AMD incorporate very basic virtual machine detection targeting Hyper-V extensions. Should this detection mechanism trigger, the drivers will refuse to run, resulting in a black screen.

If this is the case, it is required to modify the reported Hyper-V vendor ID:

`$ virsh edit vmname`
```
...
<features>
  ...
  <hyperv>
    ...
    <vendor_id state='on' value='randomid'/>
    ...
  </hyperv>
  ...
</features>
...
```

Nvidia guest drivers prior to version 465 exhibited a similar behaviour which resulted in a generic error 43 in the card's device manager status. Systems using these older drivers therefore also need the above modification. In addition, they also require hiding the KVM CPU leaf:

`$ virsh edit vmname`
```
...
<features>
  ...
  <kvm>
    <hidden state='on'/>
  </kvm>
  ...
</features>
...
```

Note that the above steps do not equate 'hiding' the virtual machine from Windows or any drivers/programs running in the virtual machine. Also, various other issues not related to any detection mechanism referred to here can also trigger error 43.

## Passing keyboard/mouse via Evdev

If you do not have a spare mouse or keyboard to dedicate to your guest, and you do not want to suffer from the video overhead of Spice, you can setup evdev to share them between your Linux host and your virtual machine.

> **Note:** By default, press both left and right `Ctrl` keys at the same time to swap control between the host and the guest.
>
> You can change this hotkeys. You need to set `grabToggle` variable to one of available combination `ctrl-ctrl`, `alt-alt`, `shift-shift`, `meta-meta`, `scrolllock` or `ctrl-scrolllock` for your keyboard. More information: <https://github.com/libvirt/libvirt/blob/master/docs/formatdomain.rst#input-devices>

First, find your keyboard and mouse devices in `/dev/input/by-id/`. Only devices with `event` in their name are valid. You may find multiple devices associated to your mouse or keyboard, so try `cat /dev/input/by-id/device_id` and either hit some keys on the keyboard or wiggle your mouse to see if input comes through, if so you have got the right device. Now add those devices to your configuration:

`$ virsh edit vmname`
```
...
  <devices>
    ...
    <input type='evdev'>
      <source dev='/dev/input/by-id/MOUSE_NAME'/>
    </input>
    <input type='evdev'>
      <source dev='/dev/input/by-id/KEYBOARD_NAME' grab='all' repeat='on' grabToggle='ctrl-ctrl'/>
    </input>
    ...
  </devices>
```

Replace `MOUSE_NAME` and `KEYBOARD_NAME` with your device path. Now you can startup the guest OS and test swapping control of your mouse and keyboard between the host and guest by pressing both the left and right control keys at the same time.

You may also consider switching from PS/2 to Virtio inputs in your configurations. Add these two devices:

`$ virsh edit vmname`
```
...
<input type='mouse' bus='virtio'/>
<input type='keyboard' bus='virtio'/>
...
```

The virtio input devices will not actually be used until the guest drivers are installed. QEMU will continue to send key events to the PS2 devices until it detects the virtio input driver initialization. Note that the PS2 devices cannot be removed as they are an internal function of the emulated Q35/440FX chipsets.

## Gotchas

### Using a non-EFI image on an OVMF-based virtual machine

The OVMF firmware does not support booting off non-EFI mediums. If the installation process drops you in a UEFI shell right after booting, you may have an invalid EFI boot media. Try using an alternate Linux/Windows image to determine if you have an invalid media.

### Keyboard Events on Wayland

Wayland blocks mutual access to keyboard events after the session started. To get around this you must start the virtual machine prior to the Wayland session starting.
