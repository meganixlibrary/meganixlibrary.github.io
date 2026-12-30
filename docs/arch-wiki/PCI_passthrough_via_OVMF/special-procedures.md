---
title: "PCI passthrough via OVMF: Special procedures"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/PCI_passthrough_via_OVMF#Special_procedures"
license: "GFDL-1.3-or-later"
categories: ["Virtualization"]
revision: 883556
updated: "2026-08-18"
part_of: "PCI_passthrough_via_OVMF.md"
---

# PCI passthrough via OVMF: Special procedures

Certain setups require specific configuration tweaks in order to work properly. If you are having problems getting your host or your virtual machine to work properly, see if your system matches one of the cases below and try adjusting your configuration accordingly.

## Using identical guest and host GPUs

> **This article or section needs expansion.** **Reason:** A number of users have been having issues with this, it should probably be adressed by the article. (Discuss in [Talk:PCI passthrough via OVMF#Additionnal sections](https://wiki.archlinux.org/title/Talk:PCI_passthrough_via_OVMF#Additionnal_sections))

Due to how vfio-pci uses your vendor and device id pair to identify which device they need to bind to at boot, if you have two GPUs sharing such an ID pair you will not be able to get your passthrough driver to bind with just one of them. This sort of setup makes it necessary to use a script, so that whichever driver you are using is instead assigned by pci bus address using the `driver_override` mechanism.

### Script variants

#### Passthrough all GPUs but the boot GPU

Here, we will make a script to bind vfio-pci to all GPUs but the boot gpu. Create the following script (and do not forget to make it [executable](../Help/Reading.md#make-executable)):

`/usr/local/bin/vfio-pci-override.sh`
```
#!/bin/sh

for i in /sys/bus/pci/devices/*/boot_vga; do
    if [ $(cat "$i") -eq 0 ]; then
        GPU="${i%/boot_vga}"
        AUDIO="$(echo "$GPU" | sed -e "s/0$/1/")"
        USB="$(echo "$GPU" | sed -e "s/0$/2/")"
        echo "vfio-pci" > "$GPU/driver_override"
        if [ -d "$AUDIO" ]; then
            echo "vfio-pci" > "$AUDIO/driver_override"
        fi
        if [ -d "$USB" ]; then
            echo "vfio-pci" > "$USB/driver_override"
        fi
    fi
done

modprobe -i vfio-pci
```

#### Passthrough selected GPU

In this case we manually specify the GPU to bind.

```
#!/bin/sh

DEVS="0000:03:00.0 0000:03:00.1"

if [ ! -z "$(ls -A /sys/class/iommu)" ]; then
    for DEV in $DEVS; do
        echo "vfio-pci" > /sys/bus/pci/devices/$DEV/driver_override
    done
fi

modprobe -i vfio-pci
```

#### Passthrough IOMMU Group based of GPU

Simplifying the passthrough of other necessary devices from selected GPU(s). Things like the graphicscard's onboard Audio, USB and RGB controllers.

```
#!/bin/sh

DEVS="0000:03:00.0"

if [ ! -z "$(ls -A /sys/class/iommu)" ]; then
    for DEV in $DEVS; do
        for IOMMUDEV in $(ls /sys/bus/pci/devices/$DEV/iommu_group/devices) ; do
            echo "vfio-pci" > /sys/bus/pci/devices/$IOMMUDEV/driver_override
        done
    done
fi

modprobe -i vfio-pci
```

### Script installation

Edit `/etc/mkinitcpio.conf`:

1. Add `modconf` to the [HOOKS](../Mkinitcpio.md#hooks) array and `/usr/local/bin/vfio-pci-override.sh` to the [FILES](../Mkinitcpio.md#binaries-and-files) array.

Edit `/etc/modprobe.d/vfio.conf`:

1. Add the following line: `install vfio-pci /usr/local/bin/vfio-pci-override.sh`
2. [Regenerate the initramfs](../Mkinitcpio.md#image-creation-and-activation) and reboot.

## Passing the boot GPU to the guest

> **This article or section needs expansion.** **Reason:** This is related to VBIOS issues and should be moved into a separate section regarding VBIOS compatibility. (Discuss in [Talk:PCI passthrough via OVMF#UEFI (OVMF) Compatibility in VBIOS](https://wiki.archlinux.org/title/Talk:PCI_passthrough_via_OVMF#UEFI_%28OVMF%29_Compatibility_in_VBIOS))

The GPU marked as `boot_vga` is a special case when it comes to doing PCI passthroughs, since the BIOS needs to use it in order to display things like boot messages or the BIOS configuration menu. To do that, it makes [a copy of the VGA boot ROM which can then be freely modified](https://www.redhat.com/archives/vfio-users/2016-May/msg00224.html). This modified copy is the version the system gets to see, which the passthrough driver may reject as invalid. As such, it is generally recommended to change the boot GPU in the BIOS configuration so the host GPU is used instead or, if that is not possible, to swap the host and guest cards in the machine itself.

## Using Looking Glass to stream guest screen to the host

It is possible to make a virtual machine share the monitor, and optionally a keyboard and a mouse with a help of [Looking Glass](https://looking-glass.io/).

### Install the application on the host machine

Go to the project's website and follow the instructions on the "Build" section of the docs. Optionally, you can also install the KVMFR (KVM FrameRelay) [kernel module](../Kernel_module.md) with [DKMS](../Dynamic_Kernel_Module_Support.md), which requires installing the headers package for your kernel(s), like [linux-headers](https://archlinux.org/packages/?name=linux-headers).

> **Note:** If you want more convenience, you can install the [looking-glass](https://aur.archlinux.org/packages/looking-glass/) (AUR) and [looking-glass-module-dkms](https://aur.archlinux.org/packages/looking-glass-module-dkms/) (AUR) packages from the [AUR](https://wiki.archlinux.org/title/Arch_User_Repository). However, these are not supported by upstream, so if you end up having issues refer to the AUR pages.

### Adding IVSHMEM Device to virtual machines

Looking Glass works by creating a shared memory buffer between a host and a guest. This is a lot faster than streaming frames via localhost, but requires additional setup.

#### Calculating the needed memory

You will first need to calculate the memory size to be suitable for your desired maximum resolution using the following formula:

```
Width x Height x BPP x 2 = frame size in bytes
frame size in bytes ÷ 1048576 =  frame size in MiB
frame size in MiB + 10 = required size in MiB
```

The result must be **rounded up** to the nearest power of 2. Finally:

```
required size in MiB * 1048576 = required size in bytes
```

BPP (Bits Per Pixel) is 4 for SDR and 8 for [HDR](../HDR.md).

Example with 1920x1080 and SDR:

```
1920 x 1080 x 4 x 2 = 16,588,800 bytes
16,588,800 / 1048576 = 15.82 MiB + 10 = 25.82 ---> use 32 MiB (and 33554432 bytes)
```

#### Standard shared memory

This method does not need the KVMFR module to be installed on the host.

With your virtual machine turned off, open the machine configuration:

`$ virsh edit vmname`
```
...
<devices>
    ...
  <shmem name='looking-glass'>
    <model type='ivshmem-plain'/>
    <size unit='M'>32</size>
  </shmem>
</devices>
...
```

Replace `32` with the value that you calculated, in MiB. Next create a configuration file to create the shared memory file on boot:

`/etc/tmpfiles.d/10-looking-glass.conf`
```
#  Path                    Mode  UID   GID  Age  Argument
f  /dev/shm/looking-glass  0660  user  kvm  -    -
```

Replace `user` with your username.

Ask [systemd-tmpfiles](../Systemd.md#systemd-tmpfiles---temporary-files) to create the shared memory file now without waiting to next boot:

```
# systemd-tmpfiles --create /etc/tmpfiles.d/10-looking-glass.conf
```

> **Note:** If you change the size of your shmem device, you might need to remove the device, and rerun the above command to generate a new device. Otherwise libvirt/qemu will complain about mismatched backing size.

#### KVMFR module

Alternatively, you can use the KVMFR module (recommended by upstream). After [installing it](special-procedures.md#install-the-application-on-the-host-machine), create the following file:

`/etc/modprobe.d/kvmfr.conf`
```
options kvmfr static_size_mb=32
```

Replace `32` with the required value you calculated previously, in MiB. Now simply run `modprobe kvmfr`.

Loading the module creates the `/dev/kvmfr0` node. To automatically give your user permission to access it, create the following [udev](../Udev.md) rule:

`/etc/udev/rules.d/60-kvmfr.rules`
```
SUBSYSTEM=="kvmfr", GROUP="kvm", MODE="0660", TAG+="uaccess"
```

Sourced from [the Looking Glass Discord server](https://discord.com/channels/804108879436316733/804124341557657691/1418477027585032202). Rule developed after the release of [systemd](../Systemd.md) v258, which [changed how device nodes are handled](https://github.com/systemd/systemd/issues/39056). Official Looking Glass documentation [will be updated with version B8](https://discord.com/channels/804108879436316733/804124341557657691/1418573581754826843).

You also need to edit the `/etc/libvirt/qemu.conf` file and uncomment the `cgroup_device_acl` block, adding `/dev/kvmfr0` to the list. To make this change active you then must restart `libvirtd.service`.

Finally, edit the virtual machine's XML:

`$ virsh edit vmname`
```
<domain type='kvm' xmlns:qemu='http://libvirt.org/schemas/domain/qemu/1.0'>

...

<qemu:commandline>
  <qemu:arg value="-device"/>
  <qemu:arg value="{'driver':'ivshmem-plain','id':'shmem0','memdev':'looking-glass'}"/>
  <qemu:arg value="-object"/>
  <qemu:arg value="{'qom-type':'memory-backend-file','id':'looking-glass','mem-path':'/dev/kvmfr0','size':[required_memory_size_in_bytes],'share':true}"/>
</qemu:commandline>
</domain>
```

Add the required value, in bytes, that you calculated earlier.

You can load this module automatically [at boot time](../Kernel_module.md#systemd) (as suggested by upstream) or whenever a virtual machine starts with a [libvirt hook](../Libvirt/hooks.md):

`/etc/libvirt/hooks/qemu.d/looking-glass.sh`
```
#!/bin/env sh

OPERATION="$2"

case "$OPERATION" in
    prepare)
        modprobe -s kvmfr
        ;;

    release)
        modprobe -sr kvmfr
        ;;
        
    *)
        exit 0
        ;;

esac
```

Make the hook [executable](../Help/Reading.md#make-executable), if needed.

### Installing the IVSHMEM Host to Windows guest

Currently Windows does not notify users about a new IVSHMEM device, it silently installs a dummy driver. To actually enable the device, you have to go into Device Manager and update the driver for the device under the "System Devices" node for **"PCI standard RAM Controller"**.

Download the signed driver [from Red Hat](https://fedorapeople.org/groups/virt/virtio-win/direct-downloads/upstream-virtio/). Once the driver is installed, you must download the [looking-glass-host](https://looking-glass.io/downloads) package that matches the client you have installed on the host system, and install it on your guest system.

In order to run it you would also need to install Microsoft Visual C++ Redistributable from [Microsoft](https://www.visualstudio.com/downloads/) (it can be installed with [winget](https://learn.microsoft.com/en-us/windows/package-manager/winget/)).

The recent version will automatically install a service that starts the daemon on boot. The logs of the host daemon are located at `%ProgramData%\Looking Glass (host)\looking-glass-host.txt` on the guest system.

### Setting up the null video device

(Retrieved from [\[5\]](https://looking-glass.io/docs/stable/install/#spice-server))

If you would like to use Spice to give you keyboard and mouse input along with clipboard sync support, make sure you have a `<graphics type='spice'>` device, then:

- Find your `<video>` device, and set `<model type='none'/>`
- If you cannot find it, make sure you have a `<graphics>` device, save and edit again

### Starting the client

You can start it once the virtual machine is set up and running with:

```
$ looking-glass-client
```

If you do not want to use Spice to control the guest mouse and keyboard you can disable the Spice server:

```
$ looking-glass-client -s
```

Additionally you may want to start Looking Glass Client in full screen, otherwise the image may be scaled down resulting in poor image fidelity.

```
$ looking-glass-client -F
```

To inhibit your host's screensaver start Looking Glass with the `-S` flag.

```
$ looking-glass-client -S
```

This does not work on some DEs, including KDE. The issue with KDE is likely related to [this behaviour](https://bugs.kde.org/show_bug.cgi?id=383575). To temporarily disable the host's screensaver while using Looking Glass and KDE you can wrap Looking Glass in the following script:

```
#!/bin/sh
kwriteconfig6 --file kscreenlockerrc --group Daemon --key Autolock false
qdbus org.freedesktop.ScreenSaver /ScreenSaver configure
looking-glass-client
kwriteconfig6 --file kscreenlockerrc --group Daemon --key Autolock true
qdbus org.freedesktop.ScreenSaver /ScreenSaver configure
```

Launch with the `--help` option for further information.

### Configuring the client

The client loads configuration files from the following locations by default:

- `/etc/looking-glass-client.ini`

- `$HOME/.looking-glass-client.ini`

- `$XDG_CONFIG_HOME/looking-glass/client.ini` (usually `$HOME/.config/looking-glass/client.ini`)

All configuration files are loaded in order. Duplicate entries override earlier ones. This means you can set a system-wide configuration in `/etc/looking-glass-client.ini`, and override specific options for just your user in `$HOME/.looking-glass-client.ini`, which is overlayed on top of the system-wide configuration.

When first launched, the client will create the folder `$XDG_CONFIG_HOME/looking-glass/` if it does not yet exist.

The format of config files is the commonly known [INI format](https://en.wikipedia.org/wiki/INI_file), for example:

`$XDG_CONFIG_HOME/looking-glass/client.ini`
```
[win]
fullScreen=yes

[egl]
nvGain=1

; this is a comment
```

### Additional information

Refer to the [upstream documentation](https://looking-glass.io/docs/) for further details.

## Swap peripherals to and from the Host

Looking Glass includes a Spice client in order to control mouse movement on the Windows guest. However this may have too much latency for certain applications, such as gaming. An alternative method is passing through specific USB devices for minimal latency. This allows for switching the devices between host and guest.

First create a `.xml` file for the device(s) you wish to pass-through, which libvirt will use to identify the device(s).

`~/.VFIOinput/input_1.xml`
```
<hostdev mode='subsystem' type='usb'>
<source>
<vendor id='0x[Before Colon]'/>
<product id='0x[After Colon]'/>
</source>
</hostdev>
```

Replace \[Before/After Colon\] with the contents of the [lsusb(8)](https://man.archlinux.org/man/lsusb.8) command, specific to the device(s) you want to pass-through.

As an example, assume a mouse you want to pass through is `Bus 005 Device 002: ID 1532:0037 Razer USA, Ltd`. You would replace `vendor id` with 1532, and `product id` with 0037.

Repeat this process for any additional USB devices you want to pass-through. If your mouse/keyboard has multiple entries in `lsusb` (perhaps if it is wireless) then create additional XML files for each.

> **Note:** Do not forget to change the path & name of the script(s) above and below to match your user and specific system.

Next a sh script file is needed to tell libvirt what to attach/detach the USB devices to the guest.

`~/.VFIOinput/input_attach.sh`
```
#!/bin/env sh

virsh attach-device [VirtualMachine-Name] [USBdevice]
```

Replace \[VirtualMachine-Name\] with the name of your virtual machine, which can be seen under [virt-manager](../Virt-manager.md). Additionally replace \[USBdevice\] with the **full** path to the `.xml` file for the device you wish to pass-through. Add additional lines for more than 1 device. For example:

`~/.VFIOinput/input_attach.sh`
```
#!/bin/env sh

virsh attach-device win10 /home/$USER/.VFIOinput/input_mouse.xml
virsh attach-device win10 /home/$USER/.VFIOinput/input_keyboard.xml
```

Next, duplicate the script file and replace `attach-device` with `detach-device`, so the devices are returned to the host after the virtual machine is powered down. Ensure all scripts are [executable](../Help/Reading.md#make-executable).

These 2 script files can now be executed to attach or detach your USB devices from the host to the guest virtual machine. It is important to note that they may need to be executed as root. To run the script from the Windows virtual machine, one possibility is using [PuTTY](../PuTTY.md) to [SSH](../Secure_Shell.md) into the host, and execute the script. On Windows PuTTY comes with plink.exe which can execute singular commands over SSH before then logging out, instead of opening a SSH terminal, all in the background.

`detach_devices.bat`
```
"C:\Program Files\PuTTY\plink.exe" root@$HOST_IP -pw $ROOTPASSWORD /home/$USER/.VFIOinput/input_detach.sh
```

Replace `$HOST_IP` with the Host [IP Address](../Network_configuration.md#ip-addresses) and $ROOTPASSWORD with the root password.

> **Warning:** This method is insecure if somebody has access to your virtual machine, since they could open the file and read your password. It is advisable to use [SSH keys](../SSH_keys.md) instead!

You may also want to execute the script files using key binds. On Windows one option is [Autohotkey](https://autohotkey.com/), and on the Host [Xbindkeys](../Xbindkeys.md). Because of the need to run the scripts as root, you may also need to use [Polkit](../Polkit.md) or [Sudo](../Sudo.md), which can both be used to authenticate specific executables as able to run as root without needing a password.

## Bypassing the IOMMU groups (ACS override patch)

If you find your PCI devices grouped among others that you do not wish to pass through, you may be able to separate them using Alex Williamson's ACS override patch. Make sure you understand [the potential risk](https://vfio.blogspot.com/2014/08/iommu-groups-inside-and-out.html) of doing so.

You will need a kernel with the patch applied. The easiest method to acquiring this is through the [linux-zen](https://archlinux.org/packages/?name=linux-zen) or [linux-vfio](https://aur.archlinux.org/packages/linux-vfio/) (AUR) package.

In addition, the ACS override patch needs to be enabled with kernel command line options. The patch file adds the following documentation:

```
pcie_acs_override =
        [PCIE] Override missing PCIe ACS support for:
    downstream
        All downstream ports - full ACS capabilties
    multifunction
        All multifunction devices - multifunction ACS subset
    id:nnnn:nnnn
        Specfic device - full ACS capabilities
        Specified as vid:did (vendor/device ID) in hex
```

The option `pcie_acs_override=downstream,multifunction` should break up as many devices as possible.

After installation and configuration, reconfigure your [kernel parameters](../Kernel_parameters.md) to load the new kernel with the `pcie_acs_override=` option enabled.
