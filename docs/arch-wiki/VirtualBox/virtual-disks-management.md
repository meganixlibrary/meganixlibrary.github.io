---
title: "VirtualBox: Virtual disks management"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/VirtualBox#Virtual_disks_management"
license: "GFDL-1.3-or-later"
categories: ["Hypervisors", "Oracle"]
revision: 882201
updated: "2026-07-23"
part_of: "VirtualBox.md"
---

# VirtualBox: Virtual disks management

See also [#Import/export VirtualBox virtual machines from/to other hypervisors](tips-and-tricks.md#importexport-virtualbox-virtual-machines-fromto-other-hypervisors).

## Formats supported by VirtualBox

VirtualBox supports the following virtual disk formats:

- **VDI**: The Virtual Disk Image is the VirtualBox own open container used by default when you create a virtual machine with VirtualBox.
- **VMDK**: The Virtual Machine Disk has been initially developed by VMware for their products. The specification was initially closed source, but has since become an open format which is fully supported by VirtualBox. This format offers the ability to be split into several 2GB files. This feature is especially useful if you want to store the virtual machine on machines which do not support very large files. Other formats, excluding the HDD format from Parallels, do not provide such an equivalent feature.
- **VHD**: The Virtual Hard Disk is the format used by Microsoft in Windows Virtual PC and Hyper-V. If you intend to use any of these Microsoft products, you will have to choose this format.
  > **Tip:** Since Windows 7, this format can be mounted directly without any additional application.

- **VHDX** (read only): This is the eXtended version of the Virtual Hard Disk format developed by Microsoft, which has been released on 2012-09-04 with Hyper-V 3.0 coming with Windows Server 2012. This new version of the disk format does offer enhanced performance (better block alignment), larger blocks size, and journal support which brings power failure resiliency. VirtualBox [should support this format in read only](https://www.virtualbox.org/manual/ch15.html#idp63002176).
- **HDD** (version 2): The HDD format is developed by Parallels Inc and used in their hypervisor solutions like Parallels Desktop for Mac. Newer versions of this format (i.e. 3 and 4) are not supported due to the lack of documentation for this proprietary format.

  > **Note:** There is currently a controversy regarding the support of the version 2 of the format. While the official VirtualBox manual [only reports the second version of the HDD file format as supported](https://www.virtualbox.org/manual/ch05.html#vdidetails), Wikipedia's contributors are [reporting the first version may work too](https://en.wikipedia.org/wiki/Comparison_of_platform_virtual_machines#Image_type_compatibility). Help is welcome if you can perform some tests with the first version of the HDD format.
- **QED**: The QEMU Enhanced Disk format is an old file format for QEMU, another free and open source hypervisor. This format was designed from 2010 in a way to provide a superior alternative to QCOW2 and others. This format features a fully asynchronous I/O path, strong data integrity, backing files, and sparse files. QED format is supported only for compatibility with virtual machines created with old versions of QEMU.
- **QCOW**: The QEMU Copy On Write format is the current format for QEMU. The QCOW format does support zlib-based transparent compression and encryption (the latter is flawed and is not recommended). QCOW is available in two versions: QCOW and QCOW2. QCOW2 tends to supersede the first one. QCOW is [currently fully supported by VirtualBox](https://www.virtualbox.org/manual/ch15.html#idp63002176). QCOW2 comes in two revisions: QCOW2 0.10 and QCOW2 1.1 (which is the default when you create a virtual disk with QEMU). VirtualBox does not support QCOW2.
- **OVF**: The Open Virtualization Format is an open format which has been designed for interoperability and distributions of virtual machines between different hypervisors. VirtualBox supports all revisions of this format via the [VBoxManage import/export feature](https://www.virtualbox.org/manual/ch08.html#idp55423424) but with [known limitations](https://www.virtualbox.org/manual/ch14.html#KnownProblems).
- **RAW**: This is the mode when the virtual disk is exposed directly to the disk without being contained in a specific file format container. VirtualBox supports this feature in several ways: converting RAW disk [to a specific format](https://www.virtualbox.org/manual/ch08.html#idp59139136), or by [cloning a disk to RAW](https://www.virtualbox.org/manual/ch08.html#vboxmanage-clonevdi), or by using directly a VMDK file [which points to a physical disk or a simple file](https://www.virtualbox.org/manual/ch09.html#idp57804112).

## Disk image format conversion

[VBoxManage clonehd](https://www.virtualbox.org/manual/ch08.html#vboxmanage-clonevdi) can be used to convert between VDI, VMDK, VHD and RAW.

```
$ VBoxManage clonehd inputfile outputfile --format outputformat
```

For example to convert VDI to VMDK:

```
$ VBoxManage clonehd source.vdi destination.vmdk --format VMDK
```

### QCOW

VirtualBox does not support [QEMU](../QEMU.md)'s QCOW2 disk image format. To use a QCOW2 disk image with VirtualBox you therefore need to convert it, which you can do with [qemu-img](https://archlinux.org/packages/?name=qemu-img). *qemu-img* can convert QCOW to / from VDI, VMDK, VHDX, RAW and various other formats (which you can see by running `qemu-img --help`).

```
$ qemu-img convert -O output_fmt inputfile outputfile
```

For example to convert QCOW2 to VDI:

```
$ qemu-img convert -O vdi source.qcow2 destination.vdi
```

> **Tip:** The `-p` parameter is used to get the progression of the conversion task.

There are two revisions of QCOW2: 0.10 and 1.1. You can specify the revision to use with `-o compat=revision`.

## Mount virtual disks

### VDI

Mounting VDI images only works with fixed size images (a.k.a. static images); dynamic (dynamically size allocating) images are not easily mountable.

The offset of the partition (within the VDI) is needed, then add the value of `offData` to `32256` (e.g. 69632 + 32256 = 101888):

```
$ VBoxManage internalcommands dumphdinfo storage.vdi | grep "offData"
```

The storage can now be mounted with:

```
# mount -t ext4 -o rw,noatime,noexec,loop,offset=101888 storage.vdi /mntpoint/
```

For VDI disks with more partitions you can also use `losetup`:

```
# losetup -o $offData -Pf
```

After this you should find the partitions under `/dev/loop*` (e.g. `/dev/loop0p1`). Then you can mount them as usual (e.g. `mount mount /dev/loop0p1 /mnt/`).

You can also use [mount.vdi](https://github.com/pld-linux/VirtualBox/blob/master/mount.vdi) script that, which you can use as (install script itself to `/usr/bin/`):

```
# mount -t vdi -o fstype=ext4,rw,noatime,noexec vdi_file_location /mnt/
```

Alternately you can use the nbd kernel module and *qemu-nbd* from [qemu-img](https://archlinux.org/packages/?name=qemu-img)[\[2\]](https://bethesignal.org/blog/2011/01/05/how-to-mount-virtualbox-vdi-image/):

```
# modprobe nbd max_part=16
# qemu-nbd -c /dev/nbd0 storage.vdi
# mount /dev/nbd0p1 /mnt/dir/
```

And then to unmount:

```
# umount /mnt/dir/
# qemu-nbd -d /dev/nbd0
```

If the partition nodes are not propagated try using `partprobe /dev/nbd0`; otherwise, a VDI partition can be mapped directly to a node by: `qemu-nbd -P 1 -c /dev/nbd0 storage.vdi`.

### VHD

Like VDI, VHD images can be mounted with [QEMU](../QEMU.md)'s nbd module:

```
# modprobe nbd
# qemu-nbd -c /dev/nbd0 storage.vhd
# mount /dev/nbd0p1 /mnt
```

To unmount:

```
# umount /mnt
# qemu-nbd -d /dev/nbd0
```

## Compact virtual disks

Compacting virtual disks only works with *.vdi* files and basically consists of the following steps.

Boot your virtual machine and remove all bloat manually or by using cleaning tools like [bleachbit](https://archlinux.org/packages/?name=bleachbit) which is [available for Windows systems too](https://www.bleachbit.org/download/windows).

Wiping free space with zeroes can be achieved with several tools:

- If you were previously using Bleachbit, check the checkbox *System > Free disk space* in the GUI, or use `bleachbit -c system.free_disk_space` in CLI;
- On UNIX-based systems, by using `cat`:
  ```
  # cat /dev/zero >/path/to/fillfile || rm /path/to/fillfile
  ```

  When `fillfile` reaches the limit of the partition, you will get a message like `No space left on device`. This means that all of the user-space and non-reserved blocks of the partition will be filled with zeros. Since cat reports this as error, `|| rm /path/to/fillfile` will remove the file afterward, freeing the space again.

  Using this command as root is important to make sure all free blocks have been overwritten. Indeed, by default, when using partitions with ext filesystem, a specified percentage of filesystem blocks is reserved for the super-user (see the `-m` argument in the `mkfs.ext4` man pages or use `tune2fs -l` to see how much space is reserved for root applications).

- On Windows, there are two tools available:
  - `sdelete` from the [Sysinternals Suite](https://technet.microsoft.com/en-us/sysinternals/bb842062.aspx), type `sdelete -s -z c:`, where you need to reexecute the command for each drive you have in your virtual machine;
  - or, if you love scripts, there is a [PowerShell solution](http://blog.whatsupduck.net/2012/03/powershell-alternative-to-sdelete.html), but which still needs to be repeated for all drives.
  ```
  PS> ./Write-ZeroesToFreeSpace.ps1 -Root c:\ -PercentFree 0
  ```

  > **Note:** This script must be run in a PowerShell environment with administrator privileges. By default, scripts cannot be run, ensure the execution policy is at least on `RemoteSigned` and not on `Restricted`. This can be checked with `Get-ExecutionPolicy` and the required policy can be set with `Set-ExecutionPolicy RemoteSigned`.

Once the free disk space have been wiped, shut down your virtual machine.

The next time you boot your virtual machine, it is recommended to do a filesystem check.

- On UNIX-based systems, you can use `fsck` manually;
  - On GNU/Linux systems, and thus on Arch Linux, you can force a disk check at boot [thanks to a kernel boot parameter](../Fsck.md#forcing-the-check);
- On Windows systems, you can use:
  - either `chkdsk c: /F` where `c:` needs to be replaced by each disk you need to scan and fix errors;
  - or `FsckDskAll` [from here](https://archive.org/details/ChkDskAll) which is basically the same software as `chkdsk`, but without the need to repeat the command for all drives;

Now, remove the zeros from the *.vdi* file with [VBoxManage modifyhd](https://www.virtualbox.org/manual/ch08.html#vboxmanage-modifyvdi):

```
$ VBoxManage modifyhd your_disk.vdi --compact
```

> **Note:**
> - If your virtual machine has snapshots, you need to apply the above command on each *.vdi* file you have.
> - This concept of writing zeroes and compacting/reclaiming/cleanup space only works if there is no encryption on the virtual disk.
>   - On Windows you can check whether BitLocker is enabled using the `manage-bde -status` command and disable it with `manage-bde -off c:`, where `c:` refers to the encrypted drive. After that, repeat the steps mentioned above.

### TRIM

VirtualBox offers simulation of TRIM in VDI files via an experimental "discard" attachment option. This option is undocumented and can be accessed by [commandline or .vbox file editing](https://superuser.com/a/728469/). When enabled, TRIM commands from the guest operating system causes the corresponding part of the VDI file to be compacted away.

> **Warning:** Using this option without Host I/O Cache is known to cause lockups.

## Increase virtual disks

### General procedure

If you are running out of space due to the small hard drive size you selected when you created your virtual machine, the solution adviced by the VirtualBox manual is to use [VBoxManage modifyhd](https://www.virtualbox.org/manual/ch08.html#vboxmanage-modifyvdi). However this command only works for VDI and VHD disks and only for the dynamically allocated variants. If you want to resize a fixed size virtual disk disk too, read on this trick which works either for a Windows or UNIX-like virtual machine.

First, create a new virtual disk next to the one you want to increase:

```
$ VBoxManage createmedium disk -filename new.vdi --size 10000
```

where size is in MiB, in this example 10000MiB ~= 10GiB, and *new.vdi* is name of new hard drive to be created.

> **Note:** By default, this command uses the *Standard* (corresponding to dynamic allocated) file format variant and thus will not use the same file format variant as your source virtual disk. If your `old.vdi` has a fixed size and you want to keep this variant, add the parameter `--variant Fixed`.

Next, the old virtual disk needs to be cloned to the new one which this may take some time:

```
$ VBoxManage clonemedium disk old.vdi new.vdi --existing
```

Detach the old hard drive and attach new one, replace all mandatory italic arguments by your own:

```
$ VBoxManage storageattach virtual_machine_name --storagectl SATA --port 0 --medium none
$ VBoxManage storageattach virtual_machine_name --storagectl SATA --port 0 --medium new.vdi --type hdd
```

To get the storage controller name and the port number, you can use the command `VBoxManage showvminfo virtual_machine_name`. Among the output you will get such a result (what you are looking for is in italic):

```
[...]
Storage Controller Name (0):            IDE
Storage Controller Type (0):            PIIX4
Storage Controller Instance Number (0): 0
Storage Controller Max Port Count (0):  2
Storage Controller Port Count (0):      2
Storage Controller Bootable (0):        on
Storage Controller Name (1):            SATA
Storage Controller Type (1):            IntelAhci
Storage Controller Instance Number (1): 0
Storage Controller Max Port Count (1):  30
Storage Controller Port Count (1):      1
Storage Controller Bootable (1):        on
IDE (1, 0): Empty
SATA (0, 0): /home/wget/IT/Virtual_machines/GNU_Linux_distributions/ArchLinux_x64_EFI/Snapshots/{6bb17af7-e8a2-4bbf-baac-fbba05ebd704}.vdi (UUID: 6bb17af7-e8a2-4bbf-baac-fbba05ebd704)
[...]
```

Download [GParted live image](https://gparted.org/download.php) and mount it as a virtual CD/DVD disk file, boot your virtual machine, increase/move your partitions, umount GParted live and reboot.

> **Note:** On GPT disks, increasing the size of the disk will result in the backup GPT header not being at the end of the device. GParted will ask to fix this, click on *Fix* both times. On MBR disks, you do not have such a problem as this partition table as no trailer at the end of the disk.

Finally, unregister the virtual disk from VirtualBox and remove the file:

```
$ VBoxManage closemedium disk old.vdi
$ rm old.vdi
```

### Increasing the size of VDI disks

If your disk is a VDI one, run:

```
$ VBoxManage modifymedium disk your_virtual_disk.vdi --resize the_new_size
```

Then jump back to the Gparted step, to increase the size of the partition on the virtual disk.

## Replace a virtual disk manually from the .vbox file

If you think that editing a simple *XML* file is more convenient than playing with the GUI or with `VBoxManage` and you want to replace (or add) a virtual disk to your virtual machine, in the *.vbox* configuration file corresponding to your virtual machine, simply replace the GUID, the file location and the format to your needs:

`ArchLinux_vm.vbox`
```
<HardDisk uuid="{670157e5-8bd4-4f7b-8b96-9ee412a712b5}" location="ArchLinux_vm.vdi" format="VDI" type="Normal"/>
```

then in the `<AttachedDevice>` sub-tag of `<StorageController>`, replace the GUID by the new one.

`ArchLinux_vm.vbox`
```
<AttachedDevice type="HardDisk" port="0" device="0">
  <Image uuid="{670157e5-8bd4-4f7b-8b96-9ee412a712b5}"/>
</AttachedDevice>
```

> **Note:** If you do not know the GUID of the drive you want to add, you can use the `VBoxManage showhdinfo file`. If you previously used `VBoxManage clonehd` to copy/convert your virtual disk, this command should have outputted the GUID just after the copy/conversion completed. Using a random GUID does not work, as each [UUID is stored inside each disk image](https://www.virtualbox.org/manual/ch05.html#cloningvdis).

### Transfer between Linux host and other operating system

The information about path to harddisks and the snapshots is stored between `<HardDisks> .... </HardDisks>` tags in the file with the *.vbox* extension. You can edit them manually or use this script where you will need change only the path or use defaults, assumed that *.vbox* is in the same directory with a virtual harddisk and the snapshots folder. It will print out new configuration to stdout.

```
#!/bin/sh
NewPath="${PWD}/"
Snapshots="Snapshots/"
Filename="$1"

 awk -v SetPath="$NewPath" -v SnapPath="$Snapshots" '{if(index($0,"<HardDisk uuid=") != 0){A=$3;split(A,B,"=");
L=B[2];
 gsub(/\"/,"",L);
  sub(/^.*\//,"",L);
  sub(/^.*\\/,"",L);
 if(index($3,"{") != 0){SnapS=SnapPath}else{SnapS=""};
  print $1" "$2" location="\"SetPath SnapS L"\" "$4" "$5}
else print $0}' "$Filename"
```

> **Note:**
> - If you will prepare virtual machine for use in Windows host then in the path name end you should use backslash `\` instead of `/`.
> - The script detects snapshots by looking for `{` in the file name.
> - To make it run on a new host you will need to add it first to the register by clicking on *Machine > Add...* or use hotkeys `Ctrl+a` and then browse to *.vbox* file that contains configuration or use command line `VBoxManage registervm filename.vbox`

## Clone a virtual disk and assigning a new UUID to it

UUIDs are widely used by VirtualBox. Each virtual machines and each virtual disk of a virtual machine must have a different UUID. When you launch a virtual machine in VirtualBox, VirtualBox will keep track of all UUIDs of your virtual machine instance. See the [VBoxManage list](https://www.virtualbox.org/manual/ch08.html#vboxmanage-list) to list the items registered with VirtualBox.

If you cloned a virtual disk manually by copying the virtual disk file, you will need to assign a new UUID to the cloned virtual drive if you want to use the disk in the same virtual machine or even in another (if that one has already been opened, and thus registered, with VirtualBox).

You can use this command to assign a new UUID to a virtual disk:

```
$ VBoxManage internalcommands sethduuid /path/to/disk.vdi
```

> **Tip:** To avoid copying the virtual disk and assigning a new UUID to your file manually you can use [VBoxManage clonehd](https://www.virtualbox.org/manual/ch08.html#vboxmanage-clonevdi).

> **Note:** The commands above support all [virtual disk formats supported by VirtualBox](virtual-disks-management.md#formats-supported-by-virtualbox).
