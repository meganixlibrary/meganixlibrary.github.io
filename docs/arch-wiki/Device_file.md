---
title: "Device file"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Device_file"
license: "GFDL-1.3-or-later"
aliases: ["Device node"]
categories: ["System administration"]
revision: 884430
updated: "2026-09-06"
---

# Device file

**Related articles**

- [Persistent block device naming](Persistent_block_device_naming.md)

> **This article or section needs expansion.** **Reason:** Explain [loop devices](https://en.wikipedia.org/wiki/Loop_device). (Discuss in [Talk:Device file](https://wiki.archlinux.org/title/Talk:Device_file))

From [Wikipedia](https://en.wikipedia.org/wiki/Device_file):

In Unix-like operating systems, a device file or special file is an interface to a device driver that appears in a file system as if it were an ordinary file.

On Linux, they are in the `/dev` directory, according to the [Filesystem Hierarchy Standard](https://en.wikipedia.org/wiki/Filesystem_Hierarchy_Standard).

On Arch Linux, the device nodes are managed by [udev](Udev.md).

## Block devices

A block device is a special file that provides buffered access to a hardware device. For a detailed description and comparison of virtual file system devices, see [Wikipedia:Device file#Block devices](https://en.wikipedia.org/wiki/Device_file#Block_devices).

### Block device names

The beginning of the device name specifies the kernel's used driver subsystem to operate the block device.

> **Warning:** Kernel name descriptors for block devices are not [persistent](Persistent_block_device_naming.md) and can change each boot, they should not be used in configuration files.

#### SCSI

Storage devices, like hard disks, [SSDs](Solid_state_drive.md) and flash drives, that support the [SCSI command](https://en.wikipedia.org/wiki/SCSI_command) ([SCSI](https://en.wikipedia.org/wiki/SCSI), [SAS](https://en.wikipedia.org/wiki/Serial_Attached_SCSI), [UASP](https://en.wikipedia.org/wiki/USB_Attached_SCSI)), ATA ([PATA](https://en.wikipedia.org/wiki/Parallel_ATA), [SATA](https://en.wikipedia.org/wiki/Serial_ATA)) or [USB mass storage](https://en.wikipedia.org/wiki/USB_mass_storage_device_class) connection are handled by the kernel's SCSI driver subsystem. They all share the same naming scheme.

The name of these devices starts with `sd`. It is then followed by a lowercase letter starting from `a` for the first discovered device (`sda`), `b` for the second discovered device (`sdb`), and so on.

Examples:

- `/dev/sda` - device `a`, the first discovered device.
- `/dev/sde` - device `e`, the fifth discovered device.

#### NVMe

The name of storage devices, like [SSDs](Solid_state_drive.md), that are attached via [NVM Express](Solid_state_drive/NVMe.md) (NVMe) starts with `nvme`. It is then followed by a number starting from `0` for the device controller, `nvme0` for the first discovered NVMe controller, `nvme1` for the second, and so on. Next is the letter "n" and a number starting from `1` expressing the namespace on a controller, i.e. `nvme0n1` for the first discovered namespace on the first discovered controller, `nvme0n2` for the second discovered namespace on the first discovered controller, and so on.

> **Note:** The kernel's assigned namespace number is not guaranteed to match the NVMe namespace ID (NSID).

Examples:

- `/dev/nvme0n1` - device `1` on controller `0`, the first discovered device on the first discovered controller.
- `/dev/nvme2n5` - device `5` on controller `2`, the fifth discovered device on the third discovered controller.

#### MMC

> **This article or section needs expansion.** **Reason:** Mention `/dev/mmcblkXboot{0,1}`[\[1\]](https://docs.kernel.org/driver-api/mmc/mmc-dev-parts.html) and `/dev/mmcblkXrpmb`[\[2\]](https://git.kernel.org/torvalds/c/97548575bef38abd06690a5a6f6816200c7e77f7). (Discuss in [Talk:Partitioning#mmcblk0p{1,2,3,4}, mmcblk0boot{0,1}, mmcblk0rpmb](https://wiki.archlinux.org/title/Talk:Partitioning#mmcblk0p%7B1,2,3,4%7D,_mmcblk0boot%7B0,1%7D,_mmcblk0rpmb))

[SD cards](https://en.wikipedia.org/wiki/SD_card), [MMC cards](https://en.wikipedia.org/wiki/MultiMediaCard) and [eMMC storage devices](https://en.wikipedia.org/wiki/MultiMediaCard#eMMC) are handled by the kernel's `mmc` driver and name of those devices start with `mmcblk`. It is then followed by a number starting from `0` for the device, i.e. `mmcblk0` for first discovered device, `mmcblk1` for second discovered device and so on.

> **Note:** If an SD/MMC card reader uses the USB interface, the block devices will be handled by the [SCSI driver subsystem and follow its naming scheme](Device_file.md#scsi).

Examples:

- `/dev/mmcblk0` - device `0`, the first discovered device.
- `/dev/mmcblk4` - device `4`, the fifth discovered device.

#### SCSI optical disc drive

The name of [optical disc drives](Optical_disc_drive.md) (ODDs) that are attached using one of the interfaces supported by the [SCSI](Device_file.md#scsi) driver subsystem starts with `sr`. The name is then followed by a number starting from `0` for the device, ie. `sr0` for the first discovered device, `sr1` for the second discovered device, and so on.

[Udev](Udev.md) also provides `/dev/cdrom` that is a symbolic link to `/dev/sr0`. The name will always be `cdrom` regardless of the drive's supported disc types or the inserted media.

Examples:

- `/dev/sr0` - optical disc drive `0`, the first discovered optical disc drive.
- `/dev/sr4` - optical disc drive `4`, the fifth discovered optical disc drive.
- `/dev/cdrom` - a symbolic link to `/dev/sr0`.

#### virtio-blk

The names of drives attached to a virtio block device (virtio-blk) interface start with `vd`. It is then followed by a lowercase letter starting from `a` for the first discovered device (`vda`), `b` for the second discovered device (`vdb`), and so on.

> **Note:** Do not confuse virtio-blk with virtio-scsi, which emulates a SCSI controller and thus follows the [SCSI naming convention](Device_file.md#scsi).

Examples:

- `/dev/vda` - device `a`, the first discovered device.
- `/dev/vde` - device `e`, the fifth discovered device.

#### Partition

Partition device names are a combination of the drive's device name and the partition number assigned to them in the partition table, i.e. `/dev/drivepartition`. For drives whose device name ends with a number, the drive name and partition number is separated with the letter "p", i.e. `/dev/driveppartition`.

Examples:

- `/dev/sda1` - partition `1` on `/dev/sda`.
- `/dev/nvme2n5p3` - partition `3` on `/dev/nvme2n5`.
- `/dev/mmcblk3p4` - partition `4` on `/dev/mmcblk3`.
- `/dev/vda1` - partition `1` on `/dev/vda`.
- `/dev/loop0p2` - partition `2` on `/dev/loop0`.

### Utilities

#### lsblk

The [util-linux](https://archlinux.org/packages/?name=util-linux) package provides the [lsblk(8)](https://man.archlinux.org/man/lsblk.8) utility which lists block devices, for example:

`$ lsblk --fs`
```
NAME   FSTYPE   LABEL       UUID                                 MOUNTPOINT
sda
├─sda1 vfat                 C4DA-2C4D                            /boot
├─sda2 swap                 5b1564b2-2e2c-452c-bcfa-d1f572ae99f2 [SWAP]
└─sda3 ext4                 56adc99b-a61e-46af-aab7-a6d07e504652 /
```

In the example above, only one device is available (`sda`), and that device has three partitions (`sda1` to `sda3`), each with a different [file system](File_systems.md).

You can use the `-o`/`--output` option to enable a specific list of output columns:

`# lsblk --output NAME,PTTYPE,PARTLABEL,FSTYPE,FSVER,LABEL,FSSIZE,FSAVAIL,FSUSE%,MOUNTPOINTS`
```
NAME             PTTYPE PARTLABEL       FSTYPE      FSVER LABEL          FSSIZE FSAVAIL FSUSE% MOUNTPOINTS
sda              gpt                                                                           
└─sda1           gpt    cryptdata1      crypto_LUKS 2                                          
  └─data1                               btrfs             data1            7.3T    2.3T    68% /mnt/data
sdb              gpt                                                                           
└─sdb1           gpt    cryptdata2      crypto_LUKS 2                                          
  └─data2                               btrfs             data1                                
sdc              gpt                                                                           
└─sdc1           gpt    cappdata        crypto_LUKS 2                                          
  └─appdata                             ext4        1.0   appdata          3.6T    3.4T     0% /mnt/appdata
sdd              gpt                                                                           
└─sdd1           gpt    cappdata_backup crypto_LUKS 2                                          
  └─appdata_back                        ext4        1.0   appdata_backup                       
nvme1n1          gpt                                                                           
├─nvme1n1p1      gpt    BACKUP_EFI      vfat        FAT32 EFI                4G    3.9G     2% /boot
├─nvme1n1p2      gpt    backup_swap                                                            
├─nvme1n1p3      gpt    csys1           crypto_LUKS 2                                          
│ └─sys1                                btrfs             arch1                                
└─nvme1n1p4      gpt    cext1           crypto_LUKS 2                                          
  └─ext1                                btrfs             ext0fs                               
nvme0n1          gpt                                                                           
├─nvme0n1p1      gpt    EFI             vfat        FAT32 EFI                                  
├─nvme0n1p2      gpt    cswap                                                                  
├─nvme0n1p3      gpt    csys0           crypto_LUKS 2     sys0parent                           
│ └─sys0                                btrfs             arch0             60G   56.2G     3% /
└─nvme0n1p4      gpt    cext0           crypto_LUKS 2                                          
  └─ext0                                btrfs             ext0fs         389.2G  388.1G     0% /home
```

The above is based on the options provided by the `-f`/`--fs` argument with removal of UUID and addition of partition label and disk size, which are useful when identifying multiple disks. See `lsblk --help` for a full list of supported columns.

#### wipefs

> **This article or section needs expansion.** **Reason:** Why would you want to make signatures invisible for libblkid? (Discuss in [Talk:Device file](https://wiki.archlinux.org/title/Talk:Device_file))

*wipefs* can list or erase [file system](File_systems.md), [RAID](RAID.md) or [partition-table](Partitioning.md) signatures (magic strings) from the specified device to make the signatures invisible for [libblkid(3)](https://man.archlinux.org/man/libblkid.3). It does not erase the file systems themselves nor any other data from the device.

See [wipefs(8)](https://man.archlinux.org/man/wipefs.8) for more information.

For example, to erase all signatures from the device `/dev/sdb` and create a signature backup `~/wipefs-sdb-offset.bak` file for each signature:

```
# wipefs --all --backup /dev/sdb
```

## Pseudo-devices

Device nodes that do not have a physical device.

- [/dev/random](Random_number_generation.md), see [random(4)](https://man.archlinux.org/man/random.4)
- [/dev/shm](Tmpfs.md)
- [/dev/null](https://en.wikipedia.org/wiki//dev/null), [/dev/zero](https://en.wikipedia.org/wiki//dev/zero), see [null(4)](https://man.archlinux.org/man/null.4)
- [/dev/full](https://en.wikipedia.org/wiki//dev/full), see [full(4)](https://man.archlinux.org/man/full.4)
- [/dev/ttyX](Linux_console.md#virtual-consoles), where X is a number

## See also

- [Linux allocated devices — The Linux Kernel documentation](https://docs.kernel.org/admin-guide/devices.html)
- [Gentoo:Device file](https://wiki.gentoo.org/wiki/Device_file)
