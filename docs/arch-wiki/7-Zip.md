---
title: "7-Zip"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/7-Zip"
license: "GFDL-1.3-or-later"
aliases: ["7z", "P7zip"]
categories: ["Data compression and archiving"]
revision: 884438
updated: "2026-09-07"
---

# 7-Zip

**Related articles**

- [Archiving and compression](Archiving_and_compression.md)

[7-Zip](https://www.7-zip.org/) is a file archiver with a high compression ratio. It was previously provided by the *p7zip* package.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [7zip](https://archlinux.org/packages/?name=7zip) package.

The command to run the program is the following:

```
$ 7z
```

Alternatively, [bsdtar(1)](https://man.archlinux.org/man/bsdtar.1) provides 7z archive support and is included within the [libarchive](https://archlinux.org/packages/?name=libarchive) package.

## Examples

> **Warning:** Do not use 7z format for backup purposes, because it does not save owner/group of files.

Add a file/directory to the archive (or create a new one):

```
$ 7z a archive_name file_name
```

Also, it is possible to set a password with the flag `-p`, and hide the structure of the archive with the flag `-mhe=on`:

> **Warning:** Using the `-p` flag will ask you to enter a password on the command line. As of version 24.09, what you provide at the `Enter password:` prompt is no longer hidden; what you type is visible, and no password confirmation is requested.

```
$ 7z a archive_name file_name -p -mhe=on
```

Update existing files in the archive or add new ones:

```
$ 7z u archive_name file_name
```

List the content of an archive:

```
$ 7z l archive_name
```

Extract all files from an archive to the current directory:

```
$ 7z x archive_name
```

Extract into a specific (possibly new) directory:

```
$ 7z x -odirectory_name archive_name
```

Check integrity of the archive:

```
$ 7z t archive_name
```

## Differences between 7z, 7za and 7zr binaries

The package includes three binaries:

- `7z` uses plugins to handle archives.
- `7za` is a stand-alone executable that handles fewer archive formats than 7z.
- `7zr` is a stand-alone executable. It is a "light-version" of 7za that only handles 7z archives. In contrast to 7za, it cannot handle encrypted archives.

## See also

- [Wikipedia:7-Zip](https://en.wikipedia.org/wiki/7-Zip)
- [7-Zip homepage](https://www.7-zip.org/)
- [Official manual](https://7-zip.opensource.jp/chm/cmdline/index.htm)
