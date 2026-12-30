---
title: "QEMU: Communication between host and guest"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/QEMU#Communication_between_host_and_guest"
license: "GFDL-1.3-or-later"
categories: ["Emulation", "Hypervisors"]
revision: 887944
updated: "2026-10-15"
part_of: "QEMU.md"
---

# QEMU: Communication between host and guest

## Network

Data can be shared between the host and guest OS using any network protocol that can transfer files, such as [NFS](../NFS.md), [SMB](../Samba.md), [NBD](https://en.wikipedia.org/wiki/Network_block_device), HTTP, [FTP](../Very_Secure_FTP_Daemon.md), or [SSH](../Secure_Shell.md), provided that you have set up the network appropriately and enabled the appropriate services.

The default SLIRP-based user-mode networking allows the guest to access the host OS at the IP address 10.0.2.2. Any servers that you are running on your host OS, such as a SSH server or SMB server, will be accessible at this IP address. So on the guests, you can mount directories exported on the host via [SMB](../Samba.md) or [NFS](../NFS.md), or you can access the host's HTTP server, etc. It will not be possible for the host OS to access servers running on the guest OS, but this can be done with other network configurations (see [#Tap networking with QEMU](networking.md#tap-networking-with-qemu)).

## QEMU's port forwarding

> **Note:** QEMU's port forwarding is IPv4-only. IPv6 port forwarding is not implemented and the last patches were proposed in 2018 [\[3\]](https://lore.kernel.org/qemu-devel/1540512223-21199-1-git-send-email-max7255@yandex-team.ru/T/#u). If you need full IPv6 support, check [#passt](networking.md#passt)

QEMU can forward ports from the host to the guest to enable e.g. connecting from the host to an SSH server running on the guest.

For example, to bind port 60022 on the host with port 22 (SSH) on the guest, start QEMU with a command like:

```
$ qemu-system-x86_64 disk_image -nic user,hostfwd=tcp::60022-:22
```

Make sure the sshd is running on the guest and connect with:

```
$ ssh guest-user@127.0.0.1 -p 60022
```

You can use [SSHFS](../SSHFS.md) to mount the guest's file system at the host for shared read and write access.

To forward several ports, you just repeat the `hostfwd` in the `-nic` argument, e.g. for VNC's port:

```
$ qemu-system-x86_64 disk_image -nic user,hostfwd=tcp::60022-:22,hostfwd=tcp::5900-:5900
```

## Accessing SSH via vsock

A secure and convenient way to connect to the virtual machine is to use SSH over [vsock(7)](https://man.archlinux.org/man/vsock.7). Your virtual machine needs to be systemd-based for this to work out of the box.

First, launch QEMU with a special device:

```
-device vhost-vsock-pci,id=vhost-vsock-pci0,guest-cid=555
```

The `cid` needs to be picked by the user to be a valid 32-bit number (see [vsock(7)](https://man.archlinux.org/man/vsock.7)). When systemd detects the virtual machine has been launched with a `vhost-vsock` device, it will automatically launch an SSH server via `systemd-ssh-generator`.

You can then connect to the virtual machine like this:

```
$ ssh user@vsock/555
```

This works because of `/etc/ssh/ssh_config.d/20-systemd-ssh-proxy.conf` which tells your SSH client to use `systemd-ssh-proxy` to allow SSH to use vsock.

Furthermore, using [systemd.system-credentials(7)](https://man.archlinux.org/man/systemd.system-credentials.7) we can inject an authorized keys file for the `root` user which is very convenient in case we are trying to run a downloaded image. This can be done like so:

```
-smbios type=11,value=io.systemd.credential.binary:ssh.authorized_keys.root=c3NoLWVkMjU1MTkgQUFBQUMzTnphQzFsWkRJMU5URTVBQUFBSU9sVFE4ejlpeWxoMTMreCtFVFJ1R1JEaHpIVVRnaCt2ekJLOGY3TEl5eTQ=
```

The public key line has to be provided as a base64-encoded string. This can be done like so:

```
echo "ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIOlTQ8z9iylh13+x+ETRuGRDhzHUTgh+vzBK8f7LIyy4" | base64
```

The same mechanism via `-smbios type=11,value=io.systemd...` can be used to inject a variety of other magical variables that will get acted on by systemd. See also [systemd docs: System and Service Credentials](https://systemd.io/CREDENTIALS/).

## QEMU's built-in SMB server

QEMU's documentation says it has a "built-in" SMB server, but actually it just starts up [Samba](../Samba.md) on the host with an automatically generated `smb.conf` file located in `/tmp/qemu-smb.random_string` and makes it accessible to the guest at a different IP address (10.0.2.4 by default). This only works for user networking, and is useful when you do not want to start the normal [Samba](../Samba.md) service on the host, which the guest can also access if you have set up shares on it.

*Samba* must be installed on the host. To enable this feature, start QEMU with a command like:

```
$ qemu-system-x86_64 -nic user,id=nic0,smb=shared_dir_path disk_image
```

where `shared_dir_path` is a directory that you want to share between the guest and host.

Then, in the guest, you will be able to access the shared directory on the host 10.0.2.4 with the share name "qemu". For example, in Windows Explorer you would go to `\\10.0.2.4\qemu`.

> **Note:**
> - If you are using sharing options multiple times like `-net user,smb=shared_dir_path1 -net user,smb=shared_dir_path2` or `-net user,smb=shared_dir_path1,smb=shared_dir_path2` then it will share only the last defined one.
> - If you cannot access the shared folder and the guest system is Windows, check that the NetBIOS protocol is enabled and that a firewall does not block [ports](https://technet.microsoft.com/en-us/library/cc940063.aspx) used by the NetBIOS protocol.
> - If you cannot access the shared folder and the guest system is Windows 10 Enterprise or Education or Windows Server 2016, [enable guest access](https://support.microsoft.com/en-us/help/4046019).
> - If you use [#Tap networking with QEMU](networking.md#tap-networking-with-qemu), use `-device virtio-net,netdev=vmnic -netdev user,id=vmnic,smb=shared_dir_path` to get SMB.

### Share multiple directories

One way to share multiple directories (or add or remove them while the virtual machine is running) is to share an empty directory and create/remove symbolic links. For this to work, the configuration of the running SMB server can be changed with the following script, which also allows the execution of files on the guest that are not set executable on the host:

```
#!/bin/sh
eval $(ps h -C smbd -o pid,args | grep /tmp/qemu-smb | gawk '{print "pid="$1";conf="$6}')
echo "[global]
allow insecure wide links = yes
[qemu]
follow symlinks = yes
wide links = yes
acl allow execute always = yes" >> "$conf"
# in case the change is not detected automatically:
smbcontrol --configfile="$conf" "$pid" reload-config
```

This can be applied to the running server started by qemu only after the guest has connected to the network drive the first time. An alternative to this method is to add additional shares to the configuration file like so:

```
echo "[myshare]
path=another_path
read only=no
guest ok=yes
force user=username" >> $conf
```

This share will be available on the guest as `\\10.0.2.4\myshare`.

## Host file sharing with 9pfs VirtFS

> **Note:** 9pfs is fairly slow as it was not specifically developed for high-performance local virtual machine usage. Users are advised to look into [#Host file sharing with virtiofsd](communication-between-host-and-guest.md#host-file-sharing-with-virtiofsd) instead which was specifically made with virtual machine performance in mind.

See the [QEMU documentation](https://wiki.qemu.org/Documentation/9psetup).

## Host file sharing with virtiofsd

*virtiofsd* is shipped with the [virtiofsd](https://archlinux.org/packages/?name=virtiofsd) package. It is a modern and high-performance way to conveniently share files between host and guest. See the [online documentation](https://gitlab.com/virtio-fs/virtiofsd/-/blob/main/README.md?ref_type=heads#user-content-usage) or `/usr/share/doc/virtiofsd/README.md` for a full list of available options.

You can choose to either run *virtiofsd* as root or as a regular user.

### Running virtiofsd as a regular user

First, make sure that there is a [subuid(5)](https://man.archlinux.org/man/subuid.5) and [subgid(5)](https://man.archlinux.org/man/subgid.5) configuration entry for the user that will execute `virtiofsd`. See also the [relevant section in the Podman article](../Podman.md#set-subuid-and-subgid).

Then, start `virtiofsd`:

```
$ unshare -r --map-auto -- /usr/lib/virtiofsd --socket-path=/tmp/vm-share.sock --shared-dir /tmp/vm-share --sandbox chroot
```

- `unshare -r` causes the command after it to be launched in a new user namespace with the current user getting mapped to root in the new command. This is important because *virtiofsd* expects to be running as root from its point of view.
- `/tmp/vm-share.sock` is a socket file
- `/tmp/vm-share` is a shared directory between the host and the guest virtual machine

### Running virtiofsd as root

Add the user that runs QEMU to the `kvm` [user group](../Users_and_groups.md#group-management), because it needs to access the *virtiofsd* socket. You might have to logout for the change to take effect.

Start `virtiofsd` as root:

```
# /usr/lib/virtiofsd --socket-path /tmp/vm-share.sock --socket-group kvm --shared-dir /tmp/vm-share
```

where

- `/tmp/vm-share.sock` is a socket file
- `/tmp/vm-share` is a shared directory between the host and the guest virtual machine

### Launching QEMU

Add the following configuration options when starting the virtual machine:

```
-m 4G
-object memory-backend-memfd,id=mem,size=4G,share=on
-numa node,memdev=mem
-chardev socket,id=char0,path=/tmp/vm-share.sock
-device vhost-user-fs-pci,chardev=char0,tag=myfs
```

where

- `size=4G` must match the size specified with `-m 4G` option
- `/tmp/vm-share.sock` points to socket file started earlier
- `myfs` is an identifier that you will use later in the guest to mount the share

### Boot rootfs directly

You may also boot a rootfs directly via *virtiofsd*. In addition to the above arguments, append:

```
-kernel /path/to/vmlinux
-initrd /path/to/initramfs
-append 'rootfstype=virtiofs root=myfs rootflags=rw,noatime'
```

### Using the share in a Linux guest

Once logged into the guest as root, you can simply mount the share on any modern distribution:

```
# mount -t virtiofs myfs /mnt
```

This directory should now be shared between host and guest.

### Using the share in a Windows guest

See [relevant Windows section](using-virtio-drivers.md#using-a-virtiofsd-share).

## Mounting a partition of the guest on the host

It can be useful to mount a drive image under the host system, it can be a way to transfer files in and out of the guest. This should be done when the virtual machine is not running.

The procedure to mount the drive on the host depends on the type of qemu image, *raw* or *qcow2*. We detail thereafter the steps to mount a drive in the two formats in [#Mounting a partition from a raw image](communication-between-host-and-guest.md#mounting-a-partition-from-a-raw-image) and [#Mounting a partition from a qcow2 image](communication-between-host-and-guest.md#mounting-a-partition-from-a-qcow2-image). For the full documentation see [Wikibooks:QEMU/Images#Mounting an image on the host](https://en.wikibooks.org/wiki/QEMU/Images#Mounting_an_image_on_the_host).

> **Warning:** You must unmount the partitions before running the virtual machine again. Otherwise, data corruption is very likely to occur.

### Mounting a partition from a raw image

It is possible to mount partitions that are inside a raw disk image file by setting them up as loopback devices.

#### With manually specifying byte offset

One way to mount a disk image partition is to mount the disk image at a certain offset using a command like the following:

```
# mount -o loop,offset=32256 disk_image mountpoint
```

The `offset=32256` option is actually passed to the `losetup` program to set up a loopback device that starts at byte offset 32256 of the file and continues to the end. This loopback device is then mounted. You may also use the `sizelimit` option to specify the exact size of the partition, but this is usually unnecessary.

Depending on your disk image, the needed partition may not start at offset 32256. Run `fdisk -l disk_image` to see the partitions in the image. fdisk gives the start and end offsets in 512-byte sectors, so multiply by 512 to get the correct offset to pass to `mount`.

#### With loop module autodetecting partitions

The Linux loop driver actually supports partitions in loopback devices, but it is disabled by default. To enable it, do the following:

- Get rid of all your loopback devices (unmount all mounted images, etc.).
- [Unload](../Kernel_module.md#manual-module-handling) the `loop` kernel module, and load it with the `max_part=15` parameter set. Additionally, the maximum number of loop devices can be controlled with the `max_loop` parameter.

> **Tip:** You can put an entry in `/etc/modprobe.d` to load the loop module with `max_part=15` every time, or you can put `loop.max_part=15` on the kernel command-line, depending on whether you have the `loop.ko` module built into your kernel or not.

Set up your image as a loopback device:

```
# losetup -f -P disk_image
```

Then, if the device created was `/dev/loop0`, additional devices `/dev/loop0pX` will have been automatically created, where X is the number of the partition. These partition loopback devices can be mounted directly. For example:

```
# mount /dev/loop0p1 mountpoint
```

To mount the disk image with *udisksctl*, see [Udisks#Mount loop devices](../Udisks.md#mount-loop-devices).

#### With kpartx

*kpartx* from the [multipath-tools](https://archlinux.org/packages/?name=multipath-tools) package can read a partition table on a device and create a new device for each partition. For example:

```
# kpartx -a disk_image
```

This will setup the loopback device and create the necessary partition(s) device(s) in `/dev/mapper/`.

### Mounting a partition from a qcow2 image

We will use `qemu-nbd`, which lets us use the NBD (*network block device*) protocol to share the disk image.

First, we need the *nbd* module loaded:

```
# modprobe nbd max_part=16
```

Then, we can share the disk and create the device entries:

```
# qemu-nbd -c /dev/nbd0 /path/to/image.qcow2
```

Discover the partitions:

```
# partprobe /dev/nbd0
```

*fdisk* can be used to get information regarding the different partitions in `nbd0`:

`# fdisk -l /dev/nbd0`
```
Disk /dev/nbd0: 25.2 GiB, 27074281472 bytes, 52879456 sectors
Units: sectors of 1 * 512 = 512 bytes
Sector size (logical/physical): 512 bytes / 512 bytes
I/O size (minimum/optimal): 512 bytes / 512 bytes
Disklabel type: dos
Disk identifier: 0xa6a4d542

Device      Boot   Start      End  Sectors  Size Id Type
/dev/nbd0p1 *       2048  1026047  1024000  500M  7 HPFS/NTFS/exFAT
/dev/nbd0p2      1026048 52877311 51851264 24.7G  7 HPFS/NTFS/exFAT
```

Then mount any partition of the drive image, for example the partition 2:

```
# mount /dev/nbd0p2 mountpoint
```

After the usage, it is important to unmount the image and reverse previous steps, i.e. unmount the partition, disconnect the nbd device and optionally unload the kernel module:

```
# umount mountpoint
# qemu-nbd -d /dev/nbd0
# modprobe -r nbd
```
