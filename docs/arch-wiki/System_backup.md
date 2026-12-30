---
title: "System backup"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/System_backup"
license: "GFDL-1.3-or-later"
categories: ["Backup"]
revision: 883167
updated: "2026-08-12"
---

# System backup

**Related articles**

- [System maintenance#Backup](System_maintenance.md#backup)
- [Data-at-rest encryption#Backup for disk encryption scenarios](Data-at-rest_encryption.md#backup-for-disk-encryption-scenarios)
- [Disk cloning](Disk_cloning.md)
- [Migrate installation to new hardware](Migrate_installation_to_new_hardware.md)
- [File recovery](File_recovery.md)

A system backup is "the process of backing up the operating system, files and system-specific useful/essential data. \[It\] primarily ensures that not only the user data in a system is saved, but also the system's state or operational condition. This helps in restoring the system to the last-saved state along with all the selected backup data."[\[1\]](https://www.techopedia.com/definition/29387/system-backup) \[[dead link](https://en.wikipedia.org/wiki/Wikipedia:Link_rot) 2025-11-17—HTTP 404\]

One common and generally effective method is to follow the 3-2-1 strategy:

- Maintain three copies of your data,
- Use two different types of storage media,
- Store one copy offsite.

and regularly

- create backups of important data,
- test the integrity of the backups,
- test that the backups can be restored.

## Methods

The [Synchronization and backup programs](Synchronization_and_backup_programs.md) page includes many options that are suitable for full system backups. Other common approaches are listed in the following subsections.

### Using Btrfs snapshots

See [Btrfs#Snapshots](Btrfs/usage.md#snapshots), [#Snapshots and /boot partition](System_backup.md#snapshots-and-boot-partition), and [Snapper](Snapper.md).

### Using LVM snapshots

See [LVM#Snapshots](LVM.md#snapshots), [Create root filesystem snapshots with LVM](Create_root_filesystem_snapshots_with_LVM.md), and [#Snapshots and /boot partition](System_backup.md#snapshots-and-boot-partition).

### Using rsync

See [rsync#As a backup utility](Rsync.md#as-a-backup-utility).

### Using tar

See [Full system backup with tar](Full_system_backup_with_tar.md).

### Using SquashFS

See [Full system backup with SquashFS](Full_system_backup_with_SquashFS.md).

> **Note:** SquashFS does not support [ACLs](Access_Control_Lists.md).

## Bootable backup

Having a bootable backup can be useful in case the filesystem becomes corrupt or if an update breaks the system. The backup can also be used as a test bed for updates, with the *testing* repo enabled, etc. If you transferred the system to a different partition or drive and you want to boot it, the process is as simple as updating the backup's `/etc/fstab` and your boot loader's configuration file.

This section assumes that you backed up the system to another drive or partition, that your current boot loader is working fine, and that you want to boot from the backup as well.

### Update the fstab

Without rebooting, edit the backup's [fstab](Fstab.md) by commenting out or removing any existing entries. Add one entry for the partition containing the backup, for example:

```
UUID=XXXXXXXX-XXXX-XXXX-XXXX-XXXXXXXXXXXX  /  ext4  defaults  0 1
```

Remember to use [a persistent block device name](Persistent_block_device_naming.md) and the proper filesystem type.

### Update the boot loader's configuration file

For [Syslinux](Syslinux.md), all you need to do is duplicate the current entry, except pointing to a different drive or partition.

> **Tip:** Instead of editing `syslinux.cfg`, you can also temporarily edit the menu during boot. When the menu shows up, press the `Tab` key and change the relevant entries. Partitions are counted from one, drives are counted from zero.

For [GRUB](GRUB.md), it is recommended that you automatically [re-generate the main configuration file](GRUB/configuration.md#generate-the-main-configuration-file). If you want to freshly install all GRUB files to somewhere other than `/boot`, such as `/mnt/newroot/boot`, use the `--boot-directory` flag.

Also verify the new menu entry in `/boot/grub/grub.cfg`. Make sure the UUID is matching the new partition, otherwise it could still boot the old system. Find the UUID of a partition with [lsblk](Device_file.md#lsblk):

```
$ lsblk -no NAME,UUID /dev/sdXY
```

where `/dev/sdXY` is the desired partition (e.g. `/dev/sdb3`). To list the UUIDs of partitions GRUB thinks it can boot, use *grep*:

```
# grep UUID= /boot/grub/grub.cfg
```

### First boot

Reboot the computer and select the right entry in the boot loader. This will load the system for the first time. All peripherals should be detected and the empty folders in `/` will be populated.

Now you can re-edit `/etc/fstab` to add the previously removed partitions and mount points.

## Snapshots and /boot partition

If your [file system](File_systems.md) supports snapshots (e.g., [LVM](LVM.md#snapshots) or [Btrfs](Btrfs/usage.md#snapshots)), these will most likely exclude the `/boot` partition or [ESP](EFI_system_partition.md).

You can copy the boot partition automatically on a kernel update to your `root` partition with a [pacman hook](https://wiki.archlinux.org/title/Pacman#Hooks) (make sure the hook file is owned by root):

`/etc/pacman.d/hooks/55-bootbackup_pre.hook`
```
[Trigger]
Operation = Upgrade
Operation = Install
Operation = Remove
Type = Path
Target = usr/lib/modules/*/vmlinuz

[Action]
Depends = rsync
Description = Backing up pre /boot...
When = PreTransaction
Exec = /usr/bin/bash -c 'rsync -a --mkpath --delete /boot/ "/.bootbackup/$(date +%Y_%m_%d_%H.%M.%S)_pre"/'
```

`/etc/pacman.d/hooks/95-bootbackup_post.hook`
```
[Trigger]
Operation = Upgrade
Operation = Install
Operation = Remove
Type = Path
Target = usr/lib/modules/*/vmlinuz

[Action]
Depends = rsync
Description = Backing up post /boot...
When = PostTransaction
Exec = /usr/bin/bash -c 'rsync -a --mkpath --delete /boot/ "/.bootbackup/$(date +%Y_%m_%d_%H.%M.%S)_post"/'
```

## Automation

Backups that are only manually created are rarely up to date when they are needed. Therefore it is recommended to setup an automated process to ensure backup processes are executed regularly. The most common solutions are provided by [systemd/Timers](Systemd/Timers.md) and [Cron](Cron.md).

For a local system wide backup that requires read access to all files the following systemd timer and service may be useful as a template for automated backup processes.

To use a *timer* unit [enable](Help/Reading.md#control-of-systemd-units) and [start](Help/Reading.md#control-of-systemd-units) it like any other unit.

`/etc/systemd/system/backup.timer`
```
[Unit]
Description=Timer for backups

[Timer]
OnCalendar=weekly
Persistent=true
Unit=backup.service

[Install]
WantedBy=timers.target
```

The following example is configured to run with minimal required permissions while preventing modifications from normal users for increased security.

Note that this example will block the shutdown process when it is initiated while the backup is running. This ensures that the backup is not interrupted, but can lead to a delay during shutdown/reboot if many new files need to be saved.

`/etc/systemd/system/backup.service`
```
[Unit]
Description=Backup system

[Service]
Type=simple
User=backupuser

AmbientCapabilities=CAP_DAC_READ_SEARCH
CapabilityBoundingSet=CAP_DAC_READ_SEARCH
DevicePolicy=closed
LockPersonality=yes
MemoryDenyWriteExecute=yes
NoNewPrivileges=yes
PrivateDevices=yes
PrivateTmp=yes
ProtectClock=yes
ProtectControlGroups=yes
ProtectHome=read-only
ProtectHostname=yes
ProtectKernelLogs=yes
ProtectKernelModules=yes
ProtectKernelTunables=yes
ProtectProc=invisible
ProtectSystem=full
RemoveIPC=yes
RestrictAddressFamilies=AF_UNIX
RestrictNamespaces=yes
RestrictRealtime=yes
RestrictSUIDSGID=yes
SystemCallFilter=@system-service
UMask=7007

ExecStart=/usr/local/bin/backup.sh
ExecStop=bash -c 'if [ -n "$MAINPID" ]; then tail --pid="$MAINPID" -f /dev/null; fi'
```

`CAP_DAC_READ_SEARCH` sets the capability that allows bypassing file read permission checks in the file system; thus all files in the file system will be accessible without requiring root permissions. See [capabilities(7)](https://man.archlinux.org/man/capabilities.7).

For remote backups allow the use of network protocols:

```
RestrictAddressFamilies=AF_UNIX AF_INET AF_INET6
```
