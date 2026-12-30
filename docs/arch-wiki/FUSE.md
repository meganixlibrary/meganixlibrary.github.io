---
title: "FUSE"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/FUSE"
license: "GFDL-1.3-or-later"
categories: ["FUSE"]
revision: 881300
updated: "2026-07-12"
---

# FUSE

**Related articles**

- [File systems](File_systems.md)

[Filesystem in Userspace](https://en.wikipedia.org/wiki/Filesystem_in_Userspace) (FUSE) is a mechanism for Unix-like operating systems that lets non-privileged users create their own file systems without editing kernel code. This is achieved by running file system code in *user space*, while the FUSE kernel module provides only a "bridge" to the actual kernel interfaces.

## Unmounting

FUSE filesystems can be unmounted using [fusermount3(1)](https://man.archlinux.org/man/fusermount3.1) provided by [fuse3](https://archlinux.org/packages/?name=fuse3) or using [fusermount(1)](https://man.archlinux.org/man/fusermount.1) provided by [fuse2](https://archlinux.org/packages/?name=fuse2). E.g.:

```
$ fusermount3 -u mountpoint
```

## List of FUSE filesystems

- **adbfs-rootless** — Mount an [Android](Android.md) device connected via [Android Debug Bridge](Android_Debug_Bridge.md) (*adb*).
  <https://github.com/spion/adbfs-rootless> || [adbfs-rootless-git](https://aur.archlinux.org/packages/adbfs-rootless-git/) (AUR)

- **apfs-fuse** — FUSE driver for APFS (Apple File System).
  <https://github.com/sgan81/apfs-fuse> || [apfs-fuse-git](https://aur.archlinux.org/packages/apfs-fuse-git/) (AUR)

- **astreamfs** — A(synchronous) Stream(ing) (fuse) F(ile)S(ystem).
  <https://gitlab.com/BylonAkila/astreamfs/tree/master> || [astreamfs-git](https://aur.archlinux.org/packages/astreamfs-git/) (AUR)

- **AVFS** — A Virtual File System that allows browsing compressed files (archives).
  <https://avf.sourceforge.net> || [avfs](https://archlinux.org/packages/?name=avfs)

- **bindfs** — A FUSE filesystem for mirroring a directory to another directory, similar to `mount --bind`, with permission settings.
  <https://bindfs.org/> || [bindfs](https://aur.archlinux.org/packages/bindfs/) (AUR)

- **[CurlFtpFS](CurlFtpFS.md)** — Filesystem for accessing FTP hosts based on FUSE and libcurl.
  <https://curlftpfs.sourceforge.net/> || [curlftpfs](https://archlinux.org/packages/?name=curlftpfs)

- **[davfs2](Davfs2.md)** — File system driver that allows you to mount a WebDAV folder.
  <https://savannah.nongnu.org/projects/davfs2> || [davfs2](https://archlinux.org/packages/?name=davfs2)

- **[EncFS](EncFS.md)** — Userspace stackable cryptographic file-system.
  <https://vgough.github.io/encfs/> || [encfs](https://archlinux.org/packages/?name=encfs)

- **EROFS** — Userspace alternative to the kernel driver.
  <https://erofs.docs.kernel.org/> || [erofsfuse](https://archlinux.org/packages/?name=erofsfuse)

- **fuse-archive** — Serves an archive or compressed file as a read-only FUSE file system.
  <https://github.com/google/fuse-archive> || [fuse-archive](https://aur.archlinux.org/packages/fuse-archive/) (AUR)

- **fuseiso** — Mount an ISO as a regular user.
  <https://sourceforge.net/projects/fuseiso/> || [fuseiso](https://archlinux.org/packages/?name=fuseiso)

- **[gitfs](Gitfs.md)** — gitfs is a FUSE file system that fully integrates with git.
  <https://www.presslabs.com/gitfs/> || [gitfs](https://aur.archlinux.org/packages/gitfs/) (AUR)

- **[gocryptfs](Gocryptfs.md)** — gocryptfs is a userspace stackable cryptographic file-system.
  <https://nuetzlich.net/gocryptfs/> || [gocryptfs](https://archlinux.org/packages/?name=gocryptfs)

- **google-drive-ocamlfuse** — FUSE-based file system backed by Google Drive, written in OCaml.
  <https://astrada.github.io/google-drive-ocamlfuse/> || [google-drive-ocamlfuse](https://aur.archlinux.org/packages/google-drive-ocamlfuse/) (AUR)

- **gphotofs** — FUSE module to mount camera as a filesystem.
  <http://www.gphoto.org/proj/gphotofs/> || [gphotofs](https://aur.archlinux.org/packages/gphotofs/) (AUR)

- **HubicFuse** — FUSE filesystem to access HubiC cloud storage.
  <https://github.com/TurboGit/hubicfuse> || [hubicfuse](https://aur.archlinux.org/packages/hubicfuse/) (AUR)

- **iFuse** — A FUSE filesystem to access the contents of an iPhone or iPod Touch.
  <https://libimobiledevice.org/> || [ifuse](https://archlinux.org/packages/?name=ifuse)

- **[mtpfs](Media_Transfer_Protocol.md#mtpfs)** — A FUSE filesystem for reading and writing any MTP device.
  <https://www.adebenham.com/mtpfs/> || [mtpfs](https://archlinux.org/packages/?name=mtpfs)

- **[NTFS-3G](NTFS-3G.md)** — NTFS driver with extended capabilities.
  <https://github.com/tuxera/ntfs-3g> || [ntfs-3g](https://archlinux.org/packages/?name=ntfs-3g)

- **ratarmount** — Mount tar files via fusepy. Supports Recursive Mounting, Compressed Files, Read-Only Bind Mounting, Union Mounting and Write Overlays. A fast random access alternative to [archivemount](https://aur.archlinux.org/packages/archivemount/) (AUR).
  <https://github.com/mxmlnkn/ratarmount> || [ratarmount](https://archlinux.org/packages/?name=ratarmount)

- **rclone** — Mount a remote file system on a mountpoint.
  <https://rclone.org> || [rclone](https://archlinux.org/packages/?name=rclone)

- **s3fs** — FUSE-based file system backed by Amazon S3.
  <https://github.com/s3fs-fuse/s3fs-fuse> || [s3fs-fuse](https://archlinux.org/packages/?name=s3fs-fuse)

- **[SSHFS](SSHFS.md)** — FUSE-based filesystem client for mounting directories over SSH.
  <https://github.com/libfuse/sshfs> || [sshfs](https://archlinux.org/packages/?name=sshfs)

- **TMSU** — A command-line tool for tagging your files and accessing them through a virtual filesystem.
  <https://tmsu.org/> || [tmsu](https://aur.archlinux.org/packages/tmsu/) (AUR)

- **UFSv2** — FreeBSD's Unix File System UFSv2.
  [Wikipedia:Unix_File_System](https://en.wikipedia.org/wiki/Unix_File_System) || [fuse-ufs](https://aur.archlinux.org/packages/fuse-ufs/) (AUR)

- **vramfs** — VRAM based file system.
  <https://github.com/Overv/vramfs> || [vramfs-git](https://aur.archlinux.org/packages/vramfs-git/) (AUR)

- **wimmount** — Mount Windows Imaging Format (WIM) images.
  <https://wimlib.net/> || [wimlib](https://archlinux.org/packages/?name=wimlib)

- **xbfuse** — Mount an Xbox (360) ISO.
  <https://multimedia.cx/xbfuse/> || [xbfuse-git](https://aur.archlinux.org/packages/xbfuse-git/) (AUR)

- **xmlfs** — Represent an XML file as a directory structure for easy access.
  <https://github.com/halhen/xmlfs> || [xmlfs](https://aur.archlinux.org/packages/xmlfs/) (AUR)

## See also

- [Wikipedia:Filesystem in Userspace#Applications](https://en.wikipedia.org/wiki/Filesystem_in_Userspace#Applications)
