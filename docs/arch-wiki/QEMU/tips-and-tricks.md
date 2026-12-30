---
title: "QEMU: Tips and tricks"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/QEMU#Tips_and_tricks"
license: "GFDL-1.3-or-later"
categories: ["Emulation", "Hypervisors"]
revision: 887944
updated: "2026-10-15"
part_of: "QEMU.md"
---

# QEMU: Tips and tricks

## Improve virtual machine performance

There are a number of techniques that you can use to improve the performance of the virtual machine. For example:

- Apply [#Enabling KVM](running-a-virtualized-system.md#enabling-kvm) for full virtualization.
- Use the `-cpu host` option to make QEMU emulate the host's exact CPU rather than a more generic CPU.
- Especially for Windows guests, enable [Hyper-V enlightenments](https://blog.wikichoon.com/2014/07/enabling-hyper-v-enlightenments-with-kvm.html): `-cpu host,hv_relaxed,hv_spinlocks=0x1fff,hv_vapic,hv_time`. See the [QEMU documentation](https://www.qemu.org/docs/master/system/i386/hyperv.html) for more information and flags.
- multiple cores can be assigned to the guest using the `-smp cores=x,threads=y,sockets=1,maxcpus=z` option. The threads parameter is used to assign [SMT cores](https://www.tomshardware.com/reviews/simultaneous-multithreading-definition,5762.html). Leaving a physical core for QEMU, the hypervisor and the host system to operate unimpeded is highly beneficial.
- Make sure you have assigned the virtual machine enough memory. By default, QEMU only assigns 128 MiB of memory to each virtual machine. Use the `-m` option to assign more memory. For example, `-m 1024` runs a virtual machine with 1024 MiB of memory.
- If supported by drivers in the guest operating system, use virtio for network and/or block devices, see [#Using virtio drivers](using-virtio-drivers.md).
- Use TAP devices instead of user-mode networking, see [#Tap networking with QEMU](networking.md#tap-networking-with-qemu).
- If the guest OS is doing heavy writing to its disk, you may benefit from certain mount options on the host's file system. For example, you can mount an [ext4 file system](../Ext4.md) with the option `barrier=0`. You should read the documentation for any options that you change because sometimes performance-enhancing options for file systems come at the cost of data integrity.
- If you have a raw disk or partition, you may want to disable the cache:
  ```
  $ qemu-system-x86_64 -drive file=/dev/disk,if=virtio,cache=none
  ```
- Use the native Linux AIO:
  ```
  $ qemu-system-x86_64 -drive file=disk_image,if=virtio,aio=native,cache.direct=on
  ```
- If you are running multiple virtual machines concurrently that all have the same operating system installed, you can save memory by enabling [kernel same-page merging](https://en.wikipedia.org/wiki/Kernel_SamePage_Merging_%28KSM%29). See [#Enabling KSM](tips-and-tricks.md#enabling-ksm).
- In some cases, memory can be reclaimed from running virtual machines by running a memory ballooning driver in the guest operating system. See [#Memory ballooning](using-virtio-drivers.md#memory-ballooning).
- It is possible to use a emulation layer for an ICH-9 AHCI controller (although it may be unstable). The AHCI emulation supports [NCQ](https://en.wikipedia.org/wiki/Native_Command_Queuing), so multiple read or write requests can be outstanding at the same time:
  ```
  $ qemu-system-x86_64 -drive id=disk,file=disk_image,if=none -device ich9-ahci,id=ahci -device ide-drive,drive=disk,bus=ahci.0
  ```

See <https://www.linux-kvm.org/page/Tuning_KVM> for more information.

## Using any real partition as the single primary partition of a hard disk image

Sometimes, you may wish to use one of your system partitions from within QEMU. Using a raw partition for a virtual machine will improve performance, as the read and write operations do not go through the file system layer on the physical host. Such a partition also provides a way to share data between the host and guest.

In Arch Linux, device files for raw partitions are, by default, owned by *root* and the *disk* group. If you would like to have a non-root user be able to read and write to a raw partition, you must either change the owner of the partition's device file to that user, add that user to the *disk* group, or use [ACL](../Access_Control_Lists.md) for more fine-grained access control.

> **Warning:**
> - Although it is possible, it is not recommended to allow virtual machines to alter critical data on the host system, such as the root partition.
> - You must not mount a file system on a partition read-write on both the host and the guest at the same time. Otherwise, data corruption will result.

After doing so, you can attach the partition to a QEMU virtual machine as a virtual disk.

However, things are a little more complicated if you want to have the *entire* virtual machine contained in a partition. In that case, there would be no disk image file to actually boot the virtual machine since you cannot install a boot loader to a partition that is itself formatted as a file system and not as a partitioned device with an MBR. Such a virtual machine can be booted either by: [#Specifying kernel and initramfs manually](tips-and-tricks.md#specifying-kernel-and-initramfs-manually), [#Simulating a virtual disk with MBR](tips-and-tricks.md#simulating-a-virtual-disk-with-mbr), [#Using the device-mapper](tips-and-tricks.md#using-the-device-mapper), [#Using a linear RAID](tips-and-tricks.md#using-a-linear-raid) or [#Using a Network Block Device](tips-and-tricks.md#using-a-network-block-device).

### Specifying kernel and initramfs manually

QEMU supports loading [Linux kernels](../Kernel.md) and [initial RAM file systems](../Arch_boot_process.md#initramfs) directly, thereby circumventing [boot loaders](../Arch_boot_process.md#boot-loader). It then can be launched with the physical partition containing the root file system as the virtual disk, which will not appear to be partitioned. This is done by issuing a command similar to the following:

> **Note:** In this example, it is the **host's** images that are being used, not the guest's. If you wish to use the guest's images, either mount `/dev/sda3` read-only (to protect the file system from the host) and specify the `/full/path/to/images` or use some kexec hackery in the guest to reload the guest's kernel (extends boot time).

```
$ qemu-system-x86_64 -kernel /boot/vmlinuz-linux -initrd /boot/initramfs-linux.img -append root=/dev/sda /dev/sda3
```

In the above example, the physical partition being used for the guest's root file system is `/dev/sda3` on the host, but it shows up as `/dev/sda` on the guest.

You may, of course, specify any kernel and initramfs that you want, and not just the ones that come with Arch Linux.

When there are multiple [kernel parameters](../Kernel_parameters.md) to be passed to the `-append` option, they need to be quoted using single or double quotes. For example:

```
... -append 'root=/dev/sda1 console=ttyS0'
```

### Simulating a virtual disk with MBR

A more complicated way to have a virtual machine use a physical partition, while keeping that partition formatted as a file system and not just having the guest partition the partition as if it were a disk, is to simulate an MBR for it so that it can boot using a boot loader.

For the following, suppose you have a plain, unmounted `/dev/hdaN` partition with some file system on it you wish to make part of a QEMU disk image. The trick is to dynamically prepend a master boot record (MBR) to the real partition you wish to embed in a QEMU raw disk image. More generally, the partition can be any part of a larger simulated disk, in particular a block device that simulates the original physical disk but only exposes `/dev/hdaN` to the virtual machine.

A virtual disk of this type can be represented by a VMDK file that contains references to (a copy of) the MBR and the partition, but QEMU does not support this VMDK format. For instance, a virtual disk [created by](https://www.virtualbox.org/manual/ch09.html#rawdisk)

```
$ VBoxManage internalcommands createrawvmdk -filename /path/to/file.vmdk -rawdisk /dev/hda
```

will be rejected by QEMU with the error message

```
Unsupported image type 'partitionedDevice'
```

Note that `VBoxManage` creates two files, `file.vmdk` and `file-pt.vmdk`, the latter being a copy of the MBR, to which the text file `file.vmdk` points. Read operations outside the target partition or the MBR would give zeros, while written data would be discarded.

#### Using the device-mapper

A method that is similar to the use of a VMDK descriptor file uses the [device-mapper](https://docs.kernel.org/admin-guide/device-mapper/index.html) to prepend a loop device attached to the MBR file to the target partition. In case we do not need our virtual disk to have the same size as the original, we first create a file to hold the MBR:

```
$ dd if=/dev/zero of=/path/to/mbr count=2048
```

Here, a 1 MiB (2048 \* 512 bytes) file is created in accordance with partition alignment policies used by modern disk partitioning tools. For compatibility with older partitioning software, 63 sectors instead of 2048 might be required. The MBR only needs a single 512 bytes block, the additional free space can be used for a BIOS boot partition and, in the case of a hybrid partitioning scheme, for a GUID Partition Table. Then, we attach a loop device to the MBR file:

`# losetup --show -f /path/to/mbr`
```
/dev/loop0
```

In this example, the resulting device is `/dev/loop0`. The device mapper is now used to join the MBR and the partition:

```
# echo "0 2048 linear /dev/loop0 0
2048 `blockdev --getsz /dev/hdaN` linear /dev/hdaN 0" | dmsetup create qemu
```

The resulting `/dev/mapper/qemu` is what we will use as a QEMU raw disk image. Additional steps are required to create a partition table (see the section that describes the use of a linear RAID for an example) and boot loader code on the virtual disk (which will be stored in `/path/to/mbr`).

The following setup is an example where the position of `/dev/hdaN` on the virtual disk is to be the same as on the physical disk and the rest of the disk is hidden, except for the MBR, which is provided as a copy:

```
# dd if=/dev/hda count=1 of=/path/to/mbr
# loop=`losetup --show -f /path/to/mbr`
# start=`blockdev --report /dev/hdaN | tail -1 | awk '{print $5}'`
# size=`blockdev --getsz /dev/hdaN`
# disksize=`blockdev --getsz /dev/hda`
# echo "0 1 linear $loop 0
1 $((start-1)) zero
$start $size linear /dev/hdaN 0
$((start+size)) $((disksize-start-size)) zero" | dmsetup create qemu
```

The table provided as standard input to `dmsetup` has a similar format as the table in a VMDK descriptor file produced by `VBoxManage` and can alternatively be loaded from a file with `dmsetup create qemu --table table_file`. To the virtual machine, only `/dev/hdaN` is accessible, while the rest of the hard disk reads as zeros and discards written data, except for the first sector. We can print the table for `/dev/mapper/qemu` with `dmsetup table qemu` (use `udevadm info -rq name /sys/dev/block/major:minor` to translate `major:minor` to the corresponding `/dev/blockdevice` name). Use `dmsetup remove qemu` and `losetup -d $loop` to delete the created devices.

A situation where this example would be useful is an existing Windows XP installation in a multi-boot configuration and maybe a hybrid partitioning scheme (on the physical hardware, Windows XP could be the only operating system that uses the MBR partition table, while more modern operating systems installed on the same computer could use the GUID Partition Table). Windows XP supports hardware profiles, so that that the same installation can be used with different hardware configurations alternatingly (in this case bare metal vs. virtual) with Windows needing to install drivers for newly detected hardware only once for every profile. Note that in this example the boot loader code in the copied MBR needs to be updated to directly load Windows XP from `/dev/hdaN` instead of trying to start the multi-boot capable boot loader present in the original system. Alternatively, a copy of the boot partition containing the boot loader installation can be included in the virtual disk the same way as the MBR.

#### Using a linear RAID

You can also do this using software [RAID](../RAID.md) in linear mode and a loopback device:

First, you create some small file to hold the MBR:

```
$ dd if=/dev/zero of=/path/to/mbr count=32
```

Here, a 16 KiB (32 \* 512 bytes) file is created. It is important not to make it too small (even if the MBR only needs a single 512 bytes block), since the smaller it will be, the smaller the chunk size of the software RAID device will have to be, which could have an impact on performance. Then, you setup a loopback device to the MBR file:

```
# losetup -f /path/to/mbr
```

Let us assume the resulting device is `/dev/loop0`, because we would not already have been using other loopbacks. Next step is to create the "merged" MBR + `/dev/hdaN` disk image using software RAID:

```
# modprobe linear
# mdadm --build --verbose /dev/md0 --chunk=16 --level=linear --raid-devices=2 /dev/loop0 /dev/hdaN
```

The resulting `/dev/md0` is what you will use as a QEMU raw disk image (do not forget to set the permissions so that the emulator can access it). The last (and somewhat tricky) step is to set the disk configuration (disk geometry and partitions table) so that the primary partition start point in the MBR matches the one of `/dev/hdaN` inside `/dev/md0` (an offset of exactly 16 \* 512 = 16384 bytes in this example). Do this using `fdisk` on the host machine, not in the emulator: the default raw disc detection routine from QEMU often results in non-kibibyte-roundable offsets (such as 31.5 KiB, as in the previous section) that cannot be managed by the software RAID code. Hence, from the host:

```
# fdisk /dev/md0
```

Press `X` to enter the expert menu. Set number of 's'ectors per track so that the size of one cylinder matches the size of your MBR file. For two heads and a sector size of 512, the number of sectors per track should be 16, so we get cylinders of size 2x16x512=16k.

Now, press `R` to return to the main menu.

Press `P` and check that the cylinder size is now 16k.

Now, create a single primary partition corresponding to `/dev/hdaN`. It should start at cylinder 2 and end at the end of the disk (note that the number of cylinders now differs from what it was when you entered fdisk.

Finally, 'w'rite the result to the file: you are done. You now have a partition you can mount directly from your host, as well as part of a QEMU disk image:

```
$ qemu-system-x86_64 -hdc /dev/md0 [...]
```

You can, of course, safely set any boot loader on this disk image using QEMU, provided the original `/dev/hdaN` partition contains the necessary tools.

#### Using a Network Block Device

With [Network Block Device](https://docs.kernel.org/admin-guide/blockdev/nbd.html), Linux can use a remote server as one of its block device. You may use `nbd-server` (from the [nbd](https://archlinux.org/packages/?name=nbd) package) to create an MBR wrapper for QEMU.

Assuming you have already set up your MBR wrapper file like above, rename it to `wrapper.img.0`. Then create a symbolic link named `wrapper.img.1` in the same directory, pointing to your partition. Then put the following script in the same directory:

```
#!/bin/sh
dir="$(realpath "$(dirname "$0")")"
cat >wrapper.conf <<EOF
[generic]
allowlist = true
listenaddr = 127.713705
port = 10809

[wrap]
exportname = $dir/wrapper.img
multifile = true
EOF

nbd-server \
    -C wrapper.conf \
    -p wrapper.pid \
    "$@"
```

The `.0` and `.1` suffixes are essential; the rest can be changed. After running the above script (which you may need to do as root to make sure nbd-server is able to access the partition), you can launch QEMU with:

```
qemu-system-x86_64 -drive file=nbd:127.713705:10809:exportname=wrap [...]
```

## Starting QEMU virtual machines on boot

### With libvirt

If a virtual machine is set up with [libvirt](../Libvirt.md), it can be configured with `virsh autostart` or through the *virt-manager* GUI to start at host boot by going to the Boot Options for the virtual machine and selecting "Start virtual machine on host boot up".

### With systemd service

To run QEMU virtual machines on boot, you can use following systemd unit and config.

`/etc/systemd/system/qemu@.service`
```
[Unit]
Description=QEMU virtual machine

[Service]
Environment="haltcmd=kill -INT $MAINPID"
EnvironmentFile=/etc/conf.d/qemu.d/%i
ExecStart=/usr/bin/qemu-system-x86_64 -name %i -enable-kvm -m 512 -nographic $args
ExecStop=/usr/bin/bash -c ${haltcmd}
ExecStop=/usr/bin/bash -c 'while nc localhost 7100; do sleep 1; done'

[Install]
WantedBy=multi-user.target
```

> **Note:** This service will wait for the console port to be released, which means that the virtual machine has been shutdown, to graciously end.

Then create per virtual machine configuration files, named `/etc/conf.d/qemu.d/vm_name`, with the variables `args` and `haltcmd` set. Example configs:

`/etc/conf.d/qemu.d/one`
```
args="-hda /dev/vg0/vm1 -serial telnet:localhost:7000,server,nowait,nodelay \
 -monitor telnet:localhost:7100,server,nowait,nodelay -vnc :0"

haltcmd="echo 'system_powerdown' | nc localhost 7100" # or netcat/ncat
```

`/etc/conf.d/qemu.d/two`
```
args="-hda /srv/kvm/vm2 -serial telnet:localhost:7001,server,nowait,nodelay -vnc :1"

haltcmd="ssh powermanager@vm2 sudo poweroff"
```

The description of the variables is the following:

- `args` - QEMU command line arguments to be used.
- `haltcmd` - Command to shut down a virtual machine safely. In the first example, the QEMU monitor is exposed via telnet using `-monitor telnet:..` and the virtual machines are powered off via ACPI by sending `system_powerdown` to monitor with the `nc` command. In the other example, SSH is used.

To set which virtual machines will start on boot-up, [enable](../Help/Reading.md#control-of-systemd-units) the `qemu@vm_name.service` systemd unit.

## Mouse integration

To prevent the mouse from being grabbed when clicking on the guest operating system's window, add the options `-usb -device usb-tablet`. This means QEMU is able to report the mouse position without having to grab the mouse. This also overrides PS/2 mouse emulation when activated. For example:

```
$ qemu-system-x86_64 -hda disk_image -m 512 -usb -device usb-tablet
```

If that does not work, try using `-vga qxl` parameter, also look at the instructions [QEMU/Troubleshooting#Mouse cursor is jittery or erratic](Troubleshooting.md#mouse-cursor-is-jittery-or-erratic).

## Pass-through host USB device

It is possible to access the physical device connected to a USB port of the host from the guest. The first step is to identify where the device is connected, this can be found running the `lsusb` command. For example:

`$ lsusb`
```
...
Bus 003 Device 007: ID 0781:5406 SanDisk Corp. Cruzer Micro U3
```

The outputs in bold above will be useful to identify respectively the *host_bus* and *host_addr* or the *vendor_id* and *product_id*.

In qemu, the idea is to emulate an EHCI (USB 2) or XHCI (USB 1.1 USB 2 USB 3) controller with the option `-device usb-ehci,id=ehci` or `-device qemu-xhci,id=xhci` respectively and then attach the physical device to it with the option `-device usb-host,..`. We will consider that *controller_id* is either `ehci` or `xhci` for the rest of this section.

Then, there are two ways to connect to the USB of the host with qemu:

1. Identify the device and connect to it on any bus and address it is attached to on the host, the generic syntax is:
   ```
   -device usb-host,bus=controller_id.0,vendorid=0xvendor_id,productid=0xproduct_id
   ```

   Applied to the device used in the example above, it becomes:
   ```
   -device usb-ehci,id=ehci -device usb-host,bus=ehci.0,vendorid=0x0781,productid=0x5406
   ```

   One can also add the `...,port=port_number` setting to the previous option to specify in which physical port of the virtual controller the device should be attached, useful in the case one wants to add multiple USB devices to the virtual machine. Another option is to use the new `hostdevice` property of `usb-host` which is available since QEMU 5.1.0, the syntax is:
   ```
   -device qemu-xhci,id=xhci -device usb-host,hostdevice=/dev/bus/usb/003/007
   ```
2. Attach whatever is connected to a given USB bus and address, the syntax is:
   ```
   -device usb-host,bus=controller_id.0,hostbus=host_bus,host_addr=host_addr
   ```

   Applied to the bus and the address in the example above, it becomes:
   ```
   -device usb-ehci,id=ehci -device usb-host,bus=ehci.0,hostbus=3,hostaddr=7
   ```

See [QEMU/USB emulation](https://www.qemu.org/docs/master/system/devices/usb.html) for more information.

> **Note:** If you encounter permission errors when running QEMU, see [udev#Introduction to udev rules](../Udev.md#introduction-to-udev-rules) for information on how to set permissions of the device.

## USB redirection with SPICE

When using [#SPICE](spice.md) it is possible to redirect USB devices from the client to the virtual machine without needing to specify them in the QEMU command. It is possible to configure the number of USB slots available for redirected devices (the number of slots will determine the maximum number of devices which can be redirected simultaneously). The main advantages of using SPICE for redirection compared to the previously-mentioned `-usbdevice` method is the possibility of hot-swapping USB devices after the virtual machine has started, without needing to halt it in order to remove USB devices from the redirection or adding new ones. This method of USB redirection also allows us to redirect USB devices over the network, from the client to the server. In summary, it is the most flexible method of using USB devices in a QEMU virtual machine.

We need to add one EHCI/UHCI controller per available USB redirection slot desired as well as one SPICE redirection channel per slot. For example, adding the following arguments to the QEMU command you use for starting the virtual machine in SPICE mode will start the virtual machine with three available USB slots for redirection:

```
-device ich9-usb-ehci1,id=usb \
-device ich9-usb-uhci1,masterbus=usb.0,firstport=0,multifunction=on \
-device ich9-usb-uhci2,masterbus=usb.0,firstport=2 \
-device ich9-usb-uhci3,masterbus=usb.0,firstport=4 \
-chardev spicevmc,name=usbredir,id=usbredirchardev1 -device usb-redir,chardev=usbredirchardev1,id=usbredirdev1 \
-chardev spicevmc,name=usbredir,id=usbredirchardev2 -device usb-redir,chardev=usbredirchardev2,id=usbredirdev2 \
-chardev spicevmc,name=usbredir,id=usbredirchardev3 -device usb-redir,chardev=usbredirchardev3,id=usbredirdev3
```

See [SPICE/usbredir](https://www.spice-space.org/usbredir.html) for more information.

Both `spicy` from [spice-gtk](https://archlinux.org/packages/?name=spice-gtk) (*Input > Select USB Devices for redirection*) and `remote-viewer` from [virt-viewer](https://archlinux.org/packages/?name=virt-viewer) (*File > USB device selection*) support this feature. Please make sure that you have installed the necessary SPICE Guest Tools on the virtual machine for this functionality to work as expected (see the [#SPICE](spice.md) section for more information).

> **Warning:** Keep in mind that when a USB device is redirected from the client, it will not be usable from the client operating system itself until the redirection is stopped. It is specially important to never redirect the input devices (namely mouse and keyboard), since it will be then difficult to access the SPICE client menus to revert the situation, because the client will not respond to the input devices after being redirected to the virtual machine.

### Automatic USB forwarding with udev

Normally, forwarded devices must be available at the boot time of the virtual machine to be forwarded. If that device is disconnected, it will not be forwarded anymore.

You can use [udev rules](../Udev.md#introduction-to-udev-rules) to automatically attach a device when it comes online. Create a `hostdev` entry somewhere on disk. [chown](../File_permissions_and_attributes.md#changing-ownership) it to root to prevent other users modifying it.

`/usr/local/hostdev-mydevice.xml`
```
<hostdev mode='subsystem' type='usb'>
  <source>
    <vendor id='0x03f0'/>
    <product id='0x4217'/>
  </source>
</hostdev>
```

Then create a *udev* rule which will attach/detach the device:

`/usr/lib/udev/rules.d/90-libvirt-mydevice`
```
ACTION=="add", \
    SUBSYSTEM=="usb", \
    ENV{ID_VENDOR_ID}=="03f0", \
    ENV{ID_MODEL_ID}=="4217", \
    RUN+="/usr/bin/virsh attach-device GUESTNAME /usr/local/hostdev-mydevice.xml"
ACTION=="remove", \
    SUBSYSTEM=="usb", \
    ENV{ID_VENDOR_ID}=="03f0", \
    ENV{ID_MODEL_ID}=="4217", \
    RUN+="/usr/bin/virsh detach-device GUESTNAME /usr/local/hostdev-mydevice.xml"
```

[Source and further reading](https://rolandtapken.de/blog/2011-04/how-auto-hotplug-usb-devices-libvirt-vms-update-1).

## Enabling KSM

Kernel Samepage Merging (KSM) is a feature of the Linux kernel that allows for an application to register with the kernel to have its pages merged with other processes that also register to have their pages merged. The KSM mechanism allows for guest virtual machines to share pages with each other. In an environment where many of the guest operating systems are similar, this can result in significant memory savings.

> **Note:** Although KSM may reduce memory usage, it may increase CPU usage. Also note some security issues may occur, see [Wikipedia:Kernel same-page merging](https://en.wikipedia.org/wiki/Kernel_same-page_merging).

To enable KSM:

```
# echo 1 > /sys/kernel/mm/ksm/run
```

To make it permanent, use [systemd's temporary files](../Systemd.md#systemd-tmpfiles---temporary-files):

`/etc/tmpfiles.d/ksm.conf`
```
w /sys/kernel/mm/ksm/run - - - - 1
```

If KSM is running, and there are pages to be merged (i.e. at least two similar virtual machines are running), then `/sys/kernel/mm/ksm/pages_shared` should be non-zero. See <https://docs.kernel.org/admin-guide/mm/ksm.html> for more information.

> **Tip:** An easy way to see how well KSM is performing is to simply print the contents of all the files in that directory:
> ```
> $ grep -r . /sys/kernel/mm/ksm/
> ```

## Multi-monitor support

The Linux QXL driver supports four heads (virtual screens) by default. This can be changed via the `qxl.heads=N` kernel parameter.

The default VGA memory size for QXL devices is 16M (VRAM size is 64M). This is not sufficient if you would like to enable two 1920x1200 monitors since that requires 2 × 1920 × 4 (color depth) × 1200 = 17.6 MiB VGA memory. This can be changed by replacing `-vga qxl` by `-vga none -device qxl-vga,vgamem_mb=32`. If you ever increase vgamem_mb beyond 64M, then you also have to increase the `vram_size_mb` option.

## Custom display resolution

A custom display resolution can be set with `-device VGA,edid=on,xres=1280,yres=720` (see [EDID](https://en.wikipedia.org/wiki/Extended_Display_Identification_Data) and [display resolution](https://en.wikipedia.org/wiki/Display_resolution)).

## Copy and paste

### SPICE

One way to share the clipboard between the host and the guest is to enable the SPICE remote desktop protocol and access the client with a SPICE client. One needs to follow the steps described in [#SPICE](spice.md). A guest run this way will support copy paste with the host.

### qemu-vdagent

QEMU provides its own implementation of the spice vdagent chardev called `qemu-vdagent`. It interfaces with the spice-vdagent guest service and allows the guest and host share a clipboard.

To access this shared clipboard with QEMU's GTK display, you will need to compile QEMU [from source](https://wiki.archlinux.org/title/Arch_build_system) with the `--enable-gtk-clipboard` configure parameter. It is sufficient to replace the installed `qemu-ui-gtk` package.

> **Note:**
> - Feature request [FS#79716](https://bugs.archlinux.org/task/79716) submitted to enable the functionality in the official package.
> - The shared clipboard in qemu-ui-gtk has been pushed back to experimental as it can [freeze guests under certain circumstances](https://gitlab.com/qemu-project/qemu/-/issues/1150). A fix has been proposed to solve the issue upstream.

Add the following QEMU command line arguments:

```
-device virtio-serial,packed=on,ioeventfd=on
-device virtserialport,name=com.redhat.spice.0,chardev=vdagent0
-chardev qemu-vdagent,id=vdagent0,name=vdagent,clipboard=on,mouse=off
```

These arguments are also valid if converted to [libvirt form](../Libvirt/tips-and-tricks.md#qemu-command-line-arguments).

> **Note:** While the spicevmc chardev will start the spice-vdagent service of the guest automatically, the qemu-vdagent chardev may not.

On linux guests, you may [start](../Help/Reading.md#control-of-systemd-units) the `spice-vdagent.service` [user unit](../Systemd/User.md) manually. On Windows guests, set the spice-agent startup type to automatic.

## Windows-specific notes

QEMU can run any version of Windows from Windows 95 through Windows 11.

It is possible to run [Windows PE](../Windows_PE.md) in QEMU.

### Fast startup

> **Note:** An administrator account is required to change power settings.

For Windows 8 (or later) guests it is better to disable "Turn on fast startup (recommended)" from the Power Options of the Control Panel as explained in the following [forum page](https://www.tenforums.com/tutorials/4189-turn-off-fast-startup-windows-10-a.html), as it causes the guest to hang during every other boot.

Fast Startup may also need to be disabled for changes to the `-smp` option to be properly applied.

### Remote Desktop Protocol

If you use a MS Windows guest, you might want to use RDP to connect to your guest virtual machine. If you are using a VLAN or are not in the same network as the guest, use:

```
$ qemu-system-x86_64 -nographic -nic user,hostfwd=tcp::5555-:3389
```

Then connect with either [rdesktop](https://archlinux.org/packages/?name=rdesktop) or [freerdp](https://archlinux.org/packages/?name=freerdp) to the guest. For example:

```
$ xfreerdp -g 2048x1152 localhost:5555 -z -x lan
```

### Time standard

By default, Windows assumes the firmware clock is set to local time, but this is usually not the case when using QEMU. To remedy this you can [configure Windows to use UTC](../System_time.md#utc-in-microsoft-windows) after the installation, or you can set the virtual clock to localtime by adding `-rtc base=localtime` to your command line.

## Clone Linux system installed on physical equipment

Linux system installed on physical equipment can be cloned for running on a QEMU virtual machine. See [Clone Linux system from hardware for QEMU virtual machine](https://coffeebirthday.wordpress.com/2018/09/14/clone-linux-system-for-qemu-virtual-machine/)

## Chrooting into arm/arm64 environment from x86_64

Sometimes it is easier to work directly on a disk image instead of the real ARM based device. This can be achieved by mounting an SD card/storage containing the *root* partition and chrooting into it.

Another use case for an ARM chroot is building ARM packages on an x86_64 machine. Here, the chroot environment can be created from an image tarball from [Arch Linux ARM](https://archlinuxarm.org) - see [\[6\]](https://nerdstuff.org/posts/2020/04/25/creating-arm-chroot-in-arch/) for a detailed description of this approach.

Either way, from the chroot it should be possible to run *pacman* and install more packages, compile large libraries etc. Since the executables are for the ARM architecture, the translation to x86 needs to be performed by QEMU.

Install [qemu-user-static](https://archlinux.org/packages/?name=qemu-user-static) on the x86_64 machine/host, and [qemu-user-static-binfmt](https://archlinux.org/packages/?name=qemu-user-static-binfmt) to register the qemu binaries to binfmt service.

[qemu-user-static](https://archlinux.org/packages/?name=qemu-user-static) is used to allow the execution of compiled programs from other architectures. This is similar to what is provided by [qemu-emulators-full](https://archlinux.org/packages/?name=qemu-emulators-full), but the "static" variant is required for chroot. Examples:

```
qemu-arm-static path_to_sdcard/usr/bin/ls
qemu-aarch64-static path_to_sdcard/usr/bin/ls
```

These two lines execute the `ls` command compiled for 32-bit ARM and 64-bit ARM respectively. Note that this will not work without chrooting, because it will look for libraries not present in the host system.

[qemu-user-static-binfmt](https://archlinux.org/packages/?name=qemu-user-static-binfmt) allows automatically prefixing the ARM executable with `qemu-arm-static` or `qemu-aarch64-static`.

Make sure that the ARM executable support is active:

`$ ls /proc/sys/fs/binfmt_misc`
```
qemu-aarch64  qemu-arm	  qemu-cris  qemu-microblaze  qemu-mipsel  qemu-ppc64	    qemu-riscv64  qemu-sh4    qemu-sparc	qemu-sparc64  status
qemu-alpha    qemu-armeb  qemu-m68k  qemu-mips	      qemu-ppc	   qemu-ppc64abi32  qemu-s390x	  qemu-sh4eb  qemu-sparc32plus	register
```

Each executable must be listed.

If it is not active, [restart](../Help/Reading.md#control-of-systemd-units) `systemd-binfmt.service`.

Mount the SD card to `/mnt/sdcard` (the device name may be different).

```
# mount --mkdir /dev/mmcblk0p2 /mnt/sdcard
```

Mount boot partition if needed (again, use the suitable device name):

```
# mount /dev/mmcblk0p1 /mnt/sdcard/boot
```

Finally *chroot* into the SD card root as described in [Change root#Using chroot](../Chroot.md#using-chroot):

```
# chroot /mnt/sdcard /bin/bash
```

Alternatively, you can use *arch-chroot* from [arch-install-scripts](https://archlinux.org/packages/?name=arch-install-scripts), as it will provide an easier way to get network support:

```
# arch-chroot -S /mnt/sdcard
```

You can also use [systemd-nspawn](../Systemd-nspawn.md) to chroot into the ARM environment:

```
# systemd-nspawn -D /mnt/sdcard -M myARMMachine --bind-ro=/etc/resolv.conf
```

`--bind-ro=/etc/resolv.conf` is optional and gives a working network DNS inside the chroot

### sudo in chroot

If you install [sudo](../Sudo.md) in the chroot and receive the following error when trying to use it:

```
sudo: effective uid is not 0, is /usr/bin/sudo on a file system with the 'nosuid' option set or an NFS file system without root privileges?
```

then you may need to modify the binfmt flags, for example for `aarch64`:

```
# cp /usr/lib/binfmt.d/qemu-aarch64-static.conf /etc/binfmt.d/
# vi /etc/binfmt.d/qemu-aarch64-static.conf
```

and add a `C` at the end of this file:

```
:qemu-aarch64:M::\x7fELF\x02\x01\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x02\x00\xb7\x00:\xff\xff\xff\xff\xff\xff\xff\x00\xff\xff\xff\xff\xff\xff\xff\xff\xfe\xff\xff\xff:/usr/bin/qemu-aarch64-static:FPC
```

Then [restart](../Help/Reading.md#control-of-systemd-units) `systemd-binfmt.service` and check that the changes have taken effect (note the `C` on the `flags` line):

`# cat /proc/sys/fs/binfmt_misc/qemu-aarch64`
```
enabled
interpreter /usr/bin/qemu-aarch64-static
flags: POCF
offset 0
magic 7f454c460201010000000000000000000200b700
mask ffffffffffffff00fffffffffffffffffeffffff
```

See the "flags" section of the [kernel binfmt documentation](https://docs.kernel.org/admin-guide/binfmt-misc.html) for more information.

## Not grabbing mouse input

Tablet mode has side effect of not grabbing mouse input in QEMU window:

```
-usb -device usb-tablet
```

It works with several `-vga` backends one of which is virtio.
