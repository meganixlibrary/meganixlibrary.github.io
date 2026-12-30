---
title: "tmpfs"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Tmpfs"
license: "GFDL-1.3-or-later"
aliases: ["/dev/shm", "Ramdisk"]
categories: ["File systems"]
revision: 887186
updated: "2026-10-07"
---

# tmpfs

[tmpfs](https://en.wikipedia.org/wiki/Tmpfs) is a temporary filesystem that resides in memory and/or swap partition(s). Mounting directories as tmpfs can be an effective way of speeding up accesses to their files, or to ensure that their contents are automatically cleared upon reboot.

> **Tip:** Temporary files in tmpfs directories can be recreated at boot by using [systemd-tmpfiles](Systemd.md#systemd-tmpfiles---temporary-files).

## Usage

Some directories where [tmpfs(5)](https://man.archlinux.org/man/tmpfs.5) is commonly used are [/tmp](https://refspecs.linuxfoundation.org/FHS_3.0/fhs/ch03s18.html), [/var/lock](https://refspecs.linuxfoundation.org/FHS_3.0/fhs/ch05s09.html) and [/var/run](https://refspecs.linuxfoundation.org/FHS_3.0/fhs/ch05s13.html). Do **not** use it on [/var/tmp](https://refspecs.linuxfoundation.org/FHS_3.0/fhs/ch05s15.html), because that directory is meant for temporary files that are preserved across reboots.

Arch uses a tmpfs `/run` directory, with `/var/run` and `/var/lock` simply existing as symlinks for compatibility. It is also used for `/tmp` by the default systemd setup and does not require an entry in [fstab](Fstab.md) unless a specific configuration is needed.

[glibc](https://archlinux.org/packages/?name=glibc) 2.2 and above expects tmpfs to be mounted at `/dev/shm` for [POSIX shared memory](https://en.wikipedia.org/wiki/Shared_memory#Support_on_Unix-like_systems). Mounting tmpfs at `/dev/shm` is handled automatically by [systemd](Systemd.md) and manual configuration in [fstab](Fstab.md) is not necessary.

Generally, tasks and programs that run frequent read/write operations can benefit from using a tmpfs directory. Some applications can even receive a substantial gain by offloading some (or all) of their data onto the shared memory. For example, [relocating the Firefox profile into RAM](Firefox/Profile_on_RAM.md) shows a significant improvement in performance.

## Examples

> **Note:** The actual memory/swap consumption depends on how much is used, as tmpfs partitions do not consume any memory until it is actually needed.

By default, a tmpfs partition has its maximum size set to half of the available RAM, however it is possible to overrule this value. To explicitly set a maximum size, in this example to override the default `/tmp` mount, use the `size` mount option:

`/etc/fstab`
```
tmpfs   /tmp         tmpfs   rw,nodev,nosuid,size=2G          0  0
```

To specify a more secure mounting, specify the following mount option:

`/etc/fstab`
```
tmpfs   /www/cache    tmpfs  rw,size=1G,nr_inodes=5k,noexec,nodev,nosuid,uid=user,gid=group,mode=1700 0 0
```

See the [tmpfs(5)](https://man.archlinux.org/man/tmpfs.5) man page and [Security#File systems](Security/storage.md#file-systems) for more information.

Reboot for the changes to take effect. Note that although it may be tempting to simply run `mount -a` to make the changes effective immediately, this will make any files currently residing in these directories inaccessible (this is especially problematic for running programs with lockfiles, for example). However, if all of them are empty, it should be safe to run `mount -a` instead of rebooting (or mount them individually).

After applying changes, verify that they took effect by looking at `/proc/mounts` and using `findmnt`:

`$ findmnt /tmp`
```
TARGET SOURCE FSTYPE OPTIONS
/tmp   tmpfs  tmpfs  rw,nosuid,nodev,relatime
```

The tmpfs can also be temporarily resized without the need to reboot, for example when a large compile job needs to run soon. In this case, run:

```
# mount -o remount,size=4G /tmp
```

Or resize based on RAM:

```
# mount -o remount,size=80% /tmp
```

## Disable automatic mount

Under [systemd](Systemd.md), `/tmp` is automatically mounted as a tmpfs, if it is not already a dedicated mountpoint (either tmpfs or on-disk) in `/etc/fstab`. To disable the automatic mount, [mask](Help/Reading.md#control-of-systemd-units) the `tmp.mount` systemd unit.

Files will no longer be stored in a tmpfs, but on the block device instead. The `/tmp` contents will now be preserved between reboots (they are still cleaned up after 10 days though), which might not be the desired behavior. To regain the previous behavior and clean the `/tmp` directory automatically when restarting, consider using [tmpfiles.d(5)](https://man.archlinux.org/man/tmpfiles.d.5):

`/etc/tmpfiles.d/tmp.conf`
```
# see tmpfiles.d(5)
# always enable /tmp directory cleaning
D! /tmp 1777 root root 0

# remove files in /var/tmp older than 10 days
D /var/tmp 1777 root root 10d

# namespace mountpoints (PrivateTmp=yes) are excluded from removal
x /tmp/systemd-private-*
x /var/tmp/systemd-private-*
X /tmp/systemd-private-*/tmp
X /var/tmp/systemd-private-*/tmp
```

## Troubleshooting

### Opening symlinks in tmpfs as root fails

Considering `/tmp` is using tmpfs, change the current directory to `/tmp`, then create a file and create a symlink to that file in the same `/tmp` directory. Permission denied errors are to be expected when attempting to read the symlink due to `/tmp` [having the sticky bit set](https://wiki.ubuntu.com/Security/Features#Symlink_restrictions).

This behavior can be controlled via `/proc/sys/fs/protected_symlinks` or simply via sysctl: `sysctl -w fs.protected_symlinks=0`. See [Sysctl#Configuration](Sysctl.md#configuration) to make this permanent.

> **Warning:** Changing this behavior can lead to security issues!

### write() failed with EDQUOT: Disk quota exceeded

[systemd](Systemd.md) enables a [disk quota](Disk_quota.md) on `/tmp` and `/dev/shm` by default, and each user gets a quota of 80% of the tmpfs size. Remounting the tmpfs with a larger size does not automatically update the quota, so you need to install [quota-tools](https://archlinux.org/packages/?name=quota-tools) and modify it manually:

```
# setquota -u username-or-uid block-softlimit block-hardlimit inode-softlimit inode-hardlimit /tmp
```

For example:

```
# setquota -u user 4G 4G 0 0 /tmp
```

## Tips and tricks

### Allocate more memory to accommodate profiles in /run/user/xxxx

The standard way of controlling the size of tmpfs in `/run/user/` is the `RuntimeDirectorySize` directive in `/etc/systemd/logind.conf` (see [logind.conf(5)](https://man.archlinux.org/man/logind.conf.5) for more). By default, 10% of physical memory is used but one can increase it safely. Remember that tmpfs only consumes what is actually used; the number specified here is just a maximum allowed.

## See also

- [Linux kernel documentation](https://docs.kernel.org/filesystems/tmpfs.html)
