---
title: "libvirt: Sharing data between host and guest"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Libvirt#Sharing_data_between_host_and_guest"
license: "GFDL-1.3-or-later"
aliases: ["Libvirtd"]
categories: ["Virtualization"]
revision: 887425
updated: "2026-10-09"
part_of: "Libvirt.md"
---

# libvirt: Sharing data between host and guest

## Virtio-FS

[Sharing files with Virtio-FS](https://libvirt.org/kbase/virtiofs.html) lists an overview of the supported options to enable filesharing with the guest.

### Set up the memory backend

Memory backends must be allocated before using virtiofs. memfd and file-backed memory backends can be used in system sessions and unprivileged QEMU/KVM user sessions. Hugepages only supports system sessions.

#### memfd

To use memfd memory backend, you need to add the following domain XML elements:

`# virsh edit name_of_virtual_machine`
```
<domain>
  ...
  <memoryBacking>
    <source type='memfd'/>
    <access mode='shared'/>
  </memoryBacking>
  ...
</domain>
```

#### file-backed

Add the following domain XML elements:

`# virsh edit name_of_virtual_machine`
```
<domain>
  ...
  <memoryBacking>
    <access mode='shared'/>
  </memoryBacking>
  ...
</domain>
```

You can configure where the backing file is stored with the `memory_backing_dir` option in `/etc/libvirt/qemu.conf` or, if you are running a user session, in `$XDG_CONFIG_HOME/libvirt/qemu.conf`:

```
memory_backing_dir = "/dev/shm/"
```

#### hugepage

> **Note:** hugepage is not supported in QEMU/KVM user sessions.

First you need to [enable hugepages](../KVM.md#enabling-huge-pages) which are used by the virtual machine:

`/etc/sysctl.d/40-hugepage.conf`
```
vm.nr_hugepages = nr_hugepages
```

To determine the number of hugepages needed check the size of the hugepages:

```
$ grep Hugepagesize /proc/meminfo
```

The number of hugepages is *memory size of virtual machine / Hugepagesize*. Add to this value some additional pages. You have to reboot after this step, so that the hugepages are allocated.

Now you have to prepare the configuration of the virtual machine:

`# virsh edit name_of_virtual_machine`
```
<domain>
  ...
  <memoryBacking>
    <hugepages/>
  </memoryBacking>
  ...
  <cpu ...>
    <numa>
      <cell memory='memory size of virtual machine' unit='KiB' memAccess='shared'/>
    </numa>
  </cpu>
  ...
</domain>
```

It is necessary to add the NUMA definition so that the memory access can be declared as shared. id and cpus values for NUMA will be inserted by virsh.

### Configure filesystem passthrough

Add the following domain XML elements:

`# virsh edit name_of_virtual_machine`
```
<domain>
...
  <devices>
    ...
    <filesystem type='mount' accessmode='passthrough'>
      <driver type='virtiofs'/>
      <source dir='path/to/folder/on/host'/>
      <target dir='mount_tag'/>
    </filesystem>
    ...
  </devices>
</domain>
```

Replace `path/to/folder/on/host` with the directory you want to share, and *mount_tag* with an arbitrary string that will be used to identify the shared file system in the guest.

It should now be possible to mount the folder in the shared machine:

```
# mount -t virtiofs mount_tag /mnt/mount/path
```

Add the following [fstab](../Fstab.md) entry to mount the folder automatically at boot:

`/etc/fstab`
```
...
mount_tag /mnt/mount/path virtiofs rw,noatime 0 0
```

### Mapping user/group IDs in unprivileged mode

By default, the root user (id 0) in the guest is mapped to the current user on the host. Other IDs are mapped to the subordinate user IDs specified in [subuid(5)](https://man.archlinux.org/man/subuid.5) and [subgid(5)](https://man.archlinux.org/man/subgid.5).

You can also configure this mapping manually using idmap tag:

`# virsh edit name_of_virtual_machine`
```
<domain>
...
  <devices>
    ...
    <filesystem type='mount' accessmode='passthrough'>
      <idmap>
        <uid start="2000" target="1000" count="1"/>
        <gid start="2000" target="1000" count="1"/>
      </idmap>
    </filesystem>
    ...
  </devices>
</domain>
```

## 9p

File system directories can be shared using the [9P protocol](https://en.wikipedia.org/wiki/9P_%28protocol%29). Details are available in [QEMU's documentation of 9psetup](https://wiki.qemu.org/Documentation/9psetup).

Configure the virtual machine as follows:

```
<domain>
...
  <devices>
    ...
    <filesystem type="mount" accessmode="mapped">
      <source dir="/path/on/host"/>
      <target dir="mount_tag"/>
    </filesystem>
  </devices>
</domain>
```

Boot the guest and [mount](../File_systems.md#mount-a-file-system) the shared directory from it using:

```
# mount -t 9p -o trans=virtio,version=9p2000.L mount_tag /path/to/mount_point/on/guest
```

See <https://docs.kernel.org/filesystems/9p.html> for more mount options.

To mount it at boot, add it to the guest's [fstab](../Fstab.md):

`/etc/fstab`
```
...
mount_tag	/path/to/mount_point/on/guest	9p	trans=virtio,version=9p2000.L	0 0
```

The module for the 9p transport (i.e. `9pnet_virtio` for `trans=virtio`) will not be automatically loaded, so mounting the file system from `/etc/fstab` will fail and you will encounter an error like `9pnet: Could not find request transport: virtio`. The solution is to [preload the module during boot](../Kernel_module.md#automatic-module-loading):

`/etc/modules-load.d/9pnet_virtio.conf`
```
9pnet_virtio
```

## Samba / SMB

An other easy way to share data between guest and host is to use the smb protocol. While performance and latency may not be as good as in the other described ways, its sufficient for simple tasks like transfering simple files like images or documents from and to the guest.

The smb server can be set up directly on either the host, or the guest, for example using [Samba](../Samba.md#server), eliminating the need for a dedicated file server. Windows guests have the ability to create smb shares included right after installation ([Microsoft Supportpage](https://support.microsoft.com/en-us/windows/file-sharing-over-a-network-in-windows-10-b58704b2-f53a-4b82-7bc1-80f9994725bf)).

One possible way to access the share under linux (either from the host, or from the guest, depending, where you have installed your server) is to create an entry in your fstab. The [samba](https://archlinux.org/packages/?name=samba) package is required.

`/etc/fstab`
```
#Accessing a samba share on my vm from the host
//my_vm/my_share /home/archuser/my_vm cifs _netdev,noauto,nofail,user,credentials=/home/archuser/.config/my_vm.key,gid=1000,uid=984 0 0
```

`_netdev,noauto,nofail` ensures that the share is only mounted when needed without causing issues if the virtual machine is not booted. `user,credentials=/home/user/.config/my_vm.key,gid=1000,uid=984` gives you the ability to mount the share on the fly while first accessing it, [without needing a password](../Samba.md#storing-share-passwords).
