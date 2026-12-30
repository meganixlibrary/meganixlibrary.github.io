---
title: "Intel GVT-g"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Intel_GVT-g"
license: "GFDL-1.3-or-later"
categories: ["Virtualization"]
revision: 876018
updated: "2026-05-21"
---

# Intel GVT-g

**Related articles**

- [PCI passthrough via OVMF](PCI_passthrough_via_OVMF.md)
- [QEMU](QEMU.md)
- [Intel graphics](Intel_graphics.md)

[Intel GVT-g](https://github.com/intel/gvt-linux/wiki/GVTg_Setup_Guide) is a deprecated technology that provides mediated device passthrough for Intel iGPUs on 5th generation (Broadwell) through 10th generation (Comet Lake) processors. It can be used to virtualize the GPU for multiple guest virtual machines, effectively providing near-native graphics performance in the virtual machine and still letting your host use the virtualized GPU normally. This is useful if you want accelerated graphics in virtual machines on systems without dedicated GPUs for [full device passthrough](PCI_passthrough_via_OVMF.md). (Similar technologies exist for NVIDIA and AMD GPUs, but they are available only in the "professional" GPU lines like Quadro, Radeon Pro and so on.)

There is also a variant of this technology called GVT-d, which is Intel's name for full device passthrough using the vfio-pci driver. With GVT-d, the host cannot use the GPU while it is passed through to a guest.

## Prerequisite

Intel GVT-g support is limited to processors from the 5th generation (Broadwell) through the 10th generation (Comet Lake). This is due to a lack of support in the i915 driver for the Gen11 graphics architecture found in 10th generation mobile processors (Ice Lake), and all subsequent architectures [\[1\]](https://github.com/intel/gvt-linux/issues/126), [\[2\]](https://www.intel.com/content/www/us/en/support/articles/000058558/graphics.html). While Ice Lake processors support GVT-d (full GPU passthrough), they do not support GVT-g.

> **Note:** [The official Intel GVT-g GitHub repository](https://github.com/intel/gvt-linux) has been archived with the following notice:
>
> "This project will no longer be maintained by Intel. This project has been identified as having known security escapes. Intel has ceased development and contributions including, but not limited to, maintenance, bug fixes, new releases, or updates, to this project.
>
> Intel no longer accepts patches to this project."

For [Xe Architecture (Gen12)](https://en.wikipedia.org/wiki/Intel_Graphics_Technology#Xe_LP_Architecture_.28Gen12.29) and newer, the SR-IOV feature is the intended replacement. Refer to [QEMU/Guest graphics acceleration#SR-IOV](QEMU/Guest_graphics_acceleration.md#sr-iov) for more details.

You will have to create a virtual GPU first, then assign it to your virtual machine. The guest with a virtual GPU sees it as a "regular" GPU−just install the latest native drivers. (The virtual GPU actually does need specialized drivers to work correctly, but all the required changes are present in the latest upstream Linux/Windows drivers.)

You will need to:

- Use at least Linux 4.16 and [QEMU](QEMU.md) 2.12.
- Enable IOMMU by adding `intel_iommu=on` to your [kernel parameters](Kernel_parameters.md).
- [Enable](Kernel_module.md#automatic-module-loading) kernel modules: `kvmgt`, `vfio-iommu-type1` and `mdev`.
- Add the `i915.enable_gvt=1` [kernel parameter](Kernel_parameters.md) to enable GPU virtualization.
- Add the `i915.enable_guc=0` [kernel parameter](Kernel_parameters.md), see warning at [Intel graphics#Enable GuC / HuC firmware loading](Intel_graphics.md#enable-guc--huc-firmware-loading).
- Optionally for better performance in DMA-BUF (especially if used with [60 FPS Qemu patch](https://github.com/qemu/qemu/commit/67036ce24594cd04690e83a4cb005672cf2a9668)) disable framebuffer compression by adding the `i915.enable_fbc=0` [kernel parameter](Kernel_parameters.md).

After rebooting with the `enable_gvt=1` [kernel module parameter](Kernel_module.md#setting-module-options), you should be able to create virtual GPUs.

### With mdevctl

[Install](Help/Reading.md#installation-of-packages) [mdevctl](https://aur.archlinux.org/packages/mdevctl/) (AUR).

- You can list the types of virtual GPUs which can be created on your system like this:

```
$ mdevctl types
```

The [lower-numbered types](https://github.com/intel/gvt-linux/wiki/GVTg_Setup_Guide#53-create-vgpu-kvmgt-only) are capable of higher resolutions, larger video memory allocations and will be able to use more GPU time slices.

- Define a new virtual GPU and set it to auto-start (at boot), replacing type and parent (most likely the same as in the example) with one from the previous step:

```
# mdevctl define --auto --uuid $(uuidgen) --parent 0000:00:02.0 --type i915-GVTg_V4_1
```

- To get an overview of the defined devices:

```
$ mdevctl list -d
```

- Finally start the device using UUID from the previous step:

```
# mdevctl start --uuid 8629ed0d-f6a9-458c-a54c-5650e39180e2
```

- You may need to restart libvirtd daemon to get the devices to show up.

### Without mdevctl

Use this section if for some reason you don't want to or cannot use the mdevctl instructions above.

- Find the PCI address of your GPU `$GVT_PCI` (e.g. `0000:00:02.0`) by running `lspci -D -nn`.
- Generate a virtual GPU GUID (`$GVT_GUID` in commands below) which you will use to create and assign the virtual GPU. A single virtual GPU can be assigned only to a single virtual machine - create as many GUIDs as you want virtual GPUs. (You can do so by running `uuidgen`.)

You can list the types of virtual GPUs which can be created on your system like this:

```
$ ls /sys/devices/pci0000\:00/$GVT_PCI/mdev_supported_types
```

The [lower-numbered types](https://github.com/intel/gvt-linux/wiki/GVTg_Setup_Guide#53-create-vgpu-kvmgt-only) are capable of higher resolutions, larger video memory allocations and will be able to use more GPU time slices.

A description of each types capabilities can be accessed like this

```
$ cat /sys/devices/pci0000\:00/$GVT_PCI/mdev_supported_types/$GVT_TYPE/description
```

> **Note:** If the directory is presented but contains nothing, you may try to increase the AGP aperture size in your computer firmware.

Pick a type you want to use - we will refer to it as `$GVT_TYPE` below.

Use the GUID you have created to create a virtual GPU with a chosen type:

```
# echo "$GVT_GUID" > "/sys/devices/pci0000\:00/$GVT_PCI/mdev_supported_types/$GVT_TYPE/create"
```

You can repeat this as many times as you want with different GUIDs. All created virtual GPUs will land in `/sys/bus/pci/devices/$GVT_PCI/` - if you would like to remove a virtual GPU, you can do:

```
# echo 1 > /sys/devices/pci0000\:00/$GVT_PCI/$GVT_GUID/remove
```

Continue with one of the two options below based on your preference.

#### Option 1: libvirt QEMU hook

With libvirt, a [libvirt QEMU hook](https://www.libvirt.org/hooks.html) can be used to automatically create the virtual GPU when the machine is started, and to remove it when the machine is stopped. Replace the variables with the values you found above and the DOMAIN with the name of the machine.

`/etc/libvirt/hooks/qemu`
```
#!/bin/sh
GVT_PCI=<GVT_PCI>
GVT_GUID=<GVT_GUID>
MDEV_TYPE=<GVT_TYPE>
DOMAIN=<DOMAIN name>
if [ $# -ge 3 ]; then
    if [[ " $DOMAIN " =~ .*\ $1\ .* ]] && [ "$2" = "prepare" ] && [ "$3" = "begin" ]; then
        echo "$GVT_GUID" > "/sys/devices/pci0000:00/$GVT_PCI/mdev_supported_types/$MDEV_TYPE/create"
    elif [[ " $DOMAIN " =~ .*\ $1\ .* ]] && [ "$2" = "release" ] && [ "$3" = "end" ]; then
        echo 1 > "/sys/devices/pci0000:00/$GVT_PCI/$GVT_GUID/remove"
    fi
fi
```

Do not forget to make the file [executable](Help/Reading.md#make-executable) and to quote each variable value e.g. `GVT_PCI="0000:00:02.0"`. You will also need to restart the libvirtd daemon so that it is aware of the new hook.

> **Note:**
> - If you use libvirt user session, you need to tweak the script to use [privilege elevation](General_recommendations.md#security) commands, such as [pkexec(1)](https://man.archlinux.org/man/pkexec.1) or a no-password [sudo](Sudo.md).
> - The XML of the domain is feed to the hook script through stdin. You can use `xmllint` and XPath expression to extract `GVT_GUID` from stdin, e.g.:
>   ```
>   GVT_GUID="$(xmllint --xpath 'string(/domain/devices/hostdev[@type="mdev"][@display="on"]/source/address/@uuid)' -)"
>   ```

#### Option 2: systemd service at boot

Alternatively to a QEMU hook, you can let systemd create the virtual GPU at boot. This does not rely on libvirt and appears to have no GPU performance drawbacks on the host machine as long as the virtual GPU is not used by a virtual machine.

Create a [bash](Bash.md) script and place the *echo* command to create the virtual GPU determined in [Prerequisite](Intel_GVT-g.md#prerequisite) inside. Make it [executable](Help/Reading.md#make-executable). Ensure that the script cannot be modified by unprivileged users as it will be run as root at boot.

Now [create a systemd service](Systemd.md#writing-unit-files) to run the script and give it these properties:

```
After=graphical.target
Type=oneshot
User=root
```

## Assign a virtual GPU to the virtual machine

If you run `qemu` or `libvirtd` as a regular user, it may complain that some path `/dev/vfio/number` is not writeable. You need to enable write access to that path for the account, with `chmod` or `setfacl`.

### QEMU CLI

To create a virtual machine with the virtualized GPU, add this parameter to the QEMU command line:

```
-device vfio-pci,sysfsdev=/sys/bus/mdev/devices/$GVT_GUID
```

> **Note:** KVM must be enabled by `-enable-kvm`.

### libvirt

Add the following device to the `devices` element of the virtual machine definition:

`$ virsh edit vmname`
```
...
    <hostdev mode='subsystem' type='mdev' managed='no' model='vfio-pci' display='off'>
      <source>
        <address uuid=GVT_GUID/>
      </source>
    </hostdev>
...
```

Replace `GVT_GUID` with the UUID of your virtual GPU.

## Getting virtual GPU display contents

There are several possible ways to retrieve the display contents from the virtual GPU.

### Using DMA-BUF display

> **Warning:** According to this [issue](https://github.com/intel/gvt-linux/issues/20), this method will not work with UEFI guests using (unmodified) OVMF. Use a BIOS-based guest (e.g. using SeaBIOS) or see below for patches/workarounds.

#### QEMU CLI

Add `display=on,x-igd-opregion=on` to the end of `-device vfio-pci` parameter, e.g.:

```
-device vfio-pci,sysfsdev=/sys/bus/mdev/devices/$GVT_GUID,display=on,x-igd-opregion=on
```

#### libvirt

First, modify the XML schema of the virtual machine definition so that we can use QEMU-specific elements later. Change

`$ virsh edit vmname`
```
<domain type='kvm'>
```

to

`$ virsh edit vmname`
```
<domain xmlns:qemu='http://libvirt.org/schemas/domain/qemu/1.0' type='kvm'>
```

Then add this configuration to the end of the `<domain>` element, i. e. insert this text right above the closing `</domain>` tag:

`$ virsh edit vmname`
```
...
  <qemu:override>
    <qemu:device alias="hostdev0">
      <qemu:frontend>
        ...
        <qemu:property name="x-igd-opregion" type="bool" value="true"/>
      </qemu:frontend>
    </qemu:device>
  </qemu:override>
...
```

#### Resolution Configuration

Because the SPICE server reads the display output directly from the passed-through Intel vGPU, it mirrors the hardware's raw signal and cannot be dynamically scaled by the guest agent. To force a custom display resolution and prevent the viewer window from shrinking, define the physical target width (\`xres\`) and height (\`yres\`) inside your QEMU override device settings:

`$ virsh edit vmname`
```
...
<qemu:override>
  <qemu:device alias="hostdev0">
    <qemu:frontend>
      ...
      <qemu:property name="xres" type="unsigned" value="1920"/>
      <qemu:property name="yres" type="unsigned" value="1080"/>
      ...
    </qemu:frontend>
  </qemu:device>
</qemu:override>
...
```

### Using DMA-BUF with UEFI/OVMF

As stated above, DMA-BUF display will not work with UEFI-based guests using (unmodified) OVMF because it will not create the necessary ACPI OpRegion exposed via QEMU's nonstandard fw_cfg interface. See [this OVMF bug](https://github.com/tianocore/edk2/issues/7301) for details of this issue.

According to [this GitHub comment](https://github.com/intel/gvt-linux/issues/23#issuecomment-468125999), the OVMF bug report suggests several solutions to the problem. It is possible to:

- [patch](https://github.com/tianocore/user-attachments/blob/main/tianocore/edk2/BZ-165-0001-OvmfPkg-add-IgdAssignmentDxe.patch) OVMF ([details](https://github.com/tianocore/edk2/issues/7301#issuecomment-2555958766)) to add an Intel-specific quirk (most straightforward but non-upstreamable solution);
- [patch](https://github.com/tianocore/user-attachments/blob/main/tianocore/edk2/BZ-168-0001-drm-i915-gvt-Add-virtual-option-ROM-emulation.patch) the host kernel ([details](https://github.com/tianocore/edk2/issues/7301#issuecomment-2555958780)) to automatically provide an option ROM for the virtual GPU containing basically the same code but in option ROM format;
- [extract the OpROM](http://120.25.59.132:3000/vbios_gvt_uefi.rom) from the kernel patch ([source](https://www.reddit.com/r/VFIO/comments/av736o/creating_a_clover_bios_nonuefi_install_for_qemu/ehdz6mf/)) and feed it to QEMU as an override.

We will go with the last option because it does not involve patching anything. (Note: if the link *and* [the archive](https://web.archive.org/web/20201020144354/http://120.25.59.132:3000/vbios_gvt_uefi.rom) go down, the OpROM can be extracted from the kernel patch by hand.)

[i915ovmf](https://aur.archlinux.org/packages/i915ovmf/) (AUR) is available, which is an [up-to-date fork](https://github.com/x78x79x82x79/i915ovmfPkg) of the archived [i915ovmfPkg](https://github.com/patmagauran/i915ovmfPkg), it is a currently the most advanced GVT-g ROM for use with OVMF, see [this discussion](https://github.com/intel/gvt-linux/issues/23). The AUR package installs the UEFI rom file as `/var/lib/libvirt/qemu/drivers/i915ovmf.rom` . First boot can take a while, especially if the guest OS needs to install drivers, as is the case with Windows 10.

Download `vbios_gvt_uefi.rom` and place it somewhere world-accessible (we will use `/` to make an example).

> **Note:**
> - If using [SELinux](SELinux.md), it will deny access to the *.rom* file resulting in a message that QEMU is unable to locate it.
> - To securely grant access to the *.rom* file without disabling SELinux or switching to passive mode, put the `vbios_gvt_uefi.rom` file in `/var/lib/libvirt` then run `restorecon -Rv /var/lib/libvirt` as root. SELinux will then apply the proper labels, granting access to QEMU's svirt_t policy.

#### QEMU CLI

To specify the vBIOS ROM file, append `,romfile=/path/to/vbios_gvt_uefi.rom` to `-device vfio-pci,...`.

#### libvirt

Then edit the virtual machine definition, appending this configuration to the `<qemu:override>` element we added earlier:

`$ virsh edit vmname`
```
...
  <qemu:override>
    <qemu:device alias="hostdev0">
      <qemu:frontend>
      ...
        <qemu:property name="romfile" type="string" value="/path/to/vbios_gvt_uefi.rom"/>
      ...
      </qemu:frontend>
    </qemu:device>
  </qemu:override>
...
```

### Enable RAMFB display (optional)

This should be combined with the above DMA-BUF configuration in order to also display everything that happens before the guest Intel driver is loaded (i.e. POST, the firmware interface, and the guest initialization).

#### QEMU CLI

Add `ramfb=on,driver=vfio-pci-nohotplug` to the end of `-device vfio-pci` parameter, e.g.:

```
-device vfio-pci,sysfsdev=/sys/bus/mdev/devices/$GVT_GUID,display=on,x-igd-opregion=on,ramfb=on,driver=vfio-pci-nohotplug
```

#### libvirt

First, follow the first step of [this section](Intel_GVT-g.md#libvirt-1) to modify the XML schema.

Then add this configuration to the end of the `<domain>` element, i.e. insert this text right above the closing `</domain>` tag:

`$ virsh edit vmname`
```
...
  <qemu:override>
    <qemu:device alias="hostdev0">
      <qemu:frontend>
        ...
        <qemu:property name="driver" type="string" value="vfio-pci-nohotplug"/>
        <qemu:property name="ramfb" type="bool" value="true"/>
      </qemu:frontend>
    </qemu:device>
  </qemu:override>
...
```

## Display virtual GPU output

Due to an [issue](https://gitlab.freedesktop.org/spice/spice-gtk/issues/100) with spice-gtk, the configuration is different depending on the SPICE client EGL implementation.

### Output using QEMU GTK display

This method will get you higher refresh rate and less lag / input delay than SPICE display on weak CPUs, at least with Windows guests. Also it is less CPU-intensive than Looking Glass. But you lose useful SPICE display features, such as:

- shared clipboard (can be re-gained, see [QEMU#qemu-vdagent](QEMU/tips-and-tricks.md#qemu-vdagent))
- live USB redirection (you will need to assign the USB device before booting the guest)
- mouse cursor being free to come in and out of the virtual machine (will be grabbed, except if you use the [USB tablet input device](QEMU/tips-and-tricks.md#mouse-integration))
- integration of the display output into virt-manager (will spawn separate window for the GTK display)

The display output will only begin to work when the guest has started its proper Intel GPU driver (usually at the login screen). This means that:

- It is best if you install the Intel GPU driver beforehand or use a different virtual display adapter (like [-vga std](QEMU/graphics-card.md#std) or [for libvirt](https://wiki.libvirt.org/page/QEMUSwitchToLibvirt#-std-vga)) together with the Intel vGPU to install the Intel GPU driver, then remove the std video adapter.
- You will never see the operating system booting and if it crashes before login you need to switch to a different virtual display adapter.
- If you need access to the BIOS, you need to [enable the RAMFB display](Intel_GVT-g.md#enable-ramfb-display-optional).

> **Tip:** In QEMU GTK, `Ctrl+Alt+G` grabs or releases the mouse cursor, `Ctrl+Alt+F` switches between windowed and fullscreen modes.

#### QEMU CLI

Add `-display gtk,gl=on` to the command line. The QEMU VGA adapter can be disabled by adding `-vga none`, or you have two virtual screens, and the one connected to the QEMU VGA adapter is blank.

#### libvirt

- Ensure the above added `<hostdev>` device have the `display` attribute set to `'off'`.
- Ensure you have added the dummy line `xmlns:qemu='http://libvirt.org/schemas/domain/qemu/1.0'` to your `domain` (from step [Using DMA-BUF display](Intel_GVT-g.md#libvirt-1)).
- Remove all `<graphics>` and `<video>` devices.

The QEMU GTK display window needs to be told what display output it should use to run OpenGL on. On a laptop first disconnect any external displays so you only have the laptop screen as a display. Get the number of the display that your GPU outputs to by pasting into a terminal: `echo $DISPLAY` An example would be `:0` . You may now reconnect any displays you were using before. Insert the number you just determined in the `env name='DISPLAY'` line below.

- Add the following QEMU command line arguments:

`$ virsh edit vmname`
```
...
  <qemu:commandline>
    <qemu:arg value="-display"/>
    <qemu:arg value="gtk,gl=on,zoom-to-fit=off"/>
    <qemu:env name="DISPLAY" value=":0"/>
  </qemu:commandline>
  <qemu:override>
    <qemu:device alias="hostdev0">
      <qemu:frontend>
        <qemu:property name="display" type="string" value="on"/>
        ...
      </qemu:frontend>
    </qemu:device>
  </qemu:override>
...
```

#### scaling

In windowed mode, `-display gtk,gl=on,zoom-to-fit=off` makes the GTK display window size be as large as the resolution of the guest display is, this gives you 1:1 pixel aspect ratio. Turning this on or leaving it out makes the guest display stretch/shrink to how big the GTK window happens to be (ugly scaling).

In fullscreen, you will get scaling anyways and when you change the guest resolution, the scaling only updates when lowering the resolution. When you increase the resolution the image grows larger than your display, so you need to exit fullscreen and enter it again.

#### GTK display CPU load

This is a tradeoff between methods of copying the guest framebuffer to the GTK display window.

`gl=es` in place of `gl=on` delegates the task of copying the guest framebuffer to the GPU (via DMA).

This reduces the CPU load of the GTK display and can yield a much more responsive guest, especially on weak CPUs.

When this frame buffer copy operation shares GPU resources with an application loading the GPU, the displayed FPS are likely to drop and stuttering (irregular intervals between displayed frames) is likely to occur.

### Output using SPICE with MESA EGL

#### QEMU CLI

Add `-display spice-app,gl=on` to the command line. `virt-viewer` must be installed.

#### libvirt

1. Ensure the above added `<hostdev>` device have the `display` attribute set to `'on'`.
2. Remove all `<graphics>` and `<video>` devices.
3. Add the following devices:

`$ virsh edit vmname`
```
...
    <graphics type='spice'>
      <listen type='none'/>
      <gl enable='yes'/>
    </graphics>
    <video>
      <model type='none'/>
    </video>
...
```

There is an optional attribute `rendernode` in the `gl` tag to allow specify the renderer, e.g.:

```
<gl enable='yes' rendernode='/dev/dri/by-path/pci-0000:00:02.0-render'/>
```

### Output using SPICE with NVIDIA EGL or VNC

#### libvirt

1. Ensure the above added \<hostdev> device have the display attribute set to 'on'.
2. Remove all \<graphics> and \<video> devices.
3. Add the following devices:

`$ virsh edit vmname`
```
...
    <graphics type='spice' autoport='yes'>
      <listen type='address'/>
    </graphics>
    <graphics type='egl-headless'/>
    <video>
      <model type='none'/>
    </video>
...
```

The `<graphics type='spice'>` type can be changed to 'vnc' to use VNC instead.

Also there is an *optional* tag \<gl> inside \<graphics type='egl-headless'> tag to force a specific renderer, do not put inside the 'spice' graphics due the mentioned bug, example:

```
<graphics type='egl-headless'>
  <gl rendernode='/dev/dri/by-path/pci-0000:00:02.0-render'/>
</graphics>
```

### Disable all outputs

If all outputs are disabled, the only way to see the display output would then be using a software server like RDP, VNC or Looking Glass. See [PCI passthrough via OVMF#Using Looking Glass to stream guest screen to the host](PCI_passthrough_via_OVMF/special-procedures.md#using-looking-glass-to-stream-guest-screen-to-the-host) for details.

#### QEMU CLI

In the `-device vfio-pci` parameter, remove `ramfb=on` and change to `display=off`. Add `-vga none` to disable the QEMU VGA adapter.

#### libvirt

To ensure no emulated GPU is added, one can edit the virtual machine configuration and do the following changes:

1. Remove all \<graphics> devices.
2. Change the \<video> device to be type 'none'.
3. Ensure the above added \<hostdev> device have the `display` attribute set to 'off'.

## Troubleshooting

### Missing mdev_supported_types directory

If you have followed instructions and added `i915.enable_gvt=1` kernel parameter, but there is still no `/sys/bus/pci/devices/0000:02:00.0/mdev_supported_types` directory, first double-check that the `kvmgt` module is loaded.

You should also check whether your hardware is supported. Check the output of [dmesg](Core_utilities.md#essentials) for this message:

`# dmesg | grep -i gvt`
```
[    4.227468] [drm] Unsupported device. GVT-g is disabled
```

If that is the case, you may want to check upstream for support plans. For example, for the "Coffee Lake" (CFL) platform support, see <https://github.com/intel/gvt-linux/issues/53>

### Windows hanging with bad memory error

If Windows is hanging due to a Bad Memory error look for more details via *dmesg*. If the host kernel logs show something like rlimit memory exceeded, you may need to increase the max memory Linux allows QEMU to allocate. Assuming you are in the group `kvm`, add the following to `/etc/security/limits.d/42-intel-gvtg.conf` and restarting the system.

```
# qemu kvm, need high memlock to allocate memory for vga-passthrough
@kvm - memlock 8388608
```

### Using Intel GVT-G in combination with PRIME render offload

Using Intel GVT-G while also using NVIDIA's [PRIME render offload](PRIME.md#prime-render-offload) on the host causes several [issues](https://github.com/intel/gvt-linux/issues/162) on the guest. It is suggested to use [bbswitch](Bumblebee.md#power-management) to keep the card powered off or use it in conjunction with [Bumblebee](Bumblebee.md), [nvidia-xrun](Nvidia-xrun.md) or [optimus-manager](NVIDIA_Optimus.md#using-optimus-manager).

### No display

If your virtual machine is not displaying anything when using RAMFB display, try setting the following additional options to the existing \<qemu:commandline> tag:

`$ virsh edit vmname`
```
...
  <qemu:commandline>
    <qemu:arg value="-set"/>
    <qemu:arg value="device.hostdev0.display=on"/>
  </qemu:commandline>
...
```

> **Note:** As of QEMU 8.1.0, qemu-ui-gtk with OpenGL [is reported to be broken](https://gitlab.com/qemu-project/qemu/-/issues/1891) for GVT-g, resulting in a black guest display after guest driver initialization and the message `qemu: eglCreateImageKHR failed` being printed to the terminal if running *qemu* directly (without libvirt). [Downgrade](https://wiki.archlinux.org/title/Downgrading_packages) to 8.0.4 for a temporary fix.

### Garbled graphics

If your virtual machine is displaying artifacts when the mouse enters the virtual machine screen, the following [workaround](https://github.com/intel/gvt-linux/issues/152#issuecomment-637790127) might work.

First modify the XML schema as shown on [#libvirt 2](Intel_GVT-g.md#libvirt-1).

Then, insert this right above the closing \</domain> tag, taking care to add to the existing \<qemu:commandline> tag, if existing:

`$ virsh edit vmname`
```
...
  <qemu:commandline>
    <qemu:env name="MESA_LOADER_DRIVER_OVERRIDE" value="i965"/>
  </qemu:commandline>
...
```

### Host hanging when trying to suspend

After creating a GVT-g virtual GPU, host may hang when trying to suspend. See [github](https://github.com/intel/gvt-linux/issues/156) to trace this bug.

A workaround is to remove the created GVT-g virtual GPUs before suspend and recreate the GVT-g virtual GPUs after waking from suspend. You can install [gvtg_vgpu-git](https://aur.archlinux.org/packages/gvtg_vgpu-git/) (AUR) package to automatically do this for you.

### Changing the display resolution of virtual GPU

The display resolution of vGPU, by default, is the maximum resolution the vGPU is capable of. The display content will be scaled to this resolution by vGPU regardless of what resolution is set by guest OS. This would produce bad quality pictures in the viewer.

To change the display resolution, append `xres` and `yres` configuration into the `<qemu:override>` element:

`$ virsh edit vmname`
```
...
  <qemu:override>
    <qemu:device alias="hostdev0">
      <qemu:frontend>
        ...
        <qemu:property name="xres" type="unsigned" value="800"/>
        <qemu:property name="yres" type="unsigned" value="600"/>
        ...
      </qemu:frontend>
    </qemu:device>
  </qemu:override>
...
```

## See also

- [Official GVT-g Setup Guide](https://github.com/intel/gvt-linux/wiki/GVTg_Setup_Guide)
- [Official GVT-g DMA-BUF User Guide](https://github.com/intel/gvt-linux/wiki/Dma_Buf_User_Guide).
- [Running Windows via QEMU/KVM and Intel GVT-g](https://www.reddit.com/r/VFIO/comments/8h352p/guide_running_windows_via_qemukvm_and_intel_gvtg/)
- [Blog post about using GVT](https://blog.bepbep.co/gvt/)
- [libvirt's QEMU driver specific configuration documents](https://libvirt.org/drvqemu.html)
