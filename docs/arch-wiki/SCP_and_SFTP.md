---
title: "SCP and SFTP"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/SCP_and_SFTP"
license: "GFDL-1.3-or-later"
aliases: ["SCP", "SFTP", "SSH File Transfer Protocol", "Sftp"]
categories: ["Secure Shell"]
revision: 881220
updated: "2026-07-12"
---

# SCP and SFTP

**Related articles**

- [SSHFS](SSHFS.md)
- [SFTP chroot](SFTP_chroot.md)
- [Pure-FTPd](Pure-FTPd.md)

> **This article or section is a candidate for merging with [SFTP chroot](SFTP_chroot.md).** **Notes:** Instructions seem to be the same as in [SFTP chroot](SFTP_chroot.md) and has more content. (Discuss in [Talk:SCP and SFTP#Incorrect 'Considered for redirection' banner?](https://wiki.archlinux.org/title/Talk:SCP_and_SFTP#Incorrect_'Considered_for_redirection'_banner?))

The [SSH file transfer protocol (SFTP)](https://en.wikipedia.org/wiki/SSH_file_transfer_protocol) is a protocol to transfer files, relying on a secure shell back-end. The [Secure copy (SCP)](https://en.wikipedia.org/wiki/Secure_copy) is an outdated protocol via a [Secure Shell](Secure_Shell.md) connection. Both protocols allow secure file transfers, encrypting passwords and transferred data. The modern SFTP protocol, however, features additional capabilities like, for example, resuming broken transfers or remote file manipulation like deletion.

> **Warning:** The scp protocol is outdated, inflexible and not readily fixed. Its authors recommend the use of more modern protocols like sftp and rsync for file transfer instead.[\[1\]](https://lists.mindrot.org/pipermail/openssh-unix-dev/2019-March/037672.html)

## Secure file transfer protocol (SFTP)

Install and configure [OpenSSH](OpenSSH.md). Once running, SFTP is available by default.

Access files with the *sftp* program or [SSHFS](SSHFS.md). Many standard FTP programs should work as well.

## Secure file transfer protocol (SFTP) with a chroot jail

Sysadmins can jail a subset of users to a chroot jail using [openssh](https://archlinux.org/packages/?name=openssh) thus restricting their access to a particular directory tree. This can be useful to simply share some files without granting full system access or shell access. Users with this type of setup may use SFTP clients such as [filezilla](https://archlinux.org/packages/?name=filezilla) to put/get files in the chroot jail.

### Setup the filesystem

Create a jail directory:

```
# mkdir -p /var/lib/jail
```

Optionally, bind mount the filesystem to be shared to this directory. In this example, it is owned by root and has octal permissions of 755.

```
# mount -o bind /path/to/directory /var/lib/jail
```

> **Tip:** Consider adding an entry to `/etc/fstab` to make the bind mount survive a reboot.

### Create an unprivileged user

Create the share user and setup a good password:

```
# useradd -g sshusers -d /var/lib/jail foo
# passwd foo
```

### Setup OpenSSH

Add the following to the end of `/etc/ssh/sshd_config` to enable the share and to enforce the restrictions:

`/etc/ssh/sshd_config`
```
 Match group sshusers
  ChrootDirectory %h
  X11Forwarding no
  AllowTcpForwarding no
  PasswordAuthentication yes
  ForceCommand internal-sftp
```

[Restart](Help/Reading.md#control-of-systemd-units) `sshd.service` to re-read the configuration file. See [SFTP chroot](SFTP_chroot.md) to configure the keys correctly when using chroot or it will get permission denied.

Test that in fact, the restrictions are enforced by attempting an ssh connection via the shell. The ssh server should return a polite notice of the setup:

`$ ssh foo@example.org`
```
foo@example.org's password:
This service allows sftp connections only.
Connection to example.org closed.
```

## Secure copy protocol (SCP)

[Install](Help/Reading.md#installation-of-packages), configure and [start](Help/Reading.md#control-of-systemd-units) [OpenSSH](OpenSSH.md). It contains the *scp* utility to transfer files.

More features are available by installing additional packages, for example [rssh](https://aur.archlinux.org/packages/rssh/) (AUR) or [scponly](https://archlinux.org/packages/?name=scponly) described below.

> **Note:** Since OpenSSH 9.0 the *scp* utility uses the SFTP protocol by default. The `-O` option must be used to use the legacy SCP protocol.

### General Usage

#### Linux to Linux

Copy file from a remote host to local host SCP example:

```
$ scp username@from_host:file.txt /local/directory/
```

Copy file from local host to a remote host SCP example:

```
$ scp file.txt username@to_host:/remote/directory/
```

Copy directory from a remote host to local host SCP example:

```
$ scp -r username@from_host:/remote/directory/  /local/directory/
```

Copy directory from local host to a remote host SCP example:

```
$ scp -r /local/directory/ username@to_host:/remote/directory/
```

Copy file from remote host to remote host SCP example:

```
$ scp username@from_host:/remote/directory/file.txt username@to_host:/remote/directory/
```

#### Linux to Windows

Use a Windows program such as [WinSCP](https://winscp.net/eng/download.php)

### Scponly

[Scponly](https://github.com/scponly/scponly/wiki) is a limited shell for allowing users scp/sftp access and only scp/sftp access. Additionally, one can setup *scponly* to chroot the user into a particular directory increasing the level of security.

[Install](Help/Reading.md#installation-of-packages) [scponly](https://archlinux.org/packages/?name=scponly).

For existing users, simply set the user's shell to scponly:

```
# usermod -s /usr/bin/scponly username
```

#### Adding a chroot jail

The package comes with a script to create a chroot. To use it, run:

```
# /usr/share/doc/scponly/setup_chroot.sh
```

- Provide answers
- Check that `/path/to/chroot` has `root:root` owner and `r-x` for others
- Change the shell for selected user to `/usr/bin/scponlyc`
- sftp-server may require some libnss modules such as libnss_files. Copy them to chroot's `/lib` path.

#### Uploads to Chroot jail root dir

For security reasons the directory set as the chroot directory must be owned by root with only root having write access to it otherwise sftp/ssh connections will be denied. This of course means regular users cannot upload files to the root directory. In order to get around this while not compromising security you can create a folder inside the chroot directory which the regular user or group has write access to, e.g:

```
# cd /var/lib/jail
# mkdir uploads
# chown :sshusers uploads
# chmod 730 uploads
```

> **Note:** This will only allow users of group "sshusers" to upload to (but not list the contents of) the "uploads" directory. Use `chmod 770` to allow sshusers to view contents.

Some applications utilizing SFTP do not allow input of sub-directories when performing operations (e.g. uploading files), and will attempt to upload files to the chroot base directory (which will be denied). In order to force these applications to use a specific sub-directory you can append the following to the "ForceCommand" option:

`/etc/ssh/sshd_config`
```
 Match group sshusers
  ForceCommand internal-sftp -d /uploads
```

Users on connect will then have their start directory change to the specified sub-directory (remember to restart the sshd server).
