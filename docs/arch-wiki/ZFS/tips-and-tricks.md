---
title: "ZFS: Tips and tricks"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/ZFS#Tips_and_tricks"
license: "GFDL-1.3-or-later"
categories: ["File systems", "Oracle"]
revision: 884341
updated: "2026-09-04"
part_of: "ZFS.md"
---

# ZFS: Tips and tricks

> **This article or section is a candidate for moving to [ZFS/Virtual disks](Virtual_disks.md).** **Notes:** [ZFS/Virtual disks](Virtual_disks.md) is going to be renamed to "ZFS/Examples". Considering the size and related nature of this section, it makes sense to move this section content to "ZFS/Examples". (Discuss in [Talk:ZFS/Virtual disks#Rename this article (once again)](https://wiki.archlinux.org/title/Talk:ZFS/Virtual_disks#Rename_this_article_%28once_again%29))

## Create an Archiso image with ZFS support

> **This article or section is a candidate for merging with [Install Arch Linux on ZFS#Create a custom ISO](https://wiki.archlinux.org/title/Install_Arch_Linux_on_ZFS#Create_a_custom_ISO).** **Notes:** Duplicated content was resurrected. (Discuss in [Talk:ZFS#Moving "#Create an Archiso image with ZFS support"](https://wiki.archlinux.org/title/Talk:ZFS#Moving_%22%23Create_an_Archiso_image_with_ZFS_support%22))

Follow the [Archiso](https://wiki.archlinux.org/title/Archiso) steps for creating a fully functional Arch Linux live CD/DVD/USB image. To include ZFS support in the image, you can either build your choice of PKGBUILDs from the AUR or include prebuilt packages from one of the [unofficial user repositories](https://wiki.archlinux.org/title/Unofficial_user_repositories).

### Using self-built ZFS packages from the AUR

Build the ZFS packages you want by following the [normal procedures](https://wiki.archlinux.org/title/Arch_User_Repository#Build_the_package). If you are unsure, [zfs-dkms](https://aur.archlinux.org/packages/zfs-dkms/) (AUR) and [zfs-utils](https://aur.archlinux.org/packages/zfs-utils/) (AUR) are likely to be compatible with the widest range of other modifications to the Archiso image you may wish to perform. Proceed to set up [a custom local repository](https://wiki.archlinux.org/title/Pacman/Tips_and_tricks#Custom_local_repository). [Include the resulting repository](https://wiki.archlinux.org/title/Archiso#Custom_local_repository) in the Pacman configuration of your new profile.

Include the built packages in the list of packages to be installed. The example below presumes you want to include the [libunwind](https://archlinux.org/packages/?name=libunwind),[zfs-dkms](https://aur.archlinux.org/packages/zfs-dkms/) (AUR), and [zfs-utils](https://aur.archlinux.org/packages/zfs-utils/) (AUR) packages.

`packages.x86_64`
```
...
libunwind
zfs-dkms
zfs-utils
```

If you include any [DKMS](../Dynamic_Kernel_Module_Support.md) packages, make sure you also include headers for any kernels you are including in the ISO (for example, for the default [linux](https://archlinux.org/packages/?name=linux) kernel this would be [linux-headers](https://archlinux.org/packages/?name=linux-headers). Other kernels have their own respective headers packages).

### Using the archzfs unofficial user repository

Add the [ArchZFS](https://wiki.archlinux.org/title/Unofficial_user_repositories#ArchZFS) unofficial user repository to `pacman.conf` in your new Archiso profile.

Add the `archzfs` group to the list of packages to be installed (the `archzfs` repository provides packages for the x86_64 architecture only) as well as required dependencies.

`packages.x86_64`
```
...
linux-headers-lts
zfs-utils
zfs-dkms
```

> **Note:**
> - If you are using the `archzfs` repository, you can use the provided `zfs-utils` and `zfs-dkms` for installation media creation simplicity.
> - If you later have problems running modprobe zfs, you should include the linux-headers in the packages.x86_64.

### Finishing up

Regardless of where you source your ZFS packages from, you should finish by [building the ISO](https://wiki.archlinux.org/title/Archiso#Build_the_ISO).

## Automatic snapshots

### zrepl

The [zrepl](https://aur.archlinux.org/packages/zrepl/) (AUR) package provides a ZFS automatic replication service, which could also be used as a snapshotting service much like [snapper](../Snapper.md).

For details on how to configure the zrepl daemon, see the zrepl [documentation](https://zrepl.github.io/). The configuration file should be located at `/etc/zrepl/zrepl.yml`. Then, run `zrepl configcheck` to make sure that the syntax of the config file is correct. Finally, enable `zrepl.service`.

### sanoid

[sanoid](https://aur.archlinux.org/packages/sanoid/) (AUR) is a policy-driven tool for taking snapshots. Sanoid also includes `syncoid`, which is for replicating snapshots. It comes with systemd services and a timer.

Sanoid only prunes snapshots on the local system. To prune snapshots on the remote system, run sanoid there as well with prune options. Either use the `--prune-snapshots` command line option or use the `--cron` command line option together with the `autoprune = yes` and `autosnap = no` configuration options.

### ZFS Automatic Snapshot Service for Linux

> **This article or section is being considered for removal.** **Reason:** [zfs-auto-snapshot-git](https://aur.archlinux.org/packages/zfs-auto-snapshot-git/) (AUR) has not seen any updates since 2019, and the functionality is extremely limited. You are advised to switch to a newer tool like [zrepl](https://aur.archlinux.org/packages/zrepl/) (AUR). (Discuss in [Talk:ZFS#Automatic snapshots](https://wiki.archlinux.org/title/Talk:ZFS#Automatic_snapshots))

The [zfs-auto-snapshot-git](https://aur.archlinux.org/packages/zfs-auto-snapshot-git/) (AUR) package provides a shell script to automate the management of snapshots, with each named by date and label (hourly, daily, etc), giving quick and convenient snapshotting of all ZFS datasets. The package also installs cron tasks for quarter-hourly, hourly, daily, weekly, and monthly snapshots. Optionally adjust the `--keep parameter` from the defaults depending on how far back the snapshots are to go (the monthly script by default keeps data for up to a year).

To prevent a dataset from being snapshotted at all, set `com.sun:auto-snapshot=false` on it. Likewise, set more fine-grained control as well by label, if, for example, no monthlies are to be kept on a snapshot, for example, set `com.sun:auto-snapshot:monthly=false`.

> **Note:** zfs-auto-snapshot-git will not create snapshots during [scrubbing](tuning.md#scrubbing). It is possible to override this by [editing provided systemd unit](../Systemd.md#editing-provided-units) and removing `--skip-scrub` from `ExecStart` line. Consequences not known, someone please edit.

Once the package has been installed, [enable and start the selected timers](../Systemd/Timers.md) (`zfs-auto-snapshot-{frequent,daily,weekly,monthly}.timer`).

## Creating a share

ZFS has support for sharing a file system over the [Network File System](https://en.wikipedia.org/wiki/Network_File_System) (NFS) or [Server Message Block](https://en.wikipedia.org/wiki/Server_Message_Block) (SMB) protocols.

One potential benefit of using the ZFS primitives to manage [NFS](../NFS.md) and [Samba](../Samba.md) is the ability to [automatically restore shares](https://discourse.practicalzfs.com/t/integrated-sharesmb-vs-native-samba-share/860/2) from a source system on a target system after replication.

> **Note:** The file system [zfsprops(7) § mountpoint](https://openzfs.github.io/openzfs-docs/man/master/7/zfsprops.7.html#mountpoint) property must not be set to `legacy` or `none`, see also [zfsconcepts(7) § Mount Points](https://openzfs.github.io/openzfs-docs/man/master/7/zfsconcepts.7.html#Mount_Points).

### NFS

Make sure [NFS](../NFS.md) has been installed and configured. The `nfs-server.service` and `zfs-share.service` services should be [started](../Help/Reading.md#control-of-systemd-units).

> **Note:** There is no need to edit the `/etc/exports` file.

To make a pool available on the network:

```
# zfs set sharenfs=on nameofzpool
```

To make a dataset available on the network:

```
# zfs set sharenfs=on nameofzpool/nameofdataset
```

To enable read/write access for a specific ip-range(s):

```
# zfs set sharenfs="rw=@192.168.1.100/24,rw=@10.0.0.0/24" nameofzpool/nameofdataset
```

To check if the dataset is exported successfully:

`` # showmount -e `hostname` ``
```
Export list for hostname:
/path/of/dataset 192.168.1.100/24
```

To view the current loaded exports state in more detail, use:

`# exportfs -v`
```
/path/of/dataset
    192.168.1.100/24(sync,wdelay,hide,no_subtree_check,mountpoint,sec=sys,rw,secure,no_root_squash,no_all_squash)
```

To view the current NFS share list by ZFS:

```
# zfs get sharenfs
```

> **Note:** ZFS [does not](https://github.com/openzfs/zfs/issues/11159#issuecomment-722618279) support all NFS options and [has](https://github.com/openzfs/zfs/issues/11159#issuecomment-1027200514) some glitches. Consider using [exportfs(8) § Exporting Directories](https://man.archlinux.org/man/exportfs.8#Exporting_Directories) instead.

### SMB

When sharing through SMB, using `usershares` in `/etc/samba/smb.conf` will allow ZFS to setup and create the shares. See [Samba#Enable Usershares](../Samba.md#enable-usershares) for details.

`/etc/samba/smb.conf`
```
[global]
    usershare path = /var/lib/samba/usershares
    usershare max shares = 100
    usershare allow guests = yes
    usershare owner only = no
```

> **The factual accuracy of this article or section is disputed.** **Reason:** Following [Template:Note](https://wiki.archlinux.org/title/Template:Note) was originated in [Special:Diff/800050](https://wiki.archlinux.org/title/Special:Diff/800050) with no explanation why "the `usershare` path must be `/var/lib/samba/usershares`". Could you give a link to an appropriate issue or discussion? (Discuss in [Talk:ZFS](https://wiki.archlinux.org/title/Talk:ZFS))

> **Note:** The `usershare` path must be `/var/lib/samba/usershares`.

Create and set permissions on the user directory as root:

```
# mkdir /var/lib/samba/usershares
# chmod +t /var/lib/samba/usershares
```

To make a pool available on the network:

```
# zfs set sharesmb=on nameofzpool
```

To make a dataset available on the network:

```
# zfs set sharesmb=on nameofzpool/nameofdataset
```

To check if the dataset is exported successfully:

`# smbclient -L localhost -U%`
```
        Sharename       Type      Comment
        ---------       ----      -------
        IPC$            IPC       IPC Service (SMB Server Name)
        nameofzpool_nameofdataset        Disk      Comment: path/of/dataset
SMB1 disabled -- no workgroup available
```

To view the current SMB share list by ZFS:

```
# zfs get sharesmb
```

> **Note:** SMB functionality is very [limited](https://github.com/openzfs/zfs/issues/1182)—the only supported [zfsprops(7) § sharesmb](https://openzfs.github.io/openzfs-docs/man/master/7/zfsprops.7.html#sharesmb) property options are `on` and `off`. Consider using [Samba server](../Samba.md#server) itself instead.

## Encryption in ZFS using dm-crypt

Before [OpenZFS version 0.8.0](https://github.com/openzfs/zfs/releases/tag/zfs-0.8.0), ZFS did not support encryption directly (See [#Native encryption](datasets.md#native-encryption)). Instead, zpools can be created on [dm-crypt](../Dm-crypt.md) block devices. Since the zpool is created on the plain-text abstraction, it is possible to have the data encrypted while having all the advantages of ZFS like deduplication, compression, and data robustness. Furthermore, utilizing dm-crypt will encrypt the zpools metadata, which the native encryption can inherently not provide. See also [zfs load-key(8) § Encryption](https://openzfs.github.io/openzfs-docs/man/master/8/zfs-load-key.8.html#Encryption).

dm-crypt, possibly via LUKS, creates devices in `/dev/mapper` and their name is fixed. So you just need to change `zpool create` commands to point to that names. The idea is configuring the system to create the `/dev/mapper` block devices and import the zpools from there. Since zpools can be created in multiple devices (raid, mirroring, striping, ...), it is important all the devices are encrypted otherwise the protection might be partially lost.

For example, an encrypted zpool can be created using plain dm-crypt (without LUKS) with:

```
# cryptsetup open --type=plain --hash=sha256 --cipher=aes-xts-plain64 --offset=0 \
             --key-file=/dev/sdZ --key-size=512 /dev/sdX enc
# zpool create zroot /dev/mapper/enc
```

In the case of a root filesystem pool, the `mkinitcpio.conf` HOOKS line will enable the keyboard for the password, create the devices, and load the pools. It will contain something like:

```
HOOKS=(... keyboard encrypt zfs ...)
```

Since the `/dev/mapper/enc` name is fixed no import errors will occur.

Creating encrypted zpools works fine. But if you need encrypted directories, for example to protect your users' homes, ZFS loses some functionality.

ZFS will see the encrypted data, not the plain-text abstraction, so compression and deduplication will not work. The reason is that encrypted data has always high entropy making compression ineffective and even from the same input you get different output (thanks to salting) making deduplication impossible. To reduce the unnecessary overhead it is possible to create a sub-filesystem for each encrypted directory and use [eCryptfs](../ECryptfs.md) on it.

For example to have an encrypted home: (the two passwords, encryption and login, must be the same)

```
# zfs create -o compression=off -o dedup=off -o mountpoint=/home/<username> <zpool>/<username>
# useradd -m <username>
# passwd <username>
# ecryptfs-migrate-home -u <username>
<log in user and complete the procedure with ecryptfs-unwrap-passphrase>
```

## Emergency chroot repair with ArchZFS

To get into the ZFS filesystem from live system for maintenance, there are two options:

1. Build custom archiso with ZFS as described in [#Create an Archiso image with ZFS support](tips-and-tricks.md#create-an-archiso-image-with-zfs-support).
2. Boot the latest official archiso and bring up the network. Then enable [ArchZFS](https://wiki.archlinux.org/title/Unofficial_user_repositories#ArchZFS) repository inside the live system as usual, sync the pacman package database and install the *archzfs-archiso-linux* package.

To start the recovery, load the ZFS kernel modules:

```
# modprobe zfs
```

Import the pool:

```
# zpool import -a -R /mnt
```

Mount the boot partition and EFI system partition (if any):

```
# mount /dev/sda2 /mnt/boot
# mount /dev/sda1 /mnt/efi
```

Chroot into the ZFS filesystem:

```
# arch-chroot -S /mnt
```

Check the kernel version:

```
# pacman -Qi linux
# uname -r
```

uname will show the kernel version of the archiso. If they are different, run depmod (in the chroot) with the correct kernel version of the chroot installation:

```
# depmod -a 3.6.9-1-ARCH (version gathered from pacman -Qi linux but using the matching kernel modules directory name under the chroot's /lib/modules)
```

This will load the correct kernel modules for the kernel version installed in the chroot installation.

[Regenerate the initramfs](../Mkinitcpio.md#image-creation-and-activation). There should be no errors.

## Bind mount

Here a bind mount from /mnt/zfspool to /srv/nfs4/music is created. The configuration ensures that the zfs pool is ready before the bind mount is created.

### fstab

See [systemd.mount(5)](https://man.archlinux.org/man/systemd.mount.5) for more information on how systemd converts fstab into mount unit files with [systemd-fstab-generator(8)](https://man.archlinux.org/man/systemd-fstab-generator.8).

`/etc/fstab`
```
/mnt/zfspool		/srv/nfs4/music		none	bind,defaults,nofail,x-systemd.requires=zfs-mount.service	0 0
```

## Monitoring / Mailing on Events

See [ZED: The ZFS Event Daemon](https://ramsdenj.com/2016/08/29/arch-linux-on-zfs-part-3-followup.html) for more information.

An email forwarder, such as [S-nail](../S-nail.md), is required to accomplish this. Test it to be sure it is working correctly.

Uncomment the following in the configuration file:

`/etc/zfs/zed.d/zed.rc`
```
 ZED_EMAIL_ADDR="root"
 ZED_EMAIL_PROG="mailx"
 ZED_NOTIFY_VERBOSE=0
 ZED_EMAIL_OPTS="-s '@SUBJECT@' @ADDRESS@"
```

Update 'root' in `ZED_EMAIL_ADDR="root"` to the email address you want to receive notifications at.

If you are keeping your mailrc in your home directory, you can tell mail to get it from there by setting `MAILRC`:

`/etc/zfs/zed.d/zed.rc`
```
export MAILRC=/home/<user>/.mailrc
```

This works because ZED sources this file, so `mailx` sees this environment variable.

If you want to receive an email no matter the state of your pool, you will want to set `ZED_NOTIFY_VERBOSE=1`. You will need to do this temporary to test.

[Start](../Help/Reading.md#control-of-systemd-units) and [enable](../Help/Reading.md#control-of-systemd-units) `zfs-zed.service`.

With `ZED_NOTIFY_VERBOSE=1`, you can test by running a scrub as root: `zpool scrub <pool-name>`.

## Wrap shell commands in pre & post snapshots

Since it is so cheap to make a snapshot, we can use this as a measure of security for sensitive commands such as system and package upgrades. If we make a snapshot before, and one after, we can later diff these snapshots to find out what changed on the filesystem after the command executed. Furthermore we can also rollback in case the outcome was not desired.

### znp

E.g.:

```
# zfs snapshot -r zroot@pre
# pacman -Syu
# zfs snapshot -r zroot@post
# zfs diff zroot@pre zroot@post 
# zfs rollback zroot@pre
```

A utility that automates the creation of pre and post snapshots around a shell command is [znp](https://gist.github.com/erikw/eeec35be33e847c211acd886ffb145d5).

E.g.:

```
# znp pacman -Syu
# znp find / -name "something*" -delete
```

and you would get snapshots created before and after the supplied command, and also output of the commands logged to file for future reference so we know what command created the diff seen in a pair of pre/post snapshots.

## Remote unlocking of ZFS encrypted root

> **Note:** This section used to recommend the [mkinitcpio-netconf](https://archlinux.org/packages/?name=mkinitcpio-netconf), [mkinitcpio-dropbear](https://archlinux.org/packages/?name=mkinitcpio-dropbear) and [mkinitcpio-tinyssh](https://archlinux.org/packages/?name=mkinitcpio-tinyssh) packages but no longer does so as they are unmaintained. See [this discussion](https://wiki.archlinux.org/title/Talk:Dm-crypt/Specialties#Recommending_a_fork_should_not_be_a_warning) for more info.

The `zfsencryptssh` hook for unlocking natively-encrypted ZFS datasets via SSH is provided by both `archzfs` (see [PR #261](https://github.com/archzfs/archzfs/pull/261)) and the [zfs-utils](https://aur.archlinux.org/packages/zfs-utils/) (AUR) package. This section describes how to use this hook, and is largely based on [dm-crypt/Specialties#Busybox based initramfs (built with mkinitcpio)](../Dm-crypt/Specialties.md#busybox-based-initramfs-built-with-mkinitcpio).

For busybox based initramfs the [mkinitcpio-extras](https://aur.archlinux.org/packages/mkinitcpio-extras/) (AUR) package provides the `dropbear`, `tinyssh` and `netconf` hooks needed for network connectivity and SSH access during the boot process. After installing the package, check its optional dependencies and manually [install](../Help/Reading.md#installation-of-packages) those required by the hooks you plan to use. E.g. to use the `netconf` and `dropbear` hooks, you have to install [mkinitcpio-nfs-utils](https://archlinux.org/packages/?name=mkinitcpio-nfs-utils) and [dropbear](https://archlinux.org/packages/?name=dropbear).

1. If you don't have an SSH key pair yet, [generate one](../SSH_keys.md#generating-an-ssh-key-pair) on the client system (the one which will be used to unlock the remote machine).

   > **Note:** `tinyssh` only supports [Ed25519](../SSH_keys.md#ed25519) and [ECDSA](../SSH_keys.md#ecdsa) key types without passphrase.
2. Add your SSH public key(s) or copy an existing `~/.ssh/authorized_keys` file to the remote machine's `/etc/dropbear/root_key` or `/etc/tinyssh/root_key` file.

   > **Tip:** Remember to [regenerate the initramfs](../Mkinitcpio.md#image-creation-and-activation) whenever you add or remove keys from the `root_key` file.
3. Add the `<netconf> <dropbear or tinyssh> zfsencryptssh` hooks to the [HOOKS](../Mkinitcpio.md#hooks) array in `/etc/mkinitcpio.conf`, before the `zfs` hook:
   ```
   HOOKS=(... netconf <tinyssh>|<dropbear> zfsencryptssh zfs ...)
   ```

   Then [regenerate the initramfs](../Mkinitcpio.md#image-creation-and-activation).
4. Add the `ip=` [kernel parameter](../Kernel_parameters.md) to your boot loader configuration. E.g. if you use DHCP for network configuration:
   ```
   ip=dhcp
   ```

   The hook will wait up to 120 seconds for a response from the DHCP server. This can be adjusted with the `netconf_timeout=` [kernel parameter](../Kernel_parameters.md). Alternatively, configure a static IP:
   ```
   ip=192.168.1.1:::::eth0:none
   ```

   You can also specify the subnet mask and gateway if necessary:
   ```
   ip=192.168.1.1::192.168.1.254:255.255.255.0::eth0:none
   ```

   The `ip=` parameter supports many more options, e.g configuring multiple interfaces, etc. For more info see the hook's documentation:
   ```
   # mkinitcpio -H netconf
   ```

   The examples above assume an Ethernet connection. If using Wi-Fi instead, [install](../Help/Reading.md#installation-of-packages) the [mkinitcpio-wifi](https://aur.archlinux.org/packages/mkinitcpio-wifi/) (AUR) package and create a *wpa_supplicant* configuration:
   ```
   wpa_passphrase "ESSID" "passphrase" > /etc/wpa_supplicant/initcpio.conf
   ```

   Then add the `wifi` hook before `netconf` in `/etc/mkinitcpio.conf`, make sure your Wi-Fi related modules are in the [MODULES](../Mkinitcpio.md#modules) array, and use `ip=:::::wlan0:dhcp` as the kernel parameter.

   > **Note:**
   > - Keep in mind to use kernel device names for the network interface (e.g. `eth0`) and not [udev](../Udev.md)'s names (e.g. `enp1s0`), as those aren't available during early userspace. Use [dmesg](../Core_utilities.md#essentials) to find the kernel device name.
   > - It may be necessary to add the module for your [ethernet](../Network_configuration/Ethernet.md#device-driver) or [wireless](../Network_configuration/Wireless/device-driver.md) network card to the [MODULES](../Mkinitcpio.md#modules) array.
   > - Don't forget to update the configuration of your [boot loader](../Arch_boot_process.md#boot-loader) after making any changes to kernel parameters.
5. Restart the remote system and [ssh to it](../OpenSSH/client-usage.md) on port 222 as the `root` user. The SSH server in the initramfs generates its own set of host keys and listens on a non-standard port by default to allow your SSH client to verify a separate set of host keys for the initramfs and the main SSH server. Reusing host keys from the main SSH server isn't recommended as the initramfs image may be world-readable which would expose them and make the system vulnerable to MITM attacks. Both the listening port and the host key types can be configured, see the hook documentation for details (`mkinitcpio -H dropbear` or `mkinitcpio -H tinyssh`). You will be prompted for the passphrase to unlock the encrypted pool. After unlocking, the system will complete its boot process and you can ssh to it [as you normally would](../OpenSSH/client-usage.md).

## Enabling bclone support

To use `cp --reflink` and other commands needing bclone support, it is necessary to upgrade the *feature flags* if coming from a version prior to 2.2.2. This will allow the pool to have support for bclone. This is done with `zpool upgrade`, if the status of the pool show this is possible.

It is also required to enable a module parameter, otherwise userspace apps will not be able to use this feature. You can do this by putting this into `/etc/modprobe.d/zfs.conf`:

`/etc/modprobe.d/zfs.conf`
```
options zfs zfs_bclone_enabled=1
```

Check that is working, and how much space is being saved with the command: `zpool get all POOLNAME | grep clon`
