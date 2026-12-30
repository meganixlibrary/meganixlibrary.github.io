---
title: "Extended attributes"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Extended_attributes"
license: "GFDL-1.3-or-later"
aliases: ["Xattrs"]
categories: ["File systems"]
revision: 842114
updated: "2025-07-28"
---

# Extended attributes

**Related articles**

- [File permissions and attributes](File_permissions_and_attributes.md)
- [Capabilities](Capabilities.md)

From [xattr(7)](https://man.archlinux.org/man/xattr.7): "Extended attributes are name:value pairs associated permanently with files and directories". There are four extended attribute classes: security, system, trusted and user.

> **Warning:** By default, extended attributes are not preserved by [cp](Core_utilities.md), [rsync](Rsync.md), and other similar programs, see [#Preserving extended attributes](Extended_attributes.md#preserving-extended-attributes).

Extended attributes are also used to set [Capabilities](Capabilities.md).

## User extended attributes

User extended attributes can be used to store arbitrary information about a file. To create one:

```
$ setfattr --name=user.checksum --value="3baf9ebce4c664ca8d9e5f6314fb47fb" file.txt
```

Use getfattr to display extended attributes:

`$ getfattr --encoding=text --dump file.txt`
```
# file: file.txt
user.checksum="3baf9ebce4c664ca8d9e5f6314fb47fb"
```

To remove an extended attribute:

```
$ setfattr --remove=user.checksum file.txt
```

To find files with certain extended attributes use [rawhide](https://aur.archlinux.org/packages/rawhide/) (AUR):

```
$ rh /path/to/dir '"XATTR_REGEX".reea'
```

Some other user extended attributes include:

- `user.mime_type`: helps programs know mimetype and set it with less guesswork.
- `user.charset`: used by the Apache httpd module [mod_mime_xattr](http://0pointer.de/lennart/projects/mod_mime_xattr).
- `user.creator`: The name of the application that created the file.

XDG also proposes a set of standardized extended attributes to be used by programs:

- `user.xdg.comment`: supported by Dolphin and other file managers.
- `user.xdg.origin.url`: for files downloaded from a url.
- `user.xdg.robots.index`: "true" if a file is included in indexing, "false" otherwise
- `user.xdg.robots.backup`: "true" if a file is included in backup, "false" otherwise
- `user.xdg.language`
- `user.xdg.creator`
- `user.xdg.publisher`
- `user.xdg.origin.email.subject`
- `user.xdg.origin.email.from`
- `user.xdg.origin.email.message-id`

`user.xdg.tags` is not part of the official standard, but it has become a "de facto" standard as several popular programs have implemented support for it (see [#Software](Extended_attributes.md#software)). It is implemented as a [CSV](https://en.wikipedia.org/wiki/Comma-separated_values) list of user-specified tags for each file.

## Preserving extended attributes

| Command | Preserves by default?/Required flag |
|---|---|
| `cp` | `--archive`/`--preserve=all`/`--preserve=xattr` |
| `mv` | Yes¹ |
| `tar` | `--xattrs` for creation and `--xattrs-include='*'` for extraction |
| `bsdtar` | `-p` for extraction |
| [rsync](Rsync.md) | `-X, --xattrs` |
| [cpio](https://archlinux.org/packages/?name=cpio) | No |
| [gzip](https://archlinux.org/packages/?name=gzip) | No |
| [pax](https://archlinux.org/packages/?name=pax) | No |
| [syncthing](Syncthing.md) | by enabling [syncXattrs](https://docs.syncthing.net/advanced/folder-sync-xattrs) |

1. mv silently discards extended attributes when the target file system does not support them.

To preserve extended attributes with [text editors](List_of_applications/Documents/text-editors.md) you need to configure them to truncate files on saving instead of using [rename(2)](https://man.archlinux.org/man/rename.2). [\[1\]](https://unix.stackexchange.com/questions/45407)

Just like you should do for any other data you do not want to lose, you should make regular [backups](System_maintenance.md#backup) of your extended attributes. To make a full backup of the extended attributes of all files in the current directory (recursively):

```
$ getfattr --dump --recursive . > backup.txt
```

To restore a backup:

```
$ setfattr --restore=backup.txt
```

## Support

### File systems

All major Linux [file systems](File_systems.md) including [Ext4](Ext4.md), [Btrfs](Btrfs.md), [ZFS](ZFS.md), and [XFS](XFS.md) support extended attributes. The kernel allows to have extended attribute names of up to 255 bytes and values of up to 64 KiB, but [Ext4](Ext4.md) and [Btrfs](Btrfs.md) might impose smaller limits, requiring extended attributes to be within a "filesystem block".

[NTFS](NTFS.md) uses Alternative Data Streams to store user. The mount option `user_xattr` or `streams_interface=xattr` should be used by default. However, it might not be supported if mount option `streams_interface=windows` is used. [ntfs-3g](https://archlinux.org/packages/?name=ntfs-3g) supports mapping Alternative Data Streams to extended attributes in FUSE.

[NFS](NFS.md) supports extended attributes [since Linux 5.9](https://www.phoronix.com/news/Linux-5.9-NFS-Server-User-Xattr).

### Software

| Application | Supported extended attributes | Notes |
|---|---|---|
| [baloo](Baloo.md) | `user.xdg.tags`<br>`user.baloo.rating` |  |
| [caja](https://archlinux.org/packages/?name=caja) | Yes | Supported by caja-xattr-tags and caja.eiciel extensions. |
| [Chromium](Chromium.md) | [No](https://chromium.googlesource.com/chromium/src/+/a9b4fb70b4318b220deee0da7b1693d16b8ed071) | Used to support referrer and URL, but was disabled due to privacy and security concerns. See also [CVE-2018-20483](https://cve.circl.lu/cve/CVE-2018-20483). |
| [brave-bin](https://aur.archlinux.org/packages/brave-bin/) (AUR) | [No](https://github.com/brave/brave-browser/issues/2766) |  |
| [CURL](CURL.md) | `user.xdg.origin.url`<br>`user.xdg.referrer.url` | Enabled with `--xattr` flag. |
| [Dolphin](Dolphin.md) | `user.baloo.rating`<br>`user.xdg.comment`<br>`user.xdg.tags`<br>`user.kde.fm.viewproperties#1` | Dolphin provides comprehensive support for file tagging, including the ability to add tags to files through the context menu, and support for searching by file tags. Tags are stored as CSV in the `user.xdg.tags` attribute. See also [Dolphin#File tagging](Dolphin.md#file-tagging).<br>[\[2\]](https://bugs.kde.org/show_bug.cgi?id=322922), [\[3\]](https://bugs.kde.org/show_bug.cgi?id=116617) |
| [Dropbox](Dropbox.md) | `user.com.dropbox.attributes` |  |
| [emacs-vm](Emacs.md) | No | Resets mbox xattrs. |
| [Epiphany](GNOME/Web.md) | [No](https://gitlab.gnome.org/GNOME/epiphany/-/issues/2165) |  |
| [Exiftool](List_of_applications/Multimedia/metadata.md) | [No](https://exiftool.org/forum/index.php?topic=12762) |  |
| [fd](https://archlinux.org/packages/?name=fd) | [No](https://github.com/sharkdp/fd/issues/830) |  |
| [findutils](https://archlinux.org/packages/?name=findutils) | [No](https://savannah.gnu.org/bugs/?64605) |  |
| [Firefox](Firefox.md) | [No](https://bugzilla.mozilla.org/show_bug.cgi?id=665531) |  |
| [gallery-dl](https://aur.archlinux.org/packages/gallery-dl/) (AUR) | [No](https://github.com/mikf/gallery-dl/issues/4472) |  |
| [Gwenview](List_of_applications/Multimedia/image.md#graphical) | `user.xdg.tags` |  |
| [kfind](https://archlinux.org/packages/?name=kfind) | [No](https://bugs.kde.org/show_bug.cgi?id=473864) |  |
| [konqueror](https://archlinux.org/packages/?name=konqueror) | [No](https://bugs.kde.org/show_bug.cgi?id=473809) |  |
| kio | [\[4\]](https://bugs.kde.org/show_bug.cgi?id=116617) |  |
| [Nautilus](GNOME/Files.md) | [No](https://discourse.gnome.org/t/16892) | Full extended file attributes support can be added by the Nautilus extension from [eiciel](https://aur.archlinux.org/packages/eiciel/) (AUR). |
| [rclone](https://archlinux.org/packages/?name=rclone) | [No](https://forum.rclone.org/t/910) |  |
| [recoll](https://archlinux.org/packages/?name=recoll) | `user.xdg.tags` |  |
| [tagspaces](https://aur.archlinux.org/packages/tagspaces/) (AUR) | [No](https://trello.com/c/iapsXZZe/64-option-to-store-tags-in-file-using-extended-attributes-xattr) |  |
| [tmsu](https://aur.archlinux.org/packages/tmsu/) (AUR) | [No](https://github.com/oniony/TMSU/issues/10) |  |
| [Thunar](Thunar.md) | [No](https://gitlab.xfce.org/xfce/thunar/-/issues/1195) |  |
| [youtube-dl](https://aur.archlinux.org/packages/youtube-dl/) (AUR), [yt-dlp](Yt-dlp.md) | `user.xdg.referrer.url`<br>`user.dublincore.title`<br>`user.dublincore.date`<br>`user.dublincore.description`<br>`user.dublincore.contributor`<br>`user.dublincore.format` | Enabled with `--xattrs` flag. |
| [Wget](Wget.md) | `user.xdg.origin.url`<br>`user.xdg.referrer.url` | Enabled with `--xattrs` flag. |
| [webkit](https://en.wikipedia.org/wiki/webkit) | [No](https://bugs.webkit.org/show_bug.cgi?id=260778) |  |

## Other tagging systems

It might not be possible to use extended attributes due to lack of support of either the file system or software. For this reason, many media formats store metadata included in the file format that can be viewed using programs like [Exiftool](List_of_applications/Multimedia/metadata.md) or more specified ones like [id3](https://aur.archlinux.org/packages/id3/) (AUR) for audio.

- For all files: [Exiftool](List_of_applications/Multimedia/metadata.md)
- For audio: [Audio tag editors](List_of_applications/Multimedia/audio/audio-tag-editors.md)
- For video: [ffprobe(1)](https://man.archlinux.org/man/ffprobe.1) from [FFmpeg](FFmpeg.md)

### gvfs

Another filesystem-independent workaround is Gnome virtual filesystem: [gvfs](https://archlinux.org/packages/?name=gvfs) which is used to store metadata (gvfsd-metadata). For example, Firefox [stores metadata](https://hg.mozilla.org/mozilla-central/file/tip/toolkit/components/downloads/DownloadPlatform.cpp) this way and can be viewed with:

```
$ gio info --attributes=metadata:: downloaded.html
```

Other programs that use this approach include:

- [Thunar](Thunar.md): to save file color highlights.

## See also

- [XDG guidelines for extended attributes](https://www.freedesktop.org/wiki/CommonExtendedAttributes)
- [wikipedia:Extended file attributes#Linux](https://en.wikipedia.org/wiki/Extended_file_attributes#Linux)
- [Extended attributes: the good, the not so good, the bad.](https://www.lesbonscomptes.com/pages/extattrs.html)
