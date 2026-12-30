---
title: "Snapper"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Snapper"
license: "GFDL-1.3-or-later"
categories: ["File systems"]
revision: 870168
updated: "2026-03-29"
---

# Snapper

**Related articles**

- [Yabsnap](Yabsnap.md)
- [mkinitcpio](Mkinitcpio.md)

[Snapper](http://snapper.io) is a tool created by openSUSE's Arvin Schnell that helps with managing snapshots of [Btrfs](Btrfs.md) subvolumes, thin-provisioned [LVM](LVM.md) volumes, and ([experimentally](https://github.com/openSUSE/snapper/issues/858)) [Bcachefs](Bcachefs.md) subvolumes. It can create and compare snapshots, revert between snapshots, and supports automatic snapshots timelines.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [snapper](https://archlinux.org/packages/?name=snapper) package.

Additionally, GUIs are available with [btrfs-assistant](https://archlinux.org/packages/?name=btrfs-assistant), [snapper-gui-git](https://aur.archlinux.org/packages/snapper-gui-git/) (AUR), and [snapper-tools](https://aur.archlinux.org/packages/snapper-tools/) (AUR).

## Creating a new configuration

Before creating a snapper configuration for a Btrfs subvolume, the subvolume must already exist. If it does not, you should [create](Btrfs/configuring-the-file-system.md#creating-a-subvolume) it before generating a snapper configuration.

To create a new snapper configuration named `config` for the Btrfs subvolume at `/path/to/subvolume`, run:

```
# snapper -c config create-config /path/to/subvolume
```

This will:

- Create a configuration file at `/etc/snapper/configs/config` based on the default template from `/usr/share/snapper/config-templates`.
- Create a subvolume at `/path/to/subvolume/.snapshots` where future snapshots for this configuration will be stored. A snapshot's path is `/path/to/subvolume/.snapshots/#/snapshot`, where `#` is the snapshot number.
- Add `config` to `SNAPPER_CONFIGS` in `/etc/conf.d/snapper`.

For example, to create a configuration file for the subvolume mounted at `/`, run:

```
# snapper -c root create-config /
```

> **Note:** If you installed Arch using the suggested [Btrfs](Btrfs.md) partition layout from [archinstall](https://wiki.archlinux.org/title/Archinstall) version older than 3.0.5 [\[1\]](https://github.com/archlinux/archinstall/releases/tag/3.0.5) then the `@.snapshots` subvolume will already be mounted to `/.snapshots`, and the `snapper create-config` command will fail [\[2\]](https://github.com/archlinux/archinstall/issues/1808). To use the `@.snapshots` subvolume for Snapper backups, do the following:
> - Unmount the `@.snapshots` subvolume and delete the existing mountpoint.
> - Create the Snapper config.
> - Delete the subvolume created by Snapper.
> - Re-create the `/.snapshots` mount point and re-mount the `@.snapshots` subvolume.
>
> This procedure is not needed for the suggested [Btrfs](Btrfs.md) partition layout from [archinstall](https://wiki.archlinux.org/title/Archinstall) version 3.0.5 or newer.

At this point, the configuration is active. If your [cron](Cron.md) daemon is running, snapper will take [#Automatic timeline snapshots](Snapper.md#automatic-timeline-snapshots). If you do not use a [cron](Cron.md) daemon, you will need to use the systemd service and timer. See [#Enable/disable](Snapper.md#enabledisable).

See also [snapper-configs(5)](https://man.archlinux.org/man/snapper-configs.5).

## Taking snapshots

### Automatic timeline snapshots

A snapshot timeline can be created with a configurable number of hourly, daily, weekly, monthly, and yearly snapshots kept. When the timeline is enabled, by default a snapshot gets created once an hour. Once a day the snapshots get cleaned up by the timeline cleanup algorithm. Refer to the `TIMELINE_*` variables in [snapper-configs(5)](https://man.archlinux.org/man/snapper-configs.5) for details.

#### Enable/disable

If you have a [cron](Cron.md) daemon, this feature should start automatically. To disable it, edit the configuration file corresponding with the subvolume you do not want to have this feature and set:

```
TIMELINE_CREATE="no"
```

If you do not have a [cron](Cron.md) daemon, you can use the provided systemd units. [Start](Help/Reading.md#control-of-systemd-units) and [enable](Help/Reading.md#control-of-systemd-units) `snapper-timeline.timer` to start the automatic snapshot timeline. Additionally, [start](Help/Reading.md#control-of-systemd-units) and [enable](Help/Reading.md#control-of-systemd-units) `snapper-cleanup.timer` to periodically clean up older snapshots.

> **Note:** If you have a cron daemon and also enable the systemd units, this may result in duplicate snapshots being created. If you wish to disable cron integration while using the systemd units, one possible solution is not to install the snapper package's cron files via pacman's [NoExtract](https://wiki.archlinux.org/title/Pacman#Skip_files_from_being_installed_to_system) configuration option. See [\[3\]](https://unix.stackexchange.com/questions/425570/snapper-has-recently-started-performing-duplicate-snapshots-each-hour).

#### Set snapshot limits

The default settings will keep 10 hourly, 10 daily, 10 monthly and 10 yearly snapshots. You may want to change this in the configuration, especially on busy subvolumes like `/`. See [#Preventing slowdowns](Snapper.md#preventing-slowdowns).

Here is an example section of a configuration named `config` with only 5 hourly snapshots, 7 daily ones, no monthly and no yearly ones:

`/etc/snapper/configs/config`
```
TIMELINE_MIN_AGE="1800"
TIMELINE_LIMIT_HOURLY="5"
TIMELINE_LIMIT_DAILY="7"
TIMELINE_LIMIT_WEEKLY="0"
TIMELINE_LIMIT_MONTHLY="0"
TIMELINE_LIMIT_YEARLY="0"
```

#### Change snapshot and cleanup frequencies

If you are using the provided systemd timers, you can [edit](Systemd.md#editing-provided-units) them to change the snapshot and cleanup frequency.

For example, when editing the `snapper-timeline.timer`, add the following to make the frequency every five minutes, instead of hourly:

```
[Timer]
OnCalendar=
OnCalendar=*:0/5
```

When editing `snapper-cleanup.timer`, you need to change `OnUnitActiveSec`. To make cleanups occur every hour instead of every day, add:

```
[Timer]
OnUnitActiveSec=1h
```

See [systemd/Timers](Systemd/Timers.md) and [systemd#Drop-in files](Systemd.md#drop-in-files).

### Manual snapshots

#### Single snapshots

By default snapper takes snapshots that are of the *single* type, having no special relationship to other snapshots.

To take a snapshot of a subvolume manually, do:

```
# snapper -c config create --description desc
```

The above command does not use any cleanup algorithm, so the snapshot is stored permanently or until [deleted](Snapper.md#delete-a-snapshot).

To set a cleanup algorithm, use the `-c` flag after `create` and choose either `number`, `timeline`, `pre`, or `post`. `number` sets snapper to periodically remove snapshots that have exceeded a set number in the configuration file. For example, to create a snaphot that uses the `number` algorithm for cleanup do:

```
# snapper -c config create -c number
```

See [#Automatic timeline snapshots](Snapper.md#automatic-timeline-snapshots) for how `timeline` snapshots work and see [#Pre/post snapshots](Snapper.md#prepost-snapshots) on how `pre` and `post` work.

#### Pre/post snapshots

The other type of snapshots - *pre/post* snapshots - are intended to be created as a pair, one before and one after a significant change (such as a system update).

If the significant change is/can be invoked by a single command, then `snapper create --command` can be used to invoke the command and automatically create *pre/post* snapshots:

```
# snapper -c config create --command cmd
```

> **Tip:** To wrap any shell command around *pre/post* snapshots, one may also consider using the [snp](https://aur.archlinux.org/packages/snp/) (AUR) shell script, which provides better output redirection than the native `--command` option of snapper.

Alternatively, the *pre/post* snapshots can be created manually.

First create a *pre* snapshot:

```
# snapper -c config create -t pre -p
```

Note the number of the new snapshot (it is required to create the *post* snapshot).

Now perform the actions that will modify the filesystem (\*e.g.\*, install a new program, upgrade, etc.).

Finally, create the *post* snapshot, replacing `N` with the number of the *pre* snapshot:

```
# snapper -c config create -t post --pre-number N
```

See also [#Wrapping pacman transactions in snapshots](Snapper.md#wrapping-pacman-transactions-in-snapshots).

### Snapshots on boot

To have snapper take a snapshot of the `root` configuration, [enable](Help/Reading.md#control-of-systemd-units) `snapper-boot.timer`. (These snapshots are of type *single*.)

## Managing snapshots

### List configurations

To list all [configurations](Snapper.md#creating-a-new-configuration) that have been created do:

```
# snapper list-configs
```

### List snapshots

To list snapshots taken for a given configuration *config* do:

```
# snapper -c config list
```

### Restore snapshot

A file may be kept as is when restoring a snapshot, either because was not included in the snapshot (e.g. it resides on another subvolume), or because a filter configuration excluded the file.

#### Filter configuration

> **The factual accuracy of this article or section is disputed.** **Reason:** `/etc/mtab` is a symlink to `/proc/self/mounts`, so reverting it has no effect on the system. (Discuss in [Talk:Snapper](https://wiki.archlinux.org/title/Talk:Snapper))

Some files keep state information of the system, e.g. `/etc/mtab`. Such files should never be reverted. The default configuration in arch linux ensures this. To help users, snapper allows one to ignore these files. Each line in all files `/etc/snapper/filters/*.txt` and `/usr/share/snapper/filters/*.txt` specifies a pattern. When snapper computes the difference between two snapshots it ignores all files and directories matching any of those patterns. Note that filters do not exclude files or directories from being snapshotted. For that, use subvolumes or mount points.

> **The factual accuracy of this article or section is disputed.** **Reason:** How is the list from SLES documentation relevant for Arch Linux? (Discuss in [Talk:Snapper](https://wiki.archlinux.org/title/Talk:Snapper))

See also the [Directories That Are Excluded from Snapshots](https://documentation.suse.com/sles/12-SP5/html/SLES-all/cha-snapper.html#snapper-dir-excludes) in the SLES 12 SP5 documentation.

#### Restore using the default layout

> **The factual accuracy of this article or section is disputed.** **Reason:** What is the "default layout"? What is the alternative? (Discuss in [Talk:Snapper](https://wiki.archlinux.org/title/Talk:Snapper))

If you are using the default layout of snapper, each snapshot is sub-subvolume in the `.snapshots` directory of a subvolume, e.g. `@home`.

> **The factual accuracy of this article or section is disputed.** **Reason:** Subvolumes that are not used for `/` can be restored from the system itself. Just log in as root, make sure that the subvolume is not used, and unmount it. (Discuss in [Talk:Snapper](https://wiki.archlinux.org/title/Talk:Snapper))

To restore `/home` using one of snapper's snapshots, first boot into a live Arch Linux USB/CD.

Mount btrfs root-volume into `/mnt` using the [UUID](Persistent_block_device_naming.md#by-uuid):

```
# mount -t btrfs -o subvol=/ /dev/disk/by-uuid/UUID_of_root_volume /mnt
# cd /mnt
```

> **The factual accuracy of this article or section is disputed.** **Reason:** This was written for the live Arch Linux USB/CD where no snapper service can be running. (Discuss in [Talk:Snapper](https://wiki.archlinux.org/title/Talk:Snapper))

If the snapper service is running on a running system, stop it. Check if any `snapper-unit.timers` [are running](Systemd/Timers.md#management), then [stop](Help/Reading.md#control-of-systemd-units) them.

Move a broken/old subvolume out of the way e.g. `@home` to `@home-backup`:

```
# mv @home @home-backup
```

Find the number of the snapshot that you want to recover (there is one line for each snapshot, so you can easily match up number and date of each snapshot):

`# grep -r '<date>'  /mnt/@home-backup/.snapshots/*/info.xml`
```
...
/mnt/@home-backup/.snapshots/number/info.xml:  <date>2021-07-26 22:00:00</date>
...
```

> **Note:** The time zone for the date and time recorded in `info.xml` is [UTC](https://en.wikipedia.org/wiki/Coordinated_Universal_Time), so the time difference from local time must be taken into account.

Remember the `number`.

Create a new snapshot `@home` from snapshot number `number` to be restored.

```
# btrfs subvolume snapshot @home-backup/.snapshots/number/snapshot @home
```

Get the directory `.snapshots` back to the healthy subvolume, e.g. `@home`

```
# mv @home-backup/.snapshots @home/
```

If subvolid was used for the `/home` mount entry option in [fstab](Fstab.md), instead of `/path/to/subvolume`, change subvolid in the `/mnt/@/etc/fstab` file (assuming that `@` is the subvolume that is mounted as `/` in the system) to the new subvolid that can be found with `btrfs subvolume list /mnt | grep @home$`.

Reboot.

Check if your system is working as intended, the delete the old/broken snapshot (e.g. `@home-backup`) if desired. You should check if it contains useful data that you can get back.

#### Restore a home directory using srt

[srt](https://github.com/openSUSE/snapper/blob/master/scripts/srt.sh) is the Snapper snapshot restore tool. If you have created a subvolume for each users home directory and you have configured your users `.snapshots` directory and your users snapper profile as described in [srt-README.md](https://github.com/openSUSE/snapper/blob/master/scripts/srt-README.md) you can quickly and easily restore snapper snapshots of users home directories using a dialog TUI interface.

### Delete a snapshot

To delete a snapshot number `N` do:

```
# snapper -c config delete N
```

Multiple snapshots can be deleted at one time. For example, to delete snapshots 65 and 70 of the root configuration do:

```
# snapper -c root delete 65 70
```

To delete a range of snapshots, in this example between snapshots 65 and 70 of the root configuration do:

```
# snapper -c root delete 65-70
```

To free the space used by the snapshot(s) immediately, use `--sync`:

```
# snapper -c root delete --sync 65
```

To delete all snapshots, the `.snapshots` subvol and the snapper configuration files for a configuration:

```
# snapper -c config delete-config 
```

> **Note:** When deleting a pre snapshot, you should always delete its corresponding post snapshot and vice versa.

### Access for non-root users

Each config is created with the root user, and by default, only root can see and access it.

To be able to list the snapshots for a given config for a specific user, simply change the value of `ALLOW_USERS` in your `/etc/snapper/configs/config` file. You should now be able to run `snapper -c config list` as a normal user.

Eventually, you want to be able to browse the `.snapshots` directory with a user, but the owner of this directory must stay root. Therefore, you should change the group owner by a group containing the user you are interested in, such as `users` for example:

```
# chmod a+rx .snapshots
# chown :users .snapshots
```

## Tips and tricks

### Using Snapper as regular user

To enable a regular user to use snapper (e.g. for `/home` snapshots), you can use the `SYNC_ACL` option.

> **Note:** Make sure Access Control Lists are [enabled](Access_Control_Lists.md#enable-acl).

```
# snapper -c home_user create-config /home/user
# snapper -c home_user set-config "ALLOW_USERS=user" SYNC_ACL="yes"
```

See [\[4\]](https://documentation.suse.com/sles/15/html/SLES-all/cha-snapper.html#sec-snapper-config-user)

### Wrapping pacman transactions in snapshots

There are a couple of packages used for automatically creating snapshots upon a pacman transaction:

- **snap-pac** — Makes pacman automatically use snapper to create [pre/post snapshots](Snapper.md#prepost-snapshots) like openSUSE's YaST. Uses [pacman hooks](https://wiki.archlinux.org/title/Pacman#Hooks).
  <https://github.com/wesbarnett/snap-pac> || [snap-pac](https://archlinux.org/packages/?name=snap-pac)

- **grub-btrfs** — Includes a daemon (*grub-btrfsd*) that can be enabled via *systemctl* to look for new snapshots and automatically includes them in the [GRUB](GRUB.md) menu. For that daemon to work you need to install the optional dependency [inotify-tools](https://archlinux.org/packages/?name=inotify-tools)
  <https://github.com/Antynea/grub-btrfs> || [grub-btrfs](https://archlinux.org/packages/?name=grub-btrfs)

- **snap-pac-grub** — Additionally updates [GRUB](GRUB.md) entries for [grub-btrfs](https://archlinux.org/packages/?name=grub-btrfs) after [snap-pac](https://archlinux.org/packages/?name=snap-pac) made the snapshots. Also uses [pacman hooks](https://wiki.archlinux.org/title/Pacman#Hooks).
  <https://github.com/maximbaz/snap-pac-grub> || [snap-pac-grub](https://aur.archlinux.org/packages/snap-pac-grub/) (AUR)

- **refind-btrfs** — Adds entries to [rEFInd](REFInd.md) after [snap-pac](https://archlinux.org/packages/?name=snap-pac) made the snapshots.
  <https://github.com/Venom1991/refind-btrfs> || [refind-btrfs](https://aur.archlinux.org/packages/refind-btrfs/) (AUR)

- **snp** — Wraps any shell command in a snapper pre-post snapshot (e.g. `snp pacman -Syu`), with better output than the native `--command` option of snapper (see [#Pre/post snapshots](Snapper.md#prepost-snapshots)).
  <https://gist.github.com/erikw/5229436> || [snp](https://aur.archlinux.org/packages/snp/) (AUR)

- **limine-snapper-sync** — Adds snapper entries to [Limine](Limine.md) [boot loader](Arch_boot_process.md#boot-loader) after [snap-pac](https://archlinux.org/packages/?name=snap-pac) made the snapshots.
  <https://gitlab.com/Zesko/limine-snapper-sync> || [limine-snapper-sync](https://aur.archlinux.org/packages/limine-snapper-sync/) (AUR) (See [Limine#Snapper snapshot integration for Btrfs](Limine.md#snapper-snapshot-integration-for-btrfs) for details.)

#### Booting into read-only snapshots

Users who rely on [grub-btrfs](https://archlinux.org/packages/?name=grub-btrfs) or [snap-pac-grub](https://aur.archlinux.org/packages/snap-pac-grub/) (AUR) or [limine-snapper-sync](https://aur.archlinux.org/packages/limine-snapper-sync/) (AUR) should note that by default, Snapper's snapshots are read-only, and there are some inherent difficulties booting into read-only snapshots. Many services, such as a desktop manager, require a writable `/var` directory, and will fail to start when booted from a read-only snapshot.

To work around this, you can either make the snapshots writable, or use the developer-approved method of booting the snapshots with [overlay filesystem](Overlay_filesystem.md), causing the snapshot to behave similar to a live CD environment.

> **Note:** Any changes you make to files within this snapshot will not be saved, as the filesystem only exists within RAM.

To boot snapshots with overlayfs:

- Ensure [grub-btrfs](https://archlinux.org/packages/?name=grub-btrfs) is installed on your system.
- Add `grub-btrfs-overlayfs` to the end of the `HOOKS` array in `/etc/mkinitcpio.conf`. For example:
  ```
  HOOKS=(base udev autodetect microcode modconf kms keyboard keymap consolefont block filesystems fsck grub-btrfs-overlayfs)
  ```

  > **Note:** Because *grub-btrfs-overlayfs* only provides a [runtime hook](Mkinitcpio.md#runtime-hooks) and no systemd unit, it is **not** compatible with a systemd based initramfs. Make sure you use a [Busybox based initramfs](Mkinitcpio.md) instead. See [this GitHub issue](https://github.com/Antynea/grub-btrfs/issues/199) for more details.
- [Regenerate the initramfs](Mkinitcpio.md#image-creation-and-activation).

Further reading:

- [grub-btrfs README](https://github.com/Antynea/grub-btrfs/blob/master/initramfs/readme.md) (includes instructions for those who use [dracut](https://archlinux.org/packages/?name=dracut) instead of [mkinitcpio](https://archlinux.org/packages/?name=mkinitcpio))
- [Discussion on Github](https://github.com/Antynea/grub-btrfs/issues/92)

> **Tip:** Alternatively, you can boot into snapshots with the [Limine](Limine.md) boot loader. The integration between Snapper and Limine is provided by [limine-snapper-sync](https://aur.archlinux.org/packages/limine-snapper-sync/) (AUR), see [Limine#Snapper snapshot integration for Btrfs](Limine.md#snapper-snapshot-integration-for-btrfs) for details.

#### Backup non-Btrfs boot partition on pacman transactions

If your `/boot` partition is on a non Btrfs filesystem (e.g. an [ESP](EFI_system_partition.md)) you are not able to do snapper backups with it. See [System backup#Snapshots and /boot partition](System_backup.md#snapshots-and-boot-partition) to copy the boot partition automatically on a kernel update to your Btrfs root with a hook. This also plays nice together with [snap-pac](https://archlinux.org/packages/?name=snap-pac).

### Incremental backup to external drive

Some tools can use snapper to automate backups. See [Btrfs#Incremental backup to external drive](Btrfs/tips-and-tricks.md#incremental-backup-to-external-drive).

### Suggested filesystem layout

> **Note:** The following layout is intended *not* to be used with `snapper rollback`, but is intended to alleviate the inherent problems of [#Restoring / to its previous snapshot](Snapper.md#restoring--to-its-previous-snapshot). See this [this forum thread](https://bbs.archlinux.org/viewtopic.php?id=194491).

Here is a suggested file system layout for easily restoring the subvolume `@` that is mounted at root to a previous snapshot:

**Filesystem layout**

| Subvolume | Mountpoint |
|---|---|
| @ | / |
| @home | /home |
| @snapshots | /.snapshots |
| @var_log | /var/log |

```
subvolid=5
  |
  ├── @ -|
  |     contained directories:
  |       ├── /usr
  |       ├── /bin
  |       ├── /.snapshots
  |       ├── ...
  |
  ├── @home
  ├── @snapshots
  ├── @var_log
  └── @...
```

The subvolumes `@...` are mounted to any other directory that should have its own subvolume.

> **Note:**
> - When taking a snapshot of `@` (mounted at the root `/`), other subvolumes are not included in the snapshot. Even if a subvolume is nested below `@`, a snapshot of `@` will *not* include it. Create snapper configurations for additional subvolumes besides `@` of which you want to keep snapshots.
> - Due to a [Btrfs limitation](Btrfs/usage.md#swap-file), snapshotted volumes cannot contain [swap files](Swap.md#swap-file). Either put the swap file on another subvolume or create a [swap partition](Swap.md#swap-partition).

If you were to restore your system to a previous snapshots of `@`, these other subvolumes will remain unaffected. For example, this allows you to restore `@` to a previous snapshot while keeping your `/home` unchanged, because of the subvolume that is mounted at `/home`.

This layout allows the snapper utility to take regular snapshots of `/`, while at the same time making it easy to restore `/` from an Arch Live CD if it becomes unbootable.

In this scenario, after the initial setup, snapper needs no changes, and will work as expected.

> **Tip:**
> - Consider creating subvolumes for other directories that contain data you do not want to include in snapshots and rollbacks of the `@` subvolume, such as `/var/cache`, `/var/spool`, `/var/tmp`, `/var/lib/machines` ([systemd-nspawn](Systemd-nspawn.md)), `/var/lib/docker` ([Docker](Docker.md)), `/var/lib/postgres` ([PostgreSQL](PostgreSQL.md)), and other data directories under `/var/lib/`. It is up to you if you want to follow the *flat* layout or create nested subvolumes. On the other hand, the pacman database in `/var/lib/pacman` must stay on the root subvolume (`@`).
> - You can run Snapper on `@home` and any other subvolume to have separate snapshot and rollback capabilities for data.

#### Configuration of snapper and mount point

It is assumed that the subvolume `@` is mounted at root `/`. It is also assumed that `/.snapshots` is *not* mounted and does *not* exist as folder, this can be ensured by the commands:

```
# umount /.snapshots
# rm -r /.snapshots
```

Then [create a new configuration](Snapper.md#creating-a-new-configuration) for `/`. Snapper create-config automatically creates a subvolume `.snapshots` with the root subvolume `@` as its parent, that is not needed for the suggested filesystem layout, and can be deleted.

```
# btrfs subvolume delete /.snapshots
```

After deleting the subvolume, recreate the directory `/.snapshots`.

```
# mkdir /.snapshots
```

Now [mount](File_systems.md#mount-a-file-system) `@snapshots` to `/.snapshots`. For example, for a file system located on `/dev/sda1`:

```
# mount -o subvol=@snapshots /dev/sda1 /.snapshots
```

To make this mount permanent, add an entry to your [fstab](Fstab.md).

Or if you have an existing fstab entry remount the snapshot subvolume:

```
# mount -a
```

Give the folder `750` [permissions](File_permissions_and_attributes.md#numeric-method).

This will make all snapshots that snapper creates be stored outside of the `@` subvolume, so that `@` can easily be replaced anytime without losing the snapper snapshots.

#### Restoring / to its previous snapshot

To restore `/` using one of snapper's snapshots, first boot into a live Arch Linux USB/CD.

[Mount](File_systems.md#mount-a-file-system) the toplevel subvolume (subvolid=5). That is, omit any `subvolid` or `subvol` mount flags.

Find the number of the snapshot that you want to recover:

```
# grep -r '<date>' /mnt/@snapshots/*/info.xml
```

The output should look like so, there is one line for each snapshot, so you can easily match up number and date of each snapshot.

```
/mnt/@snapshots/number/info.xml:  <date>2021-07-26 22:00:00</date>
```

> **Note:** The time zone for the date and time recorded in `info.xml` is [UTC](https://en.wikipedia.org/wiki/Coordinated_Universal_Time), so the time difference from local time must be taken into account.

Remember the `number`.

Now, move `@` to another location (*e.g.* `/@.broken`) to save a copy of the current system. Alternatively, simply delete `@` using `btrfs subvolume delete /mnt/@`.

Create a read-write snapshot of the read-only snapshot snapper took:

```
# btrfs subvolume snapshot /mnt/@snapshots/number/snapshot /mnt/@
```

Where `number` is the number of the snapper snapshot you wish to restore.

If subvolid was used for the `/` mount entry option in [fstab](Fstab.md), instead of `/path/to/subvolume`, change subvolid in the `/mnt/@/etc/fstab` file to the new subvolid that can be found with `btrfs subvolume list /mnt | grep @$`. Also change the boot loader configuration such as `refind_linux.conf`, if it contains the subvolid.

Finally, unmount the top-level subvolume (ID=5), then [mount](Btrfs/configuring-the-file-system.md#mounting-subvolumes) `@` to `/mnt` and your [ESP](EFI_system_partition.md) or boot partition to the appropriate mount point. [Change root](Chroot.md) to your restored snapshot in order to [regenerate your initramfs image](Mkinitcpio.md#manual-generation).

Your `/` has now been restored to the previous snapshot. Now just simply reboot.

> **Tip:** You can also use the automatic rollback tool made for this layout: [snapper-rollback](https://aur.archlinux.org/packages/snapper-rollback/) (AUR). Edit the config file at `/etc/snapper-rollback.conf` to match your system.

#### Restoring other subvolumes to their previous snapshot

See [#Restore snapshot](Snapper.md#restore-snapshot).

### Deleting files from snapshots

If you want to delete a specific file or folder from past snapshots without deleting the snapshots themselves, [snappers](https://aur.archlinux.org/packages/snappers/) (AUR) is a script that adds this functionality to Snapper. This script can also be used to manipulate past snapshots in a number of other ways that Snapper does not currently support.

If you want to remove a file without using an extra script, you just need to [make your snapshot subvolume read-write](https://unix.stackexchange.com/a/149933), which you can do with:

```
# btrfs property set /path/to/.snapshots/<snapshot_num>/snapshot ro false
```

Verify that `ro=false`:

```
# btrfs property get /path/to/.snapshots/<snapshot_num>/snapshot
ro=false
```

You can now modify files in `/path/to/.snapshots/<snapshot_num>/snapshot` like normal. You can use a shell loop to work on your snapshots in bulk.

### Preventing slowdowns

Keeping many snapshots for a large timeframe on a busy filesystem like `/`, where many system updates happen over time, can cause serious slowdowns. You can prevent it by:

- [Creating](Btrfs/configuring-the-file-system.md#creating-a-subvolume) subvolumes for things that are not worth being snapshotted, like `/var/cache/pacman/pkg`, `/var/abs`, `/var/tmp`, and `/srv`.
- Editing the default settings for hourly/daily/monthly/yearly snapshots when using [#Automatic timeline snapshots](Snapper.md#automatic-timeline-snapshots).

#### updatedb

By default, `updatedb` (see [locate](Locate.md)) will also index the `.snapshots` directory created by snapper, which can cause serious slowdown and excessive memory usage if you have many snapshots. You can prevent `updatedb` from indexing over it by editing:

`/etc/updatedb.conf`
```
PRUNENAMES = ".snapshots"
```

#### Disable quota groups

There are reports of significant slow downs being caused by quota groups, if for instance `snapper ls` takes many minutes to return a result this could be the cause. See [\[5\]](https://www.reddit.com/r/btrfs/comments/fmucrq/btrfs_snapshots_make_entire_system_lag_cpu_usage/).

To determine whether or not quota groups are enabled use the following command:

```
# btrfs qgroup show /
```

Quota groups can then be disabled with:

```
# btrfs quota disable /
```

#### Count the number of snapshots

If disabling quota groups did not help with slow down, it may be helpful to count the number of snapshots, this can be done with:

```
# btrfs subvolume list -s / | wc -l
```

### Create subvolumes for user data and logs

It is recommended to store directories on their own subvolume, rather than the root subvolume `/`, if they contain user data e.g. emails, or logs. That way if a snapshot of `/` is restored, user data and logs will not also be reverted to the previous state. A separate timeline of snapshots can be maintained for user data. It is not recommended to create snapshots of logs in `/var/log`. This makes it easier to troubleshoot.

Directories can also be skipped during a restore using [#Filter configuration](Snapper.md#filter-configuration). See the [SLES documentation for examples and reasons to skip certain paths](https://documentation.suse.com/sles/12-SP5/html/SLES-all/cha-snapper.html#snapper-dir-excludes).

### Cleanup based on disk usage

> **This article or section needs expansion.** **Reason:** See [\[6\]](http://snapper.io/2016/05/18/space-aware-cleanup.html) for ideas. (Discuss in [Talk:Snapper](https://wiki.archlinux.org/title/Talk:Snapper))

## Troubleshooting

### Snapper logs

Snapper writes all activity to `/var/log/snapper.log` - check this file first if you think something goes wrong.

If you have issues with hourly/daily/weekly snapshots, the most common cause for this so far has been that the cronie service (or whatever cron daemon you are using) was not running.

### IO error

If you get an 'IO Error' when trying to create a snapshot please make sure that the [.snapshots](https://bbs.archlinux.org/viewtopic.php?id=164404) directory associated to the subvolume you are trying to snapshot is a subvolume by itself.

Another possible cause is that .snapshots directory does not have root as an owner (You will find `Btrfs.cc(openInfosDir):219 - .snapshots must have owner root` in the `/var/log/snapper.log`).

### Orphaned snapshots causing wasted disk space

It is possible for snapshots to get 'lost', where they still exist on disk but are not tracked by snapper. This can result in a large amount of wasted, unaccounted-for disk space. To check for this, compare the output of

```
# snapper -c <config> list
```

to

```
# btrfs subvolume list -o <parent subvolume>/.snapshots 
```

Any subvolume in the second list which is not present in the first is an orphan and can be [deleted](Btrfs/configuring-the-file-system.md#deleting-a-subvolume) manually.

## See also

- [Snapper homepage](http://snapper.io/)
- [openSUSE Snapper portal](https://en.opensuse.org/Portal:Snapper)
- [Btrfs homepage](https://btrfs.readthedocs.io)
- [Linux.com: Snapper: SUSE's Ultimate Btrfs Snapshot Manager](https://web.archive.org/web/20160327174528/https://www.linux.com/news/enterprise/systems-management/878490-snapper-suses-ultimate-btrfs-snapshot-manager/)
