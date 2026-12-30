---
title: "VirtualBox: Troubleshooting"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/VirtualBox#Troubleshooting"
license: "GFDL-1.3-or-later"
categories: ["Hypervisors", "Oracle"]
revision: 882201
updated: "2026-07-23"
part_of: "VirtualBox.md"
---

# VirtualBox: Troubleshooting

## Being prompted to run sudo /sbin/vboxconfig

This is caused by the module version not matching the running kernel. Despite the message suggesting otherwise, the correct command for fixing this is:

```
# vboxreload
```

## Keyboard and mouse are locked into virtual machine

This means your virtual machine has captured the input of your keyboard and your mouse. Simply press the right `Ctrl` key and your input should control your host again.

To control transparently your virtual machine with your mouse going back and forth your host, without having to press any key, and thus have a seamless integration, install the [guest additions](installation-steps-for-arch-linux-hosts.md#guest-additions) inside the guest. Read from [VirtualBox/Install Arch Linux as a guest#Install the Guest Additions](Install_Arch_Linux_as_a_guest.md#install-the-guest-additions) if your guest is Arch Linux, otherwise read the official VirtualBox help.

## No 64-bit operating system client options

When launching a virtual machine client, and no 64-bit options are available, make sure your CPU virtualization capabilities (usually named `VT-x`) are enabled in the BIOS.

If you are using a Windows host, you may need to disable Hyper-V, as it prevents VirtualBox from using VT-x. [\[6\]](https://www.virtualbox.org/ticket/12350)

## VirtualBox GUI does not match host GTK theme

See [Uniform look for Qt and GTK applications](../Uniform_look_for_Qt_and_GTK_applications.md) for information about theming Qt-based applications like VirtualBox.

## Cannot send Ctrl+Alt+Fn to guest

Your guest operating system is a GNU/Linux distribution and you want to open a new TTY shell by hitting `Ctrl+Alt+F2` or exit your current X session with `Ctrl+Alt+Backspace`. If you type these keyboard shortcuts without any adaptation, the guest will not receive any input and the host (if it is a GNU/Linux distribution too) will intercept these shortcut keys. To send `Ctrl+Alt+F2` to the guest for example, simply hit your *Host Key* (usually the right `Ctrl` key) and press `F2` simultaneously.

## USB modem not working on host

If you have a USB modem which is being used by the guest operating system, killing the guest operating system can cause the modem to become unusable by the host system. Killing and restarting `VBoxSVC` should fix this problem.

## USB device crashes guest

If attaching a USB device to the guest causes a crash or any other erroneous behavior, try switching the USB controller from USB 2 (EHCI) to USB 3 (xHCI) or vice versa.

## Host freezes on virtual machine start

Generally, such issues are observed after upgrading VirtualBox or Linux kernel. Downgrading them to the previous versions of theirs might solve the problem.

## Analog microphone not working

If the audio input from an analog microphone is working correctly on the host, but no sound seems to get through to the guest, despite the microphone device apparently being detected normally, installing a [sound server](../Sound_system.md#sound-servers) such as [PulseAudio](../PulseAudio.md) on the host might fix the problem.

If after installing [PulseAudio](../PulseAudio.md) the microphone still refuses to work, setting *Host Audio Driver* (under *VirtualBox > Machine > Settings > Audio*) to *ALSA Audio Driver* might help.

## Problems with images converted to ISO

Some image formats cannot be reliably converted to ISO. For instance, [ccd2iso](https://archlinux.org/packages/?name=ccd2iso) ignores .ccd and .sub files, which can result in disk images with broken files.

In this case, you will either have to use [CDemu](../CDemu.md) for Linux inside VirtualBox or any other utility used to mount disk images.

## Failed to create the host-only network interface

Make sure all required kernel modules are loaded. See [#Load the VirtualBox kernel modules](installation-steps-for-arch-linux-hosts.md#load-the-virtualbox-kernel-modules).

If all required kernel modules are loaded and you are still unable to create the host-only adapter, navigate to *File > Host Network Manager* and click the *Create* button to add the network interface.

## Failed to insert module

When you get the following error when trying to load modules:

```
Failed to insert 'vboxdrv': Required key not available
```

[Sign](installation-steps-for-arch-linux-hosts.md#sign-modules) your modules or disable `CONFIG_MODULE_SIG_FORCE` in your kernel config.

## VBOX_E_INVALID_OBJECT_STATE (0x80BB0007)

This can occur if a virtual machine is exited ungracefully. Run the following command:

```
$ VBoxManage controlvm virtual_machine_name poweroff
```

## NS_ERROR_FAILURE and missing menu items

This error might appear if [extension pack](installation-steps-for-arch-linux-hosts.md#extension-pack) has not been updated and becomes incompatible with a newly released VirtualBox version.

This error also happens sometimes when selecting *QCOW*/*QCOW2*/*QED* disk format when creating a new virtual disk.

If you encounter this message the first time you start the virtual machine:

```
Failed to open a session for the virtual machine debian.
Could not open the medium '/home/.../VirtualBox VMs/debian/debian.qcow'.
QCow: Reading the L1 table for image '/home/.../VirtualBox VMs/debian/debian.qcow' failed (VERR_EOF).
VD: error VERR_EOF opening image file '/home/.../VirtualBox VMs/debian/debian.qcow' (VERR_EOF).

Result Code:
NS_ERROR_FAILURE (0x80004005)
Component:
Medium
```

Exit VirtualBox, delete all files of the new machine and from VirtualBox configuration file remove the last line in `MachineRegistry` menu (or the offending machine you are creating):

`~/.config/VirtualBox/VirtualBox.xml`
```
...
<MachineRegistry>
  <MachineEntry uuid="{00000000-0000-0000-0000-000000000000}" src="/home/void/VirtualBox VMs/debian/debian.vbox"/>
  <MachineEntry uuid="{00000000-0000-0000-0000-000000000000}" src="/home/void/VirtualBox VMs/ubuntu/ubuntu.vbox"/>
  <MachineEntry uuid="{00000000-0000-0000-0000-000000000000}" src="/home/void/VirtualBox VMs/lastvmcausingproblems/lastvmcausingproblems.qcow"/>
</MachineRegistry>
...
```

## OpenBSD unusable when virtualisation instructions unavailable

While OpenBSD is reported to work fine on other hypervisors without virtualisation instructions (VT-x AMD-V) enabled, an OpenBSD virtual machine running on VirtualBox without these instructions will be unusable, manifesting with a bunch of segmentation faults. Starting VirtualBox with the *-norawr0* argument [may solve the problem](https://www.virtualbox.org/ticket/3947). You can do it like this:

```
$ VBoxSDL -norawr0 -vm name_of_OpenBSD_virtual_machine
```

## Windows: "The specified path does not exist. Check the path and then try again."

This error message may appear when running an *.exe* file which requires administrator privileges from a shared folder in windows guests. [\[7\]](https://www.virtualbox.org/ticket/5732#comment:39)

As a workaround, copy the file to the virtual drive or use [UNC paths](https://en.wikipedia.org/wiki/Uniform_Naming_Convention) (`\\vboxsvr`). See [\[8\]](https://support.microsoft.com/de-de/help/2019185/copying-files-from-a-mapped-drive-to-a-local-directory-fails-with-erro) for more information.

## Windows 8.x error code 0x000000C4

If you get this error code while booting, even if you choose operating system type Win 8, try to enable the `CMPXCHG16B` CPU instruction:

```
$ vboxmanage setextradata virtual_machine_name VBoxInternal/CPUM/CMPXCHG16B 1
```

## Windows 8, 8.1 or 10 fails to install, boot or has error "ERR_DISK_FULL"

Update the virtual machine's settings by going to *Settings > Storage > Controller:SATA* and check *Use Host I/O Cache*.

## WinXP: Bit-depth cannot be greater than 16

If you are running at 16-bit color depth, then the icons may appear fuzzy/choppy. However, upon attempting to change the color depth to a higher level, the system may restrict you to a lower resolution or simply not enable you to change the depth at all. To fix this, run `regedit` in Windows and add the following key to the Windows XP virtual machine's registry:

```
[HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows NT\Terminal Services]
"ColorDepth"=dword:00000004
```

Then update the color depth in the "desktop properties" window. If nothing happens, force the screen to redraw through some method (i.e. `Host+f` to redraw/enter full screen).

## Windows: Screen flicker if 3D acceleration enabled

VirtualBox > 4.3.14 has a regression in which Windows guests with 3D acceleration flicker. Since r120678 a patch has been implemented to recognize an [environment variable](../Environment_variables.md) setting, launch VirtualBox like this:

```
$ CR_RENDER_FORCE_PRESENT_MAIN_THREAD=0 VirtualBox
```

Make sure no VirtualBox services are still running. See [VirtualBox bug 13653](https://www.virtualbox.org/ticket/13653).

## Cannot launch VirtualBox with Wayland: Segmentation fault

This problem is caused by Qt detecting Wayland (e.g., if `XDG_SESSION_TYPE=wayland`), while VirtualBox does not work on Wayland yet. See [FS#58761](https://bugs.archlinux.org/task/58761) and the [upstream bug](https://www.virtualbox.org/ticket/18679).

The Qt platform detection can be disabled and X11 forced over Wayland by setting the [environment variable](../Environment_variables.md) `QT_QPA_PLATFORM=xcb`. To not affect the other Qt applications (which usually work well with Wayland), `QT_QPA_PLATFORM=xcb` should only be set when launching VirtualBox.

If starting through the [desktop entry](../Desktop_entries.md), follow the instructions in [Desktop entries#Modify environment variables](../Desktop_entries.md#modify-environment-variables) and change the lines starting with `Exec=VirtualBox ...` to `Exec=env QT_QPA_PLATFORM=xcb VirtualBox ...`. If starting from the shell, alias ([Bash#Aliases](../Bash.md#aliases)) `virtualbox` to `env QT_QPA_PLATFORM=xcb virtualbox`.

> **Note:** If you have mouse or keyboard related issue in Wayland, you can try above setting too.

## Random freezing in guests with Intel GPU

With Intel CPU and graphics, allocating more processors for the guest can lower render performance, thus cause random freezing. Allocating less processors can help.

## Unable to view desktop in fullscreen mode

Disable the Mini Toolbar by selecting *Machine > Settings*, select the *User Interface* tab and uncheck the *Mini Toolbar* checkbox

## Random crashes with Windows 10 guest operating system with Intel Tiger Lake chipset

Disable split lock detection by adding `split_lock_detect=off` to the [kernel parameters](../Kernel_parameters.md).

Details are described in VirtualBox's [Ticket #20180](https://www.virtualbox.org/ticket/20180#comment:8).

## Failed to save the settings when enabling Secure Boot

In VirtualBox 7.0.0, enabling Secure Boot in a virtual machine that was created in a previous VirtualBox version will fail with a nondescript error ([FS#76234](https://bugs.archlinux.org/task/76234)):

```
Failed to save the settings.
```

The solution is to click the *Reset Keys to Default* button right below the *Enable Secure Boot* checkbox.

## Failed to start VirtualBox machine after using Android Studio emulator

KVM and VirtualBox kernel modules can be loaded but not used simultaneously. Android Studio emulator is a QEMU emulator, which uses KVM for acceleration. So Android Studio emulator and VirtualBox machine (if hardware acceleration is enabled) cannot run at the same time. We have to use one after the other stopped completely.

Sometimes, VirtualBox kernel module can still be used unexpectedly by some process, and keep all VirtualBox machines failing to start, the error message on VirtualBox GUI is "A critical error has occurred".

At this time, we can check and reload VirtualBox kernel modules using `vboxreload` as root. If it saying some modules is still be in use, you need to manually kill related process and rerun the command.

## 3D Acceleration is not working

- Make sure guest additions are installed on guest, and the host modules are installed on the host
- Make sure the guest additions and host kernel modules versions match
  - host: `modinfo vboxdrv | grep '^version:'`
  - guest: open logs of your VM, find "Guest Additions information report"
- Make sure vulkan is installed and [working](../Vulkan.md#verification) on the host

## VirtualBox UI elements are improperly rendered with Kvantum installed

On some configurations of Kvantum ([kvantum](https://archlinux.org/packages/?name=kvantum)) with third party themes, some UI elements such as toolbars and menus are rendered black or improperly. This seems to be limited to translucent windows being enabled. See Kvantum's issue [#418](https://github.com/tsujan/Kvantum/issues/418).

To fix this behavior, do one of:

- Disable *Translucent windows* under section *Configure Active Theme > Compositing & General Look* of *Kvantum Manager*.
- Add `VirtualBox,VirtualBoxVM` in *Kvantum Manager*, to the *Configure Active Theme > Compositing & General Look > Opaque apps:* menu field.
  - This makes an exception for virtualbox windows to be ignored.

## VirtualBox is taking exclusive control of an audio device, preventing PipeWire from accessing it while the virtual machine is running

By default, VirtualBox should auto-select the best audio driver. However, on PipeWire systems this often falls back to ALSA (see [Pipewire issue](https://gitlab.freedesktop.org/pipewire/pipewire/-/issues/1672)).

It could cause journal records like these:

```
pipewire[2370]: spa.audioadapter: params Spa:Enum:ParamId:EnumFormat: 1:0 (convert format) Device or reso>
pipewire[2370]: pw.node: (alsa_output.pci-0000_00_1f.3-platform-skl_hda_dsp_generic.HiFi__Speaker__sink-6>
pipewire[2370]: spa.alsa: '_ucm0001.hw:sofhdadsp': playback open failed: Device or resource busy
```

The solution is to configure VirtualBox to use the PulseAudio backend (which PipeWire will handle [via pipewire-pulse](../PipeWire.md#pulseaudio-clients)):

```
$ VBoxManage modifyvm virtual_machine_name --audio-driver pulse --audio-controller hda
```
