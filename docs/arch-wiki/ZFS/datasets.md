---
title: "ZFS: Datasets"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/ZFS#Datasets"
license: "GFDL-1.3-or-later"
categories: ["File systems", "Oracle"]
revision: 884341
updated: "2026-09-04"
part_of: "ZFS.md"
---

# ZFS: Datasets

Users can optionally create a dataset under the zpool as opposed to manually creating directories under the zpool. Datasets allow for an increased level of control (quotas for example) in addition to snapshots. To be able to create and mount a dataset, a directory of the same name must not pre-exist in the zpool. To create a dataset, use:

```
# zfs create <nameofzpool>/<nameofdataset>
```

It is then possible to apply ZFS specific attributes to the dataset. For example, one could assign a quota limit to a specific directory within a dataset:

```
# zfs set quota=20G <nameofzpool>/<nameofdataset>/<directory>
```

To see all the commands available in ZFS, see [zfs(8)](https://openzfs.github.io/openzfs-docs/man/master/8/zfs.8.html) and [zpool(8)](https://openzfs.github.io/openzfs-docs/man/master/8/zpool.8.html).

## Native encryption

ZFS offers the following supported encryption options: `aes-128-ccm`, `aes-192-ccm`, `aes-256-ccm`, `aes-128-gcm`, `aes-192-gcm` and `aes-256-gcm`. When encryption is set to `on`, `aes-256-gcm` will be used. See [zfs load-key(8) § Encryption](https://openzfs.github.io/openzfs-docs/man/master/8/zfs-load-key.8.html#Encryption) for a description of the native encryption, including limitations.

The following keyformats are supported: `passphrase`, `raw`, `hex`.

One can also specify/increase the default iterations of PBKDF2 when using `passphrase` with `-o pbkdf2iters <n>`, although it may increase the decryption time.

> **Tip:**
> - To import a pool with keys, one needs to specify the `-l` flag, without this flag encrypted datasets will be left unavailable until the keys are loaded. See [#Importing a pool created by id](storage-pools.md#importing-a-pool-created-by-id).
> - Native ZFS encryption has been made available in the stable 0.8.0 release or newer. Previously it was only available in development versions provided by packages like [zfs-linux-git](https://aur.archlinux.org/packages/zfs-linux-git/) (AUR), [zfs-dkms-git](https://aur.archlinux.org/packages/zfs-dkms-git/) (AUR) or other development builds. Users who were only using the development versions for the native encryption, may now switch to the stable releases if they wish.
> - The default encryption suite was changed from `aes-256-ccm` to `aes-256-gcm` in the 0.8.4 release.

To create a dataset including native encryption with a passphrase, use:

```
# zfs create -o encryption=on -o keyformat=passphrase <nameofzpool>/<nameofdataset>
```

To use a key instead of using a passphrase:

```
# dd if=/dev/random of=/path/to/key bs=32 count=1 iflag=fullblock
# zfs create -o encryption=on -o keyformat=raw -o keylocation=file:///path/to/key <nameofzpool>/<nameofdataset>
```

The easy way to make a key in human-readable form (`keyformat=hex`):

```
# od -Anone -x -N 32 -w64 /dev/random | tr -d [:blank:] > /path/to/hex.key
```

To verify the key location:

```
# zfs get keylocation <nameofzpool>/<nameofdataset>
```

To change the key location:

```
# zfs set keylocation=file:///path/to/key <nameofzpool>/<nameofdataset>
```

You can also manually load the keys by using one of the following commands:

```
# zfs load-key <nameofzpool>/<nameofdataset> # load key for a specific dataset
# zfs load-key -a # load all keys
# zfs load-key -r zpool/dataset # load all keys in a dataset
```

To mount the created encrypted dataset:

```
# zfs mount <nameofzpool>/<nameofdataset>
```

### Unlock/Mount at boot time: systemd

It is possible to automatically unlock a pool dataset on boot time by using a [systemd](../Systemd.md) unit. For example create the following service to unlock any specific dataset:

`/etc/systemd/system/zfs-load-key@.service`
```
[Unit]
Description=Load %I encryption keys
Before=systemd-user-sessions.service zfs-mount.service
After=zfs-import.target
Requires=zfs-import.target
DefaultDependencies=no

[Service]
Type=oneshot
RemainAfterExit=yes
ExecStart=/usr/bin/bash -c 'until (systemd-ask-password "Encrypted ZFS password for %I" --no-tty | zfs load-key %I); do echo "Try again!"; done'

[Install]
WantedBy=zfs-mount.service
```

[Enable/start](../Help/Reading.md#control-of-systemd-units) the service for each encrypted dataset, (e.g. `zfs-load-key@pool0-dataset0.service`). Note the use of `-`, which is an escaped `/` in systemd unit definitions. See `systemd-escape(1)` for more info.

> **Note:** The `Before=systemd-user-sessions.service` ensures that systemd-ask-password is invoked before the local IO devices are handed over to the [desktop environment](../Desktop_environment.md).

An alternative is to load all possible keys:

`/etc/systemd/system/zfs-load-key.service`
```
[Unit]
Description=Load encryption keys
DefaultDependencies=no
After=zfs-import.target
Before=zfs-mount.service

[Service]
Type=oneshot
RemainAfterExit=yes
ExecStart=/usr/bin/zfs load-key -a
StandardInput=tty-force

[Install]
WantedBy=zfs-mount.service
```

[Enable/start](../Help/Reading.md#control-of-systemd-units) `zfs-load-key.service`.

### Unlock at login time: PAM

If you are not encrypting the root volume, but only the home volume or a user-specific volume, another idea is to [wait until login to decrypt it](https://blog.trifork.com/2020/05/22/linux-homedir-encryption/) \[[dead link](https://en.wikipedia.org/wiki/Wikipedia:Link_rot) 2024-11-06—HTTP 404\]. The advantages of this method are that the system boots uninterrupted, and that when the user logs in, the same password can be used both to authenticate and to decrypt the home volume, so that the password is only entered once.

There are two methods for unlocking the home dataset: [#PAM module](datasets.md#pam-module) or [#Custom script](datasets.md#custom-script). Both methods assume your datasets are structured similar to:

`$ zfs list -o name,mountpoint,canmount,encryption`
```
NAME                   MOUNTPOINT        CANMOUNT  ENCRYPTION
rpool                  /                 on        off
rpool/home             /home             off       off
rpool/home/user        /home/user        on        aes-256-gcm
rpool/home/user/child  /home/user/child  on        aes-256-gcm
```

Replace `rpool/home`, `user`, and `child` with the values from your setup.

#### PAM module

OpenZFS includes a PAM module since [2.0.0](https://github.com/openzfs/zfs/releases/tag/zfs-2.0.0). It supports child datasets since [2.3.1](https://github.com/openzfs/zfs/releases/tag/zfs-2.3.1).

First, stop systemd from automatically mounting `rpool/home` (this property will be inherited by all child datasets):

```
# zfs set org.openzfs.systemd:ignore=on rpool/home
```

Then create the following file:

`/etc/pam.d/zfs-key`
```
auth       optional                    pam_zfs_key.so homes=rpool/home runstatedir=/run/pam_zfs_key mount_recursively
session    [success=1 default=ignore]  pam_succeed_if.so service = systemd-user quiet
session    optional                    pam_zfs_key.so homes=rpool/home runstatedir=/run/pam_zfs_key mount_recursively
password   optional                    pam_zfs_key.so homes=rpool/home runstatedir=/run/pam_zfs_key mount_recursively
```

`mount_recursively` may be omitted if there are no child datasets in any of the users' datasets.

Finally, add the following to the beginning of `/etc/pam.d/system-auth` and `/etc/pam.d/su-l`:

```
auth       include      zfs-key
session    include      zfs-key
password   include      zfs-key
```

#### Custom script

First set the mountpoint to legacy to avoid having it mounted by `zfs mount -a`:

```
# zfs set mountpoint=legacy rpool/home
```

Ensure that it is in /etc/fstab so that `mount /home` will work:

`/etc/fstab`
```
rpool/home         /home           zfs             rw,xattr,posixacl,noauto        0 0
```

Alternatively, you can keep using ZFS mounts if you use both:

```
# zfs set canmount=noauto rpool/home
# zfs set org.openzfs.systemd:ignore=on rpool/home
```

The first will stop ZFS automatically mounting it, and the second systemd, but you will still be able to manually (or through the following scripts) mount it. If you have child datasets, `org.openzfs.systemd:ignore=on` will be inherited, but you will need to set `canmount=noauto` on each as it is not inheritable, otherwise they will try to mount without a mountpoint.

On a single-user system, with only one `/home` volume having the same encryption password as the user's password, it can be decrypted at login as follows: first create `/usr/local/bin/mount-zfs-homedir`

`/usr/local/bin/mount-zfs-homedir`
```
#!/bin/bash
set -eu

# $PAM_USER will be the username of the user, you can use it for per-user home volumes.
HOME_VOLUME="rpool/home" 

if [ "$(zfs get keystatus "${HOME_VOLUME}" -Ho value)" != "available" ]; then
  PASSWORD=$(cat -)
  zfs load-key "${HOME_VOLUME}" <<< "$PASSWORD" || continue
fi

# This will also mount any child datasets, unless they use a different key.
echo "$(zfs list -rHo name,keystatus,mounted "${HOME_VOLUME}")" | while IFS=$'\t' read -r NAME KEYSTATUS MOUNTED; do
  if [ "${MOUNTED}" != "yes" ] && [ "${KEYSTATUS}" == "available" ]; then
    zfs mount "${NAME}" || true
  fi
done
```

do not forget to make it [executable](../Help/Reading.md#make-executable); then get PAM to run it by adding the following line to /etc/pam.d/system-auth:

`/etc/pam.d/system-auth`
```
auth       optional                    pam_exec.so          expose_authtok /usr/local/bin/mount-zfs-homedir
```

Now it will transparently decrypt and mount the /home volume when you log in anywhere: on the console, via ssh, etc.

#### SSH

A caveat is that since your `~/.ssh` directory is not mounted, if you log in via ssh, you must use password authentication the first time rather than relying on `~/.ssh/authorized_keys`.

If you do not wish to enable (insecure) password authentication, you can instead move `~/.ssh/authorized_keys` to a new location. Make `/etc/ssh/user_config/` and inside it a folder for each user, owned by that user and with `700` permissions. Then move each user's `authorized_keys` into their respective folders, and edit the system sshd configuration:

`/etc/ssh/sshd_config`
```
AuthorizedKeysFile /etc/ssh/user_config/%u/authorized_keys
```

Then [restart](../Help/Reading.md#control-of-systemd-units) `sshd.service`. You can also optionally make a link for each user from `~/.ssh/authorized_keys` to the new location so users can still edit it as they are used to.

This will let you log in, but your home partition will not be mounted, and you will need to do so manually. There are multiple options to work around this:

##### SSH Key & Password when required

It is possible to set up PAM to only prompt for a password via SSH when it is necessary to decrypt your home partition. You will need to enable both `publickey` and `keyboard-interactive` authentication methods:

`/etc/ssh/sshd_config`
```
PubkeyAuthentication yes
KbdInteractiveAuthentication yes
AuthenticationMethods publickey,keyboard-interactive

## Example of excluding a certain user who does not have an encrypted home directory.
#Match User nohome
#  KbdInteractiveAuthentication no
#  AuthenticationMethods publickey
```

> **Warning:** Note the comma in `AuthenticationMethods publickey,keyboard-interactive`, this means that you need to do *both* authentication methods to log in with SSH. The very similar `AuthenticationMethods publickey keyboard-interactive` means you can do **either** to log in, which would let someone bypass your public key auth.

> **Note:** You may ask why `keyboard-interactive` and not `password`? `password` is done client-side, so even if the auth is skipped, the user is still prompted and the password is just thrown away. With `keyboard-interactive` the user does not get prompted at all when we skip it.

This will mean it asks for the password after validating the key, but using PAM we can stop it asking for the password when not needed. We make a script that will fail when the key is not available to us:

`/usr/local/bin/require-encrypted-homedir`
```
#!/bin/bash
set -eu

HOME_VOLUME="rpool/home" # You can use $PAM_USER to use the username in the volume for a per-user solution.

if [ "$(zfs get keystatus "${HOME_VOLUME}" -Ho value)" != "available" ]; then
  exit 27 # PAM_TRY_AGAIN
elif [[ "${SSH_AUTH_INFO_0:-""}" =~ ^"publickey " ]]; then
  exit 0
else
  # If this happens, it implies a configuration error: either you are allowing auth without a public 
  # key, or have enabled this in a non-SSH PAM service. Both are dangerous and this should block it, 
  # but if you see it, fix your configuration.
  exit 3 # PAM_SERVICE_ERR
fi
```

And make it [executable](../Help/Reading.md#make-executable).

Now we want to configure PAM to call this, and skip asking for the password if the script succeeds because we already have the key available. Add this line above the existing auth line(s) you want to skip (all of them unless you have something else set up) for the SSH service:

`/etc/pam.d/sshd`
```
auth sufficient pam_exec.so /usr/local/bin/require-encrypted-homedir
```

> **Warning:** This is for `/etc/pam.d/sshd` **not** `/etc/pam.d/system-auth` as above. You do not want local users without a public key to be able to skip the password. There a safeguard in the script against this, but still best to be careful.

> **Note:** When using private keys, the auth step is skipped in PAM as the private key authentication is handled entirely by `sshd`. This means that the script we are adding here will never be run for private keys and they cannot be skipped, however, we still do a check for defence-in-depth to try and ensure a key has been checked.

With this, you will be prompted for a password only when the key is not loaded.

##### SSH Key & Password

A simpler option is to just enable both methods, meaning your key still gets checked, but then you have to type the password too, which will decrypt your home partition.

`/etc/ssh/sshd_config`
```
PubkeyAuthentication yes
PasswordAuthentication yes
AuthenticationMethods publickey,password
```

> **Warning:** Note the comma in `AuthenticationMethods publickey,password`, this means that you need to do *both* authentication methods to log in with SSH. The very similar `AuthenticationMethods publickey password` means you can do **either** to log in, which would let someone bypass your public key auth.

This works (and will not let anyone authenticate with *just* a password), but has the downside of requiring your password every time.

You can also specify something like:

```
AuthenticationMethods publickey password,publickey
```

This allows clients to either use either just a public key, or one and a password. Which the client will do will be based on the `PreferredAuthentications` option. `-o PreferredAuthentications=password,publickey` will ask for the password, while `-o PreferredAuthentications=publickey` will not. This is more manual than automated fallback, but has less moving parts, and avoids asking you every time if you prefer `publickey` by default (you can use [host-specific options](../OpenSSH/client-usage.md#configuration) on clients to simplify setting these options).

## Swap volume

> **Warning:**
> - On systems with extremely high memory pressure, using a zvol for swap can result in lockup, regardless of how much swap is still available. This issue is currently being investigated in [OpenZFS issue #7734](https://github.com/openzfs/zfs/issues/7734)
> - Swap on zvol does not support resume from hibernation, attempt to resume will result in pool corruption. Possible workaround: <https://github.com/openzfs/zfs/issues/260#issuecomment-758782144>

ZFS does not allow to use swapfiles, but users can use a ZFS volume (ZVOL) as swap. It is important to set the ZVOL block size to match the system page size, which can be obtained by the `getconf PAGESIZE` command (default on x86_64 is 4KiB). Another option useful for keeping the system running well in low-memory situations is not caching the ZVOL data.

> **Note:** ZFS, by default, recommends a zvol swap volume of 16GiB in size. You are safe to use 8GiB, if your system lacks sufficient storage capacity, as per the example shown here below, but the zfs-utils will complain about the size in a generated warning.

Create a 8 GiB zfs volume:

```
# zfs create -V 8G -b $(getconf PAGESIZE) -o compression=zle \
              -o logbias=throughput -o sync=always\
              -o primarycache=metadata -o secondarycache=none \
              -o com.sun:auto-snapshot=false <pool>/swap
```

Prepare it as swap partition:

```
# mkswap -f /dev/zvol/<pool>/swap
# swapon /dev/zvol/<pool>/swap
```

To make it permanent, edit `/etc/fstab`. ZVOLs support discard, which can potentially help ZFS's block allocator and reduce fragmentation for all other datasets when/if swap is not full.

Add a line to `/etc/fstab`:

```
/dev/zvol/<pool>/swap none swap discard 0 0
```

## Access Control Lists

To use [ACL](../Access_Control_Lists.md) on a dataset:

```
# zfs set acltype=posixacl <nameofzpool>/<nameofdataset>
# zfs set xattr=sa <nameofzpool>/<nameofdataset>
```

Setting `xattr` is recommended for performance reasons [\[3\]](https://github.com/openzfs/zfs/issues/170#issuecomment-27348094).

It may be preferable to enable ACL on the zpool as datasets will inherit the ACL parameters. Setting `aclinherit=passthrough` may be wanted as the default mode is `restricted` [\[4\]](https://docs.oracle.com/cd/E19120-01/open.solaris/817-2271/gbaaz/index.html); however, it is worth noting that `aclinherit` does not affect POSIX ACLs [\[5\]](https://askubuntu.com/questions/342553/activate-acl-for-zfs-pool-ubuntu-13-04#comment1220577_392008):

```
# zfs set aclinherit=passthrough <nameofzpool>
# zfs set acltype=posixacl <nameofzpool>
# zfs set xattr=sa <nameofzpool>
```

## Databases

ZFS, unlike most other file systems, has a variable record size, or what is commonly referred to as a block size. By default, the recordsize on ZFS is 128KiB, which means it will dynamically allocate blocks of any size from 512B to 128KiB depending on the size of file being written. This can often help fragmentation and file access, at the cost that ZFS would have to allocate new 128KiB blocks each time only a few bytes are written to.

> **The factual accuracy of this article or section is disputed.** **Reason:** At least MariaDB uses a default of 16Kib pages! Check your specific DBMS before setting this value. (Discuss in [Talk:ZFS](https://wiki.archlinux.org/title/Talk:ZFS))

Most RDBMSes work in 8KiB-sized blocks by default. Although the block size is tunable for [MySQL/MariaDB](../MySQL.md), [PostgreSQL](../PostgreSQL.md), and Oracle database, all three of them use an 8KiB block size *by default*. For both performance concerns and keeping snapshot differences to a minimum (for backup purposes, this is helpful), it is usually desirable to tune ZFS instead to accommodate the databases, using a command such as:

```
# zfs set recordsize=8K <pool>/postgres
```

These RDBMSes also tend to implement their own caching algorithm, often similar to ZFS's own ARC. In the interest of saving memory, it is best to simply disable ZFS's caching of the database's file data and let the database do its own job:

> **Note:** [L2ARC](tuning.md#l2arc) requires `primarycache` to function, because it is fed with data evicted from `primarycache`. If you intend to use the L2ARC, do not set the option below, otherwise no actual data will be cached on L2ARC.

```
# zfs set primarycache=metadata <pool>/postgres
```

ZFS uses the [ZIL](tuning.md#zil) for crash recovery, but databases are often syncing their data files to the file system on their own transaction commits anyway. The end result of this is that ZFS will be committing data **twice** to the data disks, and it can severely impact performance. You can tell ZFS to prefer to not use the ZIL, and in which case, data is only committed to the file system once. However, doing so on non-solid state storage (e.g. HDDs) can result in decreased read performance due to fragmentation ([OpenZFS Wiki](https://openzfs.org/wiki/ZFS_on_high_latency_devices)) -- with mechanical hard drives, please consider using a dedicated SSD as [ZIL](tuning.md#zil) rather than setting the option below. In addition, setting this for non-database file systems, or for pools with configured log devices, can also *negatively* impact the performance, so beware:

```
# zfs set logbias=throughput <pool>/postgres
```

These can also be done at file system creation time, for example:

```
# zfs create -o recordsize=8K \
             -o primarycache=metadata \
             -o mountpoint=/var/lib/postgres \
             -o logbias=throughput \
              <pool>/postgres
```

Please note: these kinds of tuning parameters are ideal for specialized applications like RDBMSes. You can easily *hurt* ZFS's performance by setting these on a general-purpose file system such as your /home directory.

## /tmp

If you would like to use ZFS to store your /tmp directory, which may be useful for storing arbitrarily-large sets of files or simply keeping your RAM free of idle data, you can generally improve performance of certain applications writing to /tmp by disabling file system sync. This causes ZFS to ignore an application's sync requests (eg, with `fsync` or `O_SYNC`) and return immediately. While this has severe application-side data consistency consequences (never disable sync for a database!), files in /tmp are less likely to be important and affected. Please note this does *not* affect the integrity of ZFS itself, only the possibility that data an application expects on-disk may not have actually been written out following a crash.

```
# zfs set sync=disabled <pool>/tmp
```

Additionally, for security purposes, you may want to disable **setuid** and **devices** on the /tmp file system, which prevents some kinds of privilege-escalation attacks or the use of device nodes:

```
# zfs set setuid=off <pool>/tmp
# zfs set devices=off <pool>/tmp
```

Combining all of these for a create command would be as follows:

```
# zfs create -o setuid=off -o devices=off -o sync=disabled -o mountpoint=/tmp <pool>/tmp
```

Please note, also, that if you want /tmp on ZFS, you will need to [mask](../Help/Reading.md#control-of-systemd-units) (disable) [systemd](../Systemd.md)'s automatic tmpfs-backed /tmp (`tmp.mount`, else ZFS will be unable to mount your dataset at boot-time or import-time.

## Transmitting snapshots with ZFS Send and ZFS Recv

It is possible to pipe ZFS snapshots to an arbitrary target by pairing `zfs send` and `zfs recv`. This is done through standard output, which allows the data to be sent to any file, device, across the network, or manipulated mid-stream by incorporating additional programs in the pipe.

Below are examples of common scenarios:

### Basic ZFS Send

First, create a snapshot of some ZFS filesystem:

```
# zfs snapshot zpool0/archive/books@snap
```

Now send the snapshot to a new location on a different zpool:

```
# zfs send -v zpool0/archive/books@snap | zfs recv zpool4/library
```

The contents of `zpool0/archive/books@snap` are now live at `zpool4/library`

> **Tip:** See [zfs send(8)](https://openzfs.github.io/openzfs-docs/man/master/8/zfs-send.8.html) and [zfs receive(8)](https://openzfs.github.io/openzfs-docs/man/master/8/zfs-receive.8.html) for details on flags.

#### To and from files

First, create a snapshot of some ZFS filesystem:

```
# zfs snapshot zpool0/archive/books@snap
```

Write the snapshot to a gzip file:

```
# zfs send zpool0/archive/books@snap > /tmp/mybooks.gz
```

> **Warning:** Make sure to run `zfs send` with `-w` flag if you wish to preserve encryption during the send.

Now restore the snapshot from the file:

```
# gzcat /tmp/mybooks.gz | zfs recv -F zpool0/archive/books
```

### Send over ssh

First, create a snapshot of some ZFS filesystem:

```
# zfs snapshot zpool1/filestore@snap
```

Next we pipe our "send" traffic over an ssh session running "recv":

```
# zfs send -v zpool1/filestore@snap | ssh $HOST zfs recv coldstore/backups
```

The `-v` flag prints information about the datastream being generated. If you are using a passphrase or passkey, you will be prompted to enter it.

### Incremental Backups

You may wish update a previously sent ZFS filesystem without retransmitting all of the data over again. Alternatively, it may be necessary to keep a filesystem online during a lengthy transfer and it is now time to send writes that were made since the initial snapshot.

First, create a snapshot of some ZFS filesystem:

```
# zfs snapshot zpool1/filestore@initial
```

Next we pipe our "send" traffic over an ssh session running "recv":

```
# zfs send -v -R zpool1/filestore@initial | ssh $HOST zfs recv coldstore/backups
```

Once changes are written, make another snapshot:

```
# zfs snapshot zpool1/filestore@snap2
```

The following will send the differences that exist locally between zpool1/filestore@initial and zpool1/filestore@snap2 and create an additional snapshot for the remote filesystem coldstore/backups:

```
# zfs send -v -i -R zpool1/filestore@initial | ssh $HOST zfs recv coldstore/backups
```

Now both zpool1/filestore and coldstore/backups have the @initial and @snap2 snapshots.

On the remote host, you may now promote the latest snapshot to become the active filesystem:

```
# zfs rollback coldstore/backups@snap2
```
