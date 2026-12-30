---
title: "Security: Storage"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Security#Storage"
license: "GFDL-1.3-or-later"
categories: ["Security", "File systems", "Networking"]
revision: 888759
updated: "2026-10-25"
part_of: "Security.md"
---

# Security: Storage

## Data-at-rest encryption

[Data-at-rest encryption](../Data-at-rest_encryption.md), preferably full-disk encryption with a [strong passphrase](passwords.md), is the only way to guard data against physical recovery. This provides data confidentiality when the computer is turned off or the disks in question are unmounted.

Once the computer is powered on and the drive is mounted, however, its data becomes just as vulnerable as an unencrypted drive. It is therefore best practice to unmount data partitions as soon as they are no longer needed.

You may also [encrypt a drive with the key stored in a TPM](../Trusted_Platform_Module.md#luks-encryption), although it has had [vulnerabilities in the past](https://tpm.fail) and the key can be extracted by a [bus sniffing attack](https://pulsesecurity.co.nz/articles/TPM-sniffing).

Certain programs, like [dm-crypt](../Dm-crypt.md), allow the user to encrypt a loop file as a virtual volume. This is a reasonable alternative to full-disk encryption when only certain parts of the system need to be secure.

While the block-device or file-system-based encryption types compared in the [data-at-rest encryption](../Data-at-rest_encryption.md) article are useful at protecting data on physical media, most can not be used to protect data on a remote system that you can not control (such as [cloud storage](../Data-at-rest_encryption.md#cloud-storage-optimized)). In some cases, individual file encryption will be useful.

These are some methods to encrypt files:

- [age](https://archlinux.org/packages/?name=age) is a simple and easy to use file encryption tool. It supports multiple recipients and encryption using SSH keys, which is useful for secure file sharing.
- Some [archiving and compression](../Archiving_and_compression.md) tools provide basic encryption. One should not rely on them without understanding the security properties of a particular tool and its configuration, as they may use weak algorithms for compatibility reasons, especially when using the zip file format[\[4\]](https://math.ucr.edu/~mike/zipattacks.pdf). Examples include [7-Zip](../7-Zip.md) (`-p` flag), [zip](https://archlinux.org/packages/?name=zip) (`-e` flag).
- [GnuPG](../GnuPG.md) can be used to [encrypt files](../GnuPG/usage.md#encrypt-and-decrypt). However it requires substantial training and knowledge to use securely[\[5\]](https://www.gnupg.com/20260122-39C3_reply_gpg_fail.html)[\[6\]](https://gpg.fail/), has some problems especially when using asymmetric cryptography[\[7\]](https://www.latacora.com/blog/2019/07/16/the-pgp-problem/#the-answers)[\[8\]](https://blog.cryptographyengineering.com/2014/08/13/whats-matter-with-pgp/) and includes [GnuPG-proprietary extensions](../GnuPG/openpgp-compatibility.md) incompatible with the OpenPGP standard. GnuPG maintainers recommend using the graphical [kleopatra](https://archlinux.org/packages/?name=kleopatra) application instead of the GPG CLI to prevent common user errors[\[9\]](https://www.gnupg.com/20260122-39C3_reply_gpg_fail.html).

## File systems

The kernel now prevents security issues related to hardlinks and symlinks if the `fs.protected_hardlinks` and `fs.protected_symlinks` sysctl switches are enabled, so there is no longer a major security benefit from separating out world-writable directories.

File systems containing world-writable directories can still be kept separate as a coarse way of limiting the damage from disk space exhaustion. However, filling `/var` or `/tmp` is enough to take down services. More flexible mechanisms for dealing with this concern exist (like [quotas](../Disk_quota.md)), and some [file systems](../File_systems.md) include related features themselves (Btrfs has quotas on subvolumes).

### Mount options

Following the principle of least privilege, file systems should be mounted with the most restrictive mount options possible (without losing functionality).

Relevant mount options are:

- `nodev`: Do not interpret character or block special devices on the file system.
- `nosuid`: Do not allow set-user-identifier or set-group-identifier bits to take effect.
- `noexec`: Do not allow direct execution of any binaries on the mounted file system.
  - Setting `noexec` on `/home` disallows executable scripts and breaks [Wine](../Wine.md), [Steam](../Steam.md), PyCharm, [.NET](../NET.md), etc.
    - Wine does not need the `exec` flag for opening Windows binaries. It is only needed when Wine itself is installed in `/home`.
    - To keep [Steam](../Steam.md) working you can mount `/home/user/.local/share/Steam` as `exec` in [fstab](../Fstab.md) by adding the following:
      ```
      /home/user/.local/share/Steam  /home/user/.local/share/Steam  none defaults,bind,user,nodev,nosuid,exec,nofail  0  0
      ```
  - Some packages (building [nvidia-open-dkms](https://archlinux.org/packages/?name=nvidia-open-dkms) for example) may require `exec` on `/var`.

File systems used for data should always be mounted with `nodev`, `nosuid` and `noexec`.

Potential file system mounts to consider:

- `/var`
- `/home`
- `/dev/shm`
- `/tmp`
- `/boot`

> **Tip:** When using [GPT partition automounting](../Systemd.md#gpt-partition-automounting), the ESP and XBOOTLDR partitions are [always hardened](https://github.com/systemd/systemd-stable/commit/49804cfb71d3a79f433096e4cfb5616980171336) with `noexec,nosuid,nodev`.

#### SUID-free

If you are able to accept some loss of functionality by switching to [run0](../Systemd/run0.md) instead of [sudo](../Sudo.md) and all other SUID and file system [capabilities](../Capabilities.md), it is possible to mount all file systems including the root file system with `nosuid`.

First, find the [#SUID and SGID files](storage.md#suid-and-sgid-files) on the system.

Next, consider binaries with file system capabilities:

```
$ getcap -r /
```

Systems with [NVIDIA](../NVIDIA.md) GPUs need the following drop-in to compensate for loss of SUID for `nvidia-modprobe`:

`/etc/systemd/system/local-nvidia.service`
```
[Service]
Type=simple
ExecStart=/usr/bin/nvidia-modprobe -m -l -s

[Install]
WantedBy=multi-user.target
```

In the SUID-free setup, it is also possible to globally enable `NoNewPrivileges=yes`, which also disables SUID/SGID and FS capabilities:

`/etc/systemd/system.conf.d/local-nnp.conf`
```
[Manager]
NoNewPrivileges=yes
```

It is also possible to remove individual capabilities from PID 1 and all its children, or from individual units. See [Capabilities](../Capabilities.md) and [systemd/Sandboxing#Capabilities](../Systemd/Sandboxing.md#capabilities) for details.

### Snapshots

When utilizing file system snapshots, e.g. with [Btrfs](../Btrfs.md), [LVM](../LVM.md), or [ZFS](../ZFS.md), it is essential to be aware that snapshots may retain sensitive information that users expect to be deleted. This is especially true when automatic snapshotting tools like [Snapper](../Snapper.md) are configured, as they can capture snapshots at regular intervals or in response to system events. Here are some examples of how sensitive information in `/home/` can persist within snapshots:

- *Deleted files and directories*: Even though files or directories are deleted from the file system, they may still exist within older snapshots. This is expected most of the time, but consider whether files and directories such as `.local/share/Trash/`, `.history`, etc. should be retained.
- *Temporary files and cache*: Temporary files and cached data generated by applications may be included in snapshots. For example, files kept in encrypted directories might generate thumbnails (`.cache/thumbnails`) or work copies when opened, which might in turn be included in snapshots. The same applies e.g. to browsing history (`.mozilla/`, `.config/chromium/`, etc.), which could have been included in a snapshot before being purged.

If this is supported, consider excluding such directories from snapshots altogether. For example, if using [Btrfs](../Btrfs.md), you can create subvolumes for example `.cache/`, `.config/`, `.local/`, `.var/` or any other directory according to your use-case.

> **Note:** Moving `.local/share/Trash` to a separate subvolume might break the trash feature in some cases, e.g. with [GNOME/Files](../GNOME/Files.md).

## File access permissions

> **The factual accuracy of this article or section is disputed.** **Reason:** `chmod go-r` does not "take away all permissions", it only removes the read permission. (Discuss in [Talk:Security](https://wiki.archlinux.org/title/Talk:Security))

The default [file permissions](../File_permissions_and_attributes.md) allow read access to almost everything and changing the permissions can hide valuable information from an attacker who gains access to a non-root account such as the `http` or `nobody` users. You can use [chmod](../File_permissions_and_attributes.md#changing-permissions) to take away all permissions from the group and others:

```
# chmod go-r path_to_hide
```

> **Warning:** Do not apply this broadly. Try this for one config at a time, ensuring that it is worth hiding, and that it will not break program functionality. You may need to remove the `g` from the command (or re-add the permission with `chmod g+r path` if already ran) if the group is relied on.

Some paths to consider are:

- `/boot`: The [boot directory](../Partitioning.md#boot), which may include traditional [vmlinuz](../Kernel.md) and [initramfs](../Arch_boot_process.md#initramfs) images, or a [Unified kernel image](../Unified_kernel_image.md). Note that safe permissions are used by default when using [systemd#GPT partition automounting](../Systemd.md#gpt-partition-automounting).
- `/etc/nftables.conf`: The [nftables](../Nftables.md) configuration, applicable to [nftables](https://archlinux.org/packages/?name=nftables) and [iptables](https://archlinux.org/packages/?name=iptables).
- `/etc/iptables`: The legacy [iptables](../Iptables.md) configuration, applicable to [iptables-legacy](https://archlinux.org/packages/?name=iptables-legacy).

The default [umask](../Umask.md) `0022` can be changed to improve security for newly created files. The [NSA RHEL5 Security Guide](https://apps.nsa.gov/iaarchive/library/ia-guidance/security-configuration/operating-systems/guide-to-the-secure-configuration-of-red-hat-enterprise.cfm) suggests a umask of `0077` for maximum security, which makes new files not readable by users other than the owner. To change this, see [Umask#Set the mask value](../Umask.md#set-the-mask-value). If you use [sudo](../Sudo.md), consider configuring it to use the [default root umask](../Sudo.md#permissive-umask).

## SUID and SGID files

It is important to be aware of any files with the [Setuid](https://en.wikipedia.org/wiki/Setuid) (SUID) or Setgid (SGID) bit. To search for files with either the SUID or SGID bit:

```
$ find / -perm "/u=s,g=s" -type f 2>/dev/null
```

Common examples of relevant files with the SUID bit set:

- [unix_chkpwd](../PAM.md)
- chage, expiry, gpasswd, [passwd](../Users_and_groups.md#user-management), sg ([shadow](https://archlinux.org/packages/?name=shadow))
- [fusermount3](../FUSE.md), fusermount2
- [pkexec](../Polkit.md)
- [ssh-keysign](../OpenSSH.md)
- chfn, chsh, mount, newgrp, umount, wall, write ([util-linux](https://archlinux.org/packages/?name=util-linux))
- [sudo](../Sudo.md), [sudo-rs](https://archlinux.org/packages/?name=sudo-rs), [doas](../Doas.md), [su](../Su.md), su-rs, [ksu](../Kerberos.md)
- [firejail](../Firejail.md)
- [dbus-daemon-launch-helper](../D-Bus.md)
- [chromium-sandbox](../Chromium.md)
- [Xorg.wrap](../Xorg.md)

The prominent risks of such executable files include privilege escalation vulnerabilities, see e.g [Wikipedia:Setuid#Security impact](https://en.wikipedia.org/wiki/Setuid#Security_impact).[\[10\]](https://www.cvedetails.com/vulnerability-list/vendor_id-16224/product_id-36412/Calibre-ebook-Calibre.html)[\[11\]](https://www.cvedetails.com/product/32625/Sudo-Project-Sudo.html?vendor_id=15714)[\[12\]](https://www.cvedetails.com/vulnerability-list/vendor_id-16191/Firejail-Project.html)

Files with the SUID bit set and not owned by root, or files with the SGID bit set *typically* have less potential impact but can theoretically still do decent damage if vulnerable. It is usually possible to avoid using SUID or SGID by assigning [Capabilities](../Capabilities.md) instead.

> **Tip:** It is vital to be vigilant in keeping packages which provide SUID/SGID executables up to date in order to prevent having a vulnerable system; also see [#SUID-free](storage.md#suid-free) as an option.

## Backups

Backups are essential for security because they enable recovery from [ransomware](https://en.wikipedia.org/wiki/Ransomware), data corruption, accidental deletion, and system compromise without permanent data loss. See [System backup](../System_backup.md).

## SATA SSD frozen mode

SATA SSD are most likely vulnerable to ATA SECURITY ERASE UNIT commands, when waking up from S3 sleep, to mitigate see [Solid state drive#Setting the SATA SSD state to frozen mode after waking up from sleep](../Solid_state_drive.md#setting-the-sata-ssd-state-to-frozen-mode-after-waking-up-from-sleep).
