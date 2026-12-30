---
title: "QEMU: Using virtio drivers"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/QEMU#Using_virtio_drivers"
license: "GFDL-1.3-or-later"
categories: ["Emulation", "Hypervisors"]
revision: 887944
updated: "2026-10-15"
part_of: "QEMU.md"
---

# QEMU: Using virtio drivers

QEMU offers guests the ability to use paravirtualized block and network devices using the [virtio](https://wiki.libvirt.org/page/Virtio) drivers, which provide better performance and lower overhead.

- A virtio block device requires the option `-drive` for passing a disk image, with parameter `if=virtio`:

```
$ qemu-system-x86_64 -drive file=disk_image,if=virtio
```

- Almost the same goes for the network:

```
$ qemu-system-x86_64 -nic user,model=virtio-net-pci
```

> **Note:** This will only work if the guest machine has drivers for virtio devices. Linux does, and the required drivers are included in Arch Linux, but there is no guarantee that virtio devices will work with other operating systems.

## Preparing an Arch Linux guest

To use virtio devices after an Arch Linux guest has been installed, the following modules must be loaded in the guest: `virtio`, `virtio_pci`, `virtio_blk`, `virtio_net`, and `virtio_ring`. For 32-bit guests, the specific "virtio" module is not necessary.

If you want to boot from a virtio disk, the initial ramdisk must contain the necessary modules. By default, this is handled by [mkinitcpio](../Mkinitcpio.md)'s `autodetect` hook. Otherwise use the `MODULES` array in `/etc/mkinitcpio.conf` to include the necessary modules and rebuild the initial ramdisk.

`/etc/mkinitcpio.conf`
```
MODULES=(virtio virtio_blk virtio_pci virtio_net)
```

Virtio disks are recognized with the prefix `v` (e.g. `vda`, `vdb`, etc.); therefore, changes must be made in at least `/etc/fstab` and the boot loader configuration file when booting from a virtio disk.

> **Tip:** When referencing disks by [UUID](../Persistent_block_device_naming.md#by-uuid) in both `/etc/fstab` and boot loader, nothing has to be done.

Further information on paravirtualization with KVM can be found [here](https://www.linux-kvm.org/page/Boot_from_virtio_block_device).

You might also want to install [qemu-guest-agent](https://archlinux.org/packages/?name=qemu-guest-agent) to implement support for QMP commands that will enhance the hypervisor management capabilities.

### Memory ballooning

In order to allow the guest's memory foot print to shrink as seen from the host, it needs to report to the host which pages are not needed anymore by the guest. The kernel has an API for that called [Free Page Reporting](https://docs.kernel.org/mm/free_page_reporting.html) and since it is built-in, it is as easy as starting QEMU like this:

```
$ qemu-system-x86_64 ... -device virtio-balloon,free-page-reporting=on
```

After this, you should see the guest memory increasing and then shrinking again after running workloads in it.

However, while this parameter will indeed take care of shrinking the guest's memory usage from the host's perspective when pages are freed, it will not be able to automatically make use of memory that the guest is using for cache. This is an important consideration as a guest is likely to eventually use its entire unused memory for caching, making `free-page-reporting=on` useless. Read the next section to mitigate this problem.

### Using virtio pmem to bypass the guest's page cache

You might want to rely on the host's page cache instead of the guest's in order to allow for more efficient memory usage. Coupled with [KSM](tips-and-tricks.md#enabling-ksm), this allows you to make your virtual machines quite memory efficient, duplicating only few pages.

One way to achieve this is to use a [file-mapped virtio pmem device](https://www.qemu.org/docs/master/system/devices/virtio/virtio-pmem.html). Add this config to your QEMU:

```
-object memory-backend-file,id=mem1,share,mem-path=./virtio_pmem.img,size=32G
-device virtio-pmem-pci,memdev=mem1,id=nv1
-m 64G,maxmem=96G
```

whereby `virtio_pmem.img` is a local file on the host that will serve as our memory backend in side the guest. The `-m` part is important here: Set the `maxmem` parameter so that it is `regular memory + memory-backend-file size`. In this case: `64G + 32G = 96G`.

Start the guest with those options. Inside the guest, you will find a new device at `/dev/pmem0` which we will need to format with a [DAX-compatible filesystem](https://docs.kernel.org/filesystems/dax.html) such as ext4 (btrfs is not supported):

```
# mkfs.ext4 /dev/pmem0
mount /dev/pmem0 /mnt -o dax=always
```

Any files you write into `/mnt` will then bypass the guest's page cache.

It's also possible to have the whole root filesystem DAX-enabled in this way.

## Preparing a Windows guest

### Virtio drivers for Windows

Windows does not come with the virtio drivers. The latest and stable versions of the drivers are regularly built by Fedora, details on downloading the drivers are given on [virtio-win on GitHub](https://github.com/virtio-win/virtio-win-pkg-scripts/blob/master/README.md). In the following sections we will mostly use the stable ISO file provided here: [virtio-win.iso](https://fedorapeople.org/groups/virt/virtio-win/direct-downloads/stable-virtio/virtio-win.iso). Alternatively, use [virtio-win](https://aur.archlinux.org/packages/virtio-win/) (AUR).

### Block device drivers

#### New Install of Windows

The drivers need to be loaded during installation, the procedure is to load the ISO image with the virtio drivers in a cdrom device along with the primary disk device and the Windows ISO install media:

```
$ qemu-system-x86_64 ... \
-drive file=disk_image,index=0,media=disk,if=virtio \
-drive file=windows.iso,index=2,media=cdrom \
-drive file=virtio-win.iso,index=3,media=cdrom \
...
```

During the installation, at some stage, the Windows installer will ask "Where do you want to install Windows?", it will give a warning that no disks are found. Follow the example instructions below (based on Windows Server 2012 R2 with Update).

- Select the option *Load Drivers*.
- Uncheck the box for *Hide drivers that are not compatible with this computer's hardware*.
- Click the browse button and open the CDROM for the virtio iso, usually named "virtio-win-XX".
- Now browse to `E:\viostor\[your-os]\amd64`, select it, and confirm.

You should now see your virtio disk(s) listed here, ready to be selected, formatted and installed to.

#### Change existing Windows virtual machine to use virtio

Modifying an existing Windows guest for booting from virtio disk requires that the virtio driver is loaded by the guest at boot time. We will therefore need to teach Windows to load the virtio driver at boot time before being able to boot a disk image in virtio mode.

To achieve that, first create a new disk image that will be attached in virtio mode and trigger the search for the driver:

```
$ qemu-img create -f qcow2 dummy.qcow2 1G
```

Run the original Windows guest with the boot disk still in IDE mode, the fake disk in virtio mode and the driver ISO image.

```
$ qemu-system-x86_64 -m 4G -drive file=disk_image,if=ide -drive file=dummy.qcow2,if=virtio -cdrom virtio-win.iso
```

Windows will detect the fake disk and look for a suitable driver. If it fails, go to *Device Manager*, locate the SCSI drive with an exclamation mark icon (should be open), click *Update driver* and select the virtual CD-ROM. Do not navigate to the driver folder within the CD-ROM, simply select the CD-ROM drive and Windows will find the appropriate driver automatically (tested for Windows 7 SP1).

Request Windows to boot in safe mode next time it starts up. This can be done using the *msconfig.exe* tool in Windows. In safe mode all the drivers will be loaded at boot time including the new virtio driver. Once Windows knows that the virtio driver is required at boot it will memorize it for future boot.

Once instructed to boot in safe mode, you can turn off the virtual machine and launch it again, now with the boot disk attached in virtio mode:

```
$ qemu-system-x86_64 -m 4G -drive file=disk_image,if=virtio
```

You should boot in safe mode with virtio driver loaded, you can now return to *msconfig.exe* disable safe mode boot and restart Windows.

> **Note:** If you encounter the blue screen of death using the `if=virtio` parameter, it probably means the virtio disk driver is not installed or not loaded at boot time, reboot in safe mode and check your driver configuration.

### Network drivers

Using virtio network drivers is a bit easier, simply add the `-nic` argument.

```
$ qemu-system-x86_64 -m 4G -drive file=windows_disk_image,if=virtio -nic user,model=virtio-net-pci -cdrom virtio-win.iso
```

Windows will detect the network adapter and try to find a driver for it. If it fails, go to the *Device Manager*, locate the network adapter with an exclamation mark icon (should be open), click *Update driver* and select the virtual CD-ROM. Do not forget to select the checkbox which says to search for directories recursively.

### Balloon driver

If you want to track your guest memory state (for example via `virsh` command `dommemstat`) or change guest's memory size in runtime (you still will not be able to change memory size, but can limit memory usage via inflating balloon driver) you will need to install guest balloon driver.

For this you will need to go to *Device Manager*, locate *PCI standard RAM Controller* in *System devices* (or unrecognized PCI controller from *Other devices*) and choose *Update driver*. In opened window you will need to choose *Browse my computer...* and select the CD-ROM (and do not forget the *Include subdirectories* checkbox). Reboot after installation. This will install the driver and you will be able to inflate the balloon (for example via hmp command `balloon memory_size`, which will cause balloon to take as much memory as possible in order to shrink the guest's available memory size to *memory_size*). However, you still will not be able to track guest memory state. In order to do this you will need to install *Balloon* service properly. For that open command line as administrator, go to the CD-ROM, *Balloon* directory and deeper, depending on your system and architecture. Once you are in *amd64* (*x86*) directory, run `blnsrv.exe -i` which will do the installation. After that `virsh` command `dommemstat` should be outputting all supported values.

### Using a virtiofsd share

Before you progress in this section, make sure you followed the section about [setting up host file sharing with virtiofsd](communication-between-host-and-guest.md#host-file-sharing-with-virtiofsd) first.

First, follow the [upstream instructions](https://virtio-fs.gitlab.io/howto-windows.html). Once configured, Windows will have the `Z:` drive mapped automatically with shared directory content.

Your Windows 11 guest system is properly configured if it has:

- VirtioFSSService windows service,
- WinFsp.Launcher windows service,
- VirtIO FS Device driver under "System devices" in Windows "Device Manager".

If the above installed and `Z:` drive is still not listed, try repairing "Virtio-win-guest-tools" in Windows *Add/Remove programs*.

## Preparing a FreeBSD guest

Install the `emulators/virtio-kmod` port if you are using FreeBSD 8.3 or later up until 10.0-CURRENT where they are included into the kernel. After installation, add the following to your `/boot/loader.conf` file:

```
virtio_load="YES"
virtio_pci_load="YES"
virtio_blk_load="YES"
if_vtnet_load="YES"
virtio_balloon_load="YES"
```

Then modify your `/etc/fstab` by doing the following:

```
# sed -ibak "s/ada/vtbd/g" /etc/fstab
```

And verify that `/etc/fstab` is consistent. If anything goes wrong, just boot into a rescue CD and copy `/etc/fstab.bak` back to `/etc/fstab`.
