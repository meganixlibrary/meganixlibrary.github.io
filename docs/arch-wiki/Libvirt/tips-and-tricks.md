---
title: "libvirt: Tips and tricks"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Libvirt#Tips_and_tricks"
license: "GFDL-1.3-or-later"
aliases: ["Libvirtd"]
categories: ["Virtualization"]
revision: 887425
updated: "2026-10-09"
part_of: "Libvirt.md"
---

# libvirt: Tips and tricks

## Using an entire physical disk device inside the virtual machine

You may have a second drive with a different OS (like Windows) on it and may want to gain the ability to also boot it inside a virtual machine. Since the drive access is raw, the OS will perform quite well inside the virtual machine.

### Windows virtual machine boot prerequisites

Be sure to install the [VirtIO drivers](https://fedorapeople.org/groups/virt/virtio-win/direct-downloads/archive-virtio/) inside the OS on that drive before trying to boot it in the virtual machine. For Win 7 use version [0.1.173-4](https://askubuntu.com/questions/1310440/using-virtio-win-drivers-with-win7-sp1-x64). Some singular drivers from newer VirtIO builds may be used on Win 7 but you will have to install them manually via the Device Manager. For Win 10 and 11 you can use the latest VirtIO build.

Open the ISO that you downloaded and run `virtio-win-guest-tools.exe` to install the drivers on your system. For older versions that do not have this binary, run `virtio-win-gt-x64.msi` instead (or `virtio-win-gt-x86.msi` for 32-bit systems).

#### Set up the windows disk interface drivers

You may get a `0x0000007B` bluescreen when trying to boot the virtual machine. This means Windows can not access the drive during the early boot stage because the disk interface driver it would need for that is not loaded / is set to start manually.

The solution is to [enable these drivers to start at boot](https://superuser.com/a/1032769).

In `HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services`, find the folders `aliide`, `amdide`, `atapi`, `cmdide`, `iastor` (may not exist), `iastorV`, `intelide`, `LSI_SAS`, `msahci`, `pciide` and `viaide`. Inside each of those, set all their `start` values to `0` in order to enable them at boot. If your drive is a PCIe NVMe drive, also enable that driver (should it exist).

If you want to use the VirtIO bus to access the drive instead of the SATA bus, you need to install the block device drivers, i.e. `vioscsi.sys` and `viostor.sys`. These can be installed via [pnputil](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/pnputil), on a cmd/[PowerShell](../PowerShell.md) prompt with admin privileges (assuming the VirtIO ISO you downloaded is mounted at `D:`):

```
> pnputil.exe -a -i D:\vioscsi\w11\amd64\*.inf
> pnputil.exe -a -i D:\viostor\w11\amd64\*.inf
```

Alternatively, they can be installed with the [Device Manager](https://en.wikipedia.org/wiki/Device_Manager), with [Driver Store Explorer](https://github.com/lostindark/DriverStoreExplorer) or with [dism](https://learn.microsoft.com/en-us/windows-hardware/manufacture/desktop/what-is-dism) while booted from an installation ISO (assuming your physical windows installation is mapped at `C:` and the virtio-win ISO at `E:`):

```
> dism /Add-Driver /Image:C:\ /Recurse /Driver:E:\viostor\w11\amd64
> dism /Add-Driver /Image:C:\ /Recurse /Driver:E:\vioscsi\w11\amd64
```

### Find the unique path of your drive

Run `ls /dev/disk/by-id/`. From the output, pick out the ID of the drive you want to insert into the virtual machine, for example `ata-TS512GMTS930L_C199211383`. Now add that ID to `/dev/disk/by-id/` so you get `/dev/disk/by-id/ata-TS512GMTS930L_C199211383`. That is the unique path to that drive.

Do not choose an ID that represents a partition on the drive, it must be the one representing the full drive. Here is another example, with the desired drive being `nvme-PM9A1_NVMe_Samsung_1024GB__S6H2NF0WC50542`:

`$ ls -l /dev/disk/by-id/`
```
...

# This is the correct ID to choose
nvme-PM9A1_NVMe_Samsung_1024GB__S6H2NF0WC50542

# The others shown below must not be chosen, 
# as they represent only a single partition
nvme-PM9A1_NVMe_Samsung_1024GB__S6H2NF0WC50542-part1
nvme-PM9A1_NVMe_Samsung_1024GB__S6H2NF0WC50542-part2
nvme-PM9A1_NVMe_Samsung_1024GB__S6H2NF0WC50542-part3
nvme-PM9A1_NVMe_Samsung_1024GB__S6H2NF0WC50542-part4
...
```

In the example above, the full path used would be `/dev/disk/by-id/nvme-PM9A1_NVMe_Samsung_1024GB__S6H2NF0WC50542`.

### Add the drive in QEMU CLI

In QEMU CLI that would probably be `-drive file=/dev/disk/by-id/ata-TS512GMTS930L_C199211383,format=raw,media=disk`. Just modify `file=` to be the unique path of your drive.

### Add the drive in libvirt

In libvirt XML that translates to

`$ virsh edit vmname`
```
...
    <disk type="block" device="disk">
      <driver name="qemu" type="raw" cache="none" io="native"/>
      <source dev="/dev/disk/by-id/ata-TS512GMTS930L_C199211383"/>
      <target dev="sda" bus="sata"/>
      <address type="drive" controller="0" bus="0" target="0" unit="0"/>
    </disk>
...
```

Just modify `source dev` to be the unique path of your drive.

### Add the drive in virt-manager

When creating a virtual machine, select *Import existing drive* and just paste that unique path. If you already have the virtual machine, click on *Add hardware > Storage > Select or create custom storage >* paste the unique path.

## Python connectivity code

The [libvirt-python](https://archlinux.org/packages/?name=libvirt-python) package provides a Python API in `/usr/lib/python3.x/site-packages/libvirt.py`.

General examples are given in `/usr/share/doc/libvirt-python-your_libvirt_version/examples/`

Unofficial example using [qemu-desktop](https://archlinux.org/packages/?name=qemu-desktop) and [openssh](https://archlinux.org/packages/?name=openssh):

```
#! /usr/bin/env python3
import socket
import sys
import libvirt

conn = libvirt.open("qemu+ssh://xxx/system")
print("Trying to find node on xxx")
domains = conn.listDomainsID()
for domainID in domains:
    domConnect = conn.lookupByID(domainID)
    if domConnect.name() == 'xxx-node':
        print("Found shared node on xxx with ID {}".format(domainID))
        domServ = domConnect
        break
```

## Advanced Format 4K native disk

To turn a disk into an [Advanced Format](../Advanced_Format.md) 4Kn disk, both its physical and logical sector size needs to be set to 4 KiB. For virtio-blk and virtio-scsi this can be done by setting the `logical_block_size` and `physical_block_size` options with the [\<blockio> element](https://libvirt.org/formatdomain.html#hard-drives-floppy-disks-cdroms). For example:

`# virsh edit name_of_virtual_machine`
```
<domain>
  ...
  <devices>
    ...
    <disk type='file' device='disk'>
      ..
      <blockio logical_block_size='4096' physical_block_size='4096'/>
    </disk>
    ...
  </devices>
</domain>
```

## Nested virtualization

libvirt can provide nested virtualization to its domains when running QEMU/KVM. In order to do this, KVM must be configured appropriately, see [KVM#Nested virtualization](../KVM.md#nested-virtualization).

The only change to be made in the libvirt configuration is to set the CPU model of the domain to either `host-model` or `host-passthrough`.

## Commanding QEMU

Libvirt is capable of passing on QEMU command line arguments to the underlying QEMU instance running the virtual machine. This functionality is highly useful when libvirt does not provide [QEMU features](../QEMU.md) (yet). For examples, see the entire [Intel GVT-g](../Intel_GVT-g.md) article.

### Modify virtual machine XML schema for QEMU

This serves to enable QEMU-specific elements. Change

`$ virsh edit vmname`
```
<domain type='kvm'>
```

to

`$ virsh edit vmname`
```
<domain xmlns:qemu='http://libvirt.org/schemas/domain/qemu/1.0' type='kvm'>
```

### QEMU command line arguments

In libvirt, QEMU command line arguments separated by whitespaces need to be provided separately.

The correct location to insert them is at the end of the `<domain>` element, i. e. right above the closing `</domain>` tag.

```
-display gtk,gl=es,zoom-to-fit=off
```

Becomes

`$ virsh edit vmname`
```
...
  </devices>
  <qemu:commandline>
    <qemu:arg value="-display"/>
    <qemu:arg value="gtk,gl=es,zoom-to-fit=off"/>
  </qemu:commandline>
</domain>
```
