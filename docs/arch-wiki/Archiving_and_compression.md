---
title: "Archiving and compression"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Archiving_and_compression"
license: "GFDL-1.3-or-later"
aliases: ["Archiver", "Decompress", "Extract", "Tar"]
categories: ["Data compression and archiving", "Command-line"]
revision: 880269
updated: "2026-06-28"
---

# Archiving and compression

The traditional Unix archiving and compression tools are separated according to the [Unix philosophy](https://en.wikipedia.org/wiki/Unix_philosophy):

- A [file archiver](https://en.wikipedia.org/wiki/File_archiver) combines several files into one archive file, e.g. *tar*.
- A [compression](https://en.wikipedia.org/wiki/Data_compression) tool compresses and decompresses data, e.g. *gzip*.

These tools are often used in sequence by firstly creating an archive file and then compressing it.

Of course there are also [tools that do both](Archiving_and_compression.md#archiving-and-compression-1), which tend to additionally offer encryption, error detection and recovery.

## Archiving only

| Name | Package | Manuals | Description |
|---|---|---|---|
| GNU [tar](https://en.wikipedia.org/wiki/tar_%28computing%29) | [tar](https://archlinux.org/packages/?name=tar) | [tar(1)](https://man.archlinux.org/man/tar.1), [info](https://www.gnu.org/software/tar/manual/html_chapter/index.html) | [Core utility](Core_utilities.md) for manipulating the ubiquitous tar archives (tarballs). |
| [libarchive](https://en.wikipedia.org/wiki/libarchive) | [libarchive](https://archlinux.org/packages/?name=libarchive) | [bsdtar(1)](https://man.archlinux.org/man/bsdtar.1)<br>[bsdcpio(1)](https://man.archlinux.org/man/bsdcpio.1) | Implementation of *tar* and *cpio* that also offers a library. Used by [pacman](https://wiki.archlinux.org/title/Pacman) and [mkinitcpio](Mkinitcpio.md). |
| [ar](https://en.wikipedia.org/wiki/ar_%28Unix%29) | [binutils](https://archlinux.org/packages/?name=binutils) | [ar(1)](https://man.archlinux.org/man/ar.1) | Legacy Unix archiver before *tar*. Today only used for creating [static library](https://en.wikipedia.org/wiki/Static_library) files. |
| GNU [cpio](https://en.wikipedia.org/wiki/cpio) | [cpio](https://archlinux.org/packages/?name=cpio) | [cpio(1)](https://man.archlinux.org/man/cpio.1). [info](https://www.gnu.org/software/cpio/manual/html_chapter/index.html) | File archiver via stdin/stdout, supports cpio and tar formats. |

> **Tip:** Both GNU and BSD tar automatically do decompression delegation for bzip2, compress, gzip, lzip, lzma, lzop, zstd, and xz compressed archives. Only BSD tar supports lz4 natively (but GNU tar can do an equivalent with `--use-compress-program=lz4`/`-Ilz4`). When creating archives both support the `-a` switch to automatically filter the created archive through the right compression program based on the file extension. While BSD tar recognizes compression formats based on the format, GNU tar only guesses based on the file extension.

See also [#Archiving only usage](Archiving_and_compression.md#archiving-only-usage).

## Compression tools

### Compression only

These compression programs implement their own file format.

| Name | Package | Manual | Ext | Tar ext | Description | Parallel implementations |
|---|---|---|---|---|---|---|
| [bzip2](https://en.wikipedia.org/wiki/bzip2) | [bzip2](https://archlinux.org/packages/?name=bzip2) | [bzip2(1)](https://man.archlinux.org/man/bzip2.1) | .bz2, .bz | .tbz2, .tbz | Uses the [Burrows–Wheeler algorithm](https://en.wikipedia.org/wiki/Burrows%E2%80%93Wheeler_transform). | [lbzip2](https://archlinux.org/packages/?name=lbzip2), [pbzip2](https://archlinux.org/packages/?name=pbzip2) |
| bzip3 | [bzip3](https://archlinux.org/packages/?name=bzip3) | [bzip3(1)](https://man.archlinux.org/man/bzip3.1) | .bz3 | .tbz3 | Uses the [Burrows–Wheeler algorithm](https://en.wikipedia.org/wiki/Burrows%E2%80%93Wheeler_transform). |  |
| [gzip](https://en.wikipedia.org/wiki/gzip) | [gzip](https://archlinux.org/packages/?name=gzip) | [gzip(1)](https://man.archlinux.org/man/gzip.1) | .gz, .z | .tgz, .taz | GNU zip, based on [DEFLATE](https://en.wikipedia.org/wiki/DEFLATE) algorithm. | [pigz](https://archlinux.org/packages/?name=pigz), [bgzip(1)](https://manpages.debian.org/latest/tabix/bgzip.1.en.html) (part of [htslib](https://aur.archlinux.org/packages/htslib/) (AUR)), [crabz](https://aur.archlinux.org/packages/crabz/) (AUR), [python-rapidgzip](https://archlinux.org/packages/?name=python-rapidgzip) |
| [lrzip](Lrzip.md) | [lrzip](https://archlinux.org/packages/?name=lrzip) | [lrzip(1)](https://man.archlinux.org/man/lrzip.1) | .lrz |  | Improved version of [rzip](https://en.wikipedia.org/wiki/rzip), uses multiple algorithms. | Is multithreaded by default |
| [LZ4](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) | [lz4](https://archlinux.org/packages/?name=lz4) | [lz4(1)](https://man.archlinux.org/man/lz4.1) | .lz4 |  | Written in C, focused on compression and decompression speed. | Is multithreaded by default. See <https://lz4.org/> for alternatives. |
| [lzip](https://en.wikipedia.org/wiki/lzip) | [lzip](https://archlinux.org/packages/?name=lzip) | [lzip(1)](https://man.archlinux.org/man/lzip.1) | .lz |  | Uses [LZMA](https://en.wikipedia.org/wiki/LZMA). | [plzip](https://aur.archlinux.org/packages/plzip/) (AUR) |
| [lzop](https://en.wikipedia.org/wiki/lzop) | [lzop](https://archlinux.org/packages/?name=lzop) | [lzop(1)](https://man.archlinux.org/man/lzop.1) | .lzo | .tzo | Uses the [LZO](https://en.wikipedia.org/wiki/Lempel%E2%80%93Ziv%E2%80%93Oberhumer) library ([lzo](https://archlinux.org/packages/?name=lzo)). |  |
| [xz](https://en.wikipedia.org/wiki/XZ_Utils) | [xz](https://archlinux.org/packages/?name=xz) | [xz(1)](https://man.archlinux.org/man/xz.1) | .xz, .lzma | .txz, .tlz | Uses [LZMA2](https://en.wikipedia.org/wiki/LZMA2). Default for GNU [coreutils](https://archlinux.org/packages/?name=coreutils) and kernel archive files. | Is multithreaded by default. An alternative is [pixz](https://archlinux.org/packages/?name=pixz). |
| [zstd](https://en.wikipedia.org/wiki/zstd) | [zstd](https://archlinux.org/packages/?name=zstd) | [zstd(1)](https://man.archlinux.org/man/zstd.1) | .zst |  | Uses [Zstandard](https://en.wikipedia.org/wiki/Zstandard) algorithm. | is multithreaded |

- Parallel implementations offer improved speeds by using multiple CPU cores.
- Tar extensions refers to compressed archives where `tar` and the compression tool is used, e.g. `.tzo` is `.tar.lzo`.
- See also [#Compression only usage](Archiving_and_compression.md#compression-only-usage).

### Archiving and compression

| Name | Packages | Manuals | Ext | Description |
|---|---|---|---|---|
| [7-Zip](7-Zip.md) | [7zip](https://archlinux.org/packages/?name=7zip) | [Official manual](https://7-zip.opensource.jp/chm/cmdline/index.htm) | .7z | A file archiver with a high compression ratio. |
| [DAR](https://en.wikipedia.org/wiki/Dar_%28disk_archiver%29) | [dar](https://aur.archlinux.org/packages/dar/) (AUR) | [dar(1)](http://dar.linux.free.fr/doc/man/dar.html) | .dar | Archiver to backup large live filesystems, takes care of hard links, [extended attributes](Extended_attributes.md), sparse files and inode types. |
| [GNU tar](https://en.wikipedia.org/wiki/tar_%28computing%29) | [tar](https://archlinux.org/packages/?name=tar) | [tar(1)](https://man.archlinux.org/man/tar.1), [info](https://www.gnu.org/software/tar/manual/html_chapter/index.html) | .tar.*compression-type* | Supports passing the archive for compression to [bzip2(1)](https://man.archlinux.org/man/bzip2.1), [xz(1)](https://man.archlinux.org/man/xz.1), [lzip(1)](https://man.archlinux.org/man/lzip.1), [lzma(1)](https://man.archlinux.org/man/lzma.1), [lzop(1)](https://man.archlinux.org/man/lzop.1), [gzip(1)](https://man.archlinux.org/man/gzip.1), [compress(1)](https://man.archlinux.org/man/compress.1), [zstd(1)](https://man.archlinux.org/man/zstd.1), as well as any other custom compression program. See [tar(1) § Compression options](https://man.archlinux.org/man/tar.1#Compression_options). |
| [libarchive](https://en.wikipedia.org/wiki/libarchive) | [libarchive](https://archlinux.org/packages/?name=libarchive) | [bsdtar(1)](https://man.archlinux.org/man/bsdtar.1) | .tar.*compression-type* | Has built-in compression options for bzip2, gzip, lrzip, lzma, lzop, lz4, zstd and xz. |
| [RAR](https://en.wikipedia.org/wiki/RAR_%28file_format%29) | [rar](https://aur.archlinux.org/packages/rar/) (AUR), [unrar](https://archlinux.org/packages/?name=unrar) | [rar(1)](https://manned.org/rar.1) | .rar | Both the format and the [rar](Rar.md) utility are proprietary. |
| [t2sz](https://github.com/martinellimarco/t2sz) | [t2sz](https://aur.archlinux.org/packages/t2sz/) (AUR) |  | .tar.zst .tzst | Tar archiving utility in C with member-aligned zstd-compression |
| [tarlz](https://lzip.nongnu.org/tarlz.html) | [tarlz](https://aur.archlinux.org/packages/tarlz/) (AUR) | [tarlz(1)](https://manpages.debian.org/latest/tarlz/tarlz.1.en.html) | .tar.lz .tlz | Tar archiving utility in C++ with member-aligned lzip compression |
| [ZIP](https://en.wikipedia.org/wiki/Zip_%28file_format%29) | [zip](https://archlinux.org/packages/?name=zip), [unzip](https://archlinux.org/packages/?name=unzip) | [zip(1)](https://man.archlinux.org/man/zip.1), [unzip(1)](https://man.archlinux.org/man/unzip.1) | .zip | Widely used outside of the Linux world. |
| [Unarchiver](https://en.wikipedia.org/wiki/The_Unarchiver) | [unarchiver](https://archlinux.org/packages/?name=unarchiver) | [unar(1)](https://man.archlinux.org/man/unar.1), [lsar(1)](https://man.archlinux.org/man/lsar.1) | *many* | Command-line tool of a Mac application, supports over 40 archive formats. |
| [ZPAQ](https://en.wikipedia.org/wiki/ZPAQ) | [zpaq](https://aur.archlinux.org/packages/zpaq/) (AUR) | [zpaq(1)](https://mattmahoney.net/dc/zpaqdoc.html) | .zpaq | A high compression ratio archiver written in C++, uses several algorithms. |
| [LHa](https://en.wikipedia.org/wiki/LHA_%28file_format%29) | [lhasa](https://archlinux.org/packages/?name=lhasa), [lha](https://aur.archlinux.org/packages/lha/) (AUR) | [lha(1)](https://man.archlinux.org/man/lha.1) | .lzh (on Amiga: .lha) | LZH/LHA archiver, supports the lh7-method. |
| [WinAce](https://en.wikipedia.org/wiki/WinAce) | [unace](https://archlinux.org/packages/?name=unace) | [unace(1)](https://manned.org/unace.1) | .ace | Both the [ACE](https://en.wikipedia.org/wiki/ACE_%28compressed_file_format%29) file format and the archiving tool are proprietary. |

See also [#Archiving and compression usage](Archiving_and_compression.md#archiving-and-compression-usage).

### Feature charts

Some of the tools above are capable of handling multiple formats, allowing for fewer installed packages.

#### Decompress

| Name | File | File | File | File | File | Archive | Archive | Archive | Archive |
|---|---|---|---|---|---|---|---|---|---|
| **Name** | **gzip** | **bzip2** | **LZMA** | **xz** | **zstd** | **ZIP** | **RAR** | **7z** | **CAB** |
| [gzip](https://archlinux.org/packages/?name=gzip) | Yes | No | No | No | No | Partial¹ | No | No | No |
| [7zip](https://archlinux.org/packages/?name=7zip) | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| [unarchiver](https://archlinux.org/packages/?name=unarchiver) | Yes | Yes | Yes | Yes | [No](https://github.com/MacPaw/XADMaster/issues/160) | Yes | Yes | Yes | Yes |
| [zstd](https://archlinux.org/packages/?name=zstd) | Yes | No | Yes | Yes | Yes | No | No | No | No |

1. [gunzip(1)](https://man.archlinux.org/man/gunzip.1) can only decompress single member ZIP files.

## Usage comparison

### Archiving only usage

| Name | Create archive | Extract archive | List content |
|---|---|---|---|
| [tar(1)](https://man.archlinux.org/man/tar.1) | `tar cfv archive.tar file1 file2` | `tar xfv archive.tar` | `tar -tvf archive.tar` |
| [cpio(1)](https://man.archlinux.org/man/cpio.1) | `ls file1 file2 \| cpio -o > archive.cpio` | `cpio -i -vd < archive.cpio` | `cpio -t < archive.cpio` |

### Compression only usage

| Name | Compress | Decompress | Decompress to stdout |
|---|---|---|---|
| [bzip2(1)](https://man.archlinux.org/man/bzip2.1) | `bzip2 file` | `bzip2 -d file.bz2` | `bzcat file.bz2` |
| [gzip(1)](https://man.archlinux.org/man/gzip.1) | `gzip file` | `gzip -d file.gz` | `zcat file.gz` |
| [lrzip(1)](https://man.archlinux.org/man/lrzip.1) | `lrzip file`<br>`lrztar folder` | `lrzip -d file.lrz`<br>`lrztar -d folder.tar.lrz` | `lrzcat file.lrz` |
| [lz4(1)](https://man.archlinux.org/man/lz4.1) | `lz4 file` | `lz4 file.lz4` | `lz4cat file.lz4` |
| [xz(1)](https://man.archlinux.org/man/xz.1) | `xz file` | `xz -d file.xz` | `xzcat file.xz` |
| [zstd(1)](https://man.archlinux.org/man/zstd.1) | `zstd file` | `zstd -d file.zst` | `zstdcat file.zst` |

### Archiving and compression usage

| Name | Compress | Decompress | Decompress to stdout | List content |
|---|---|---|---|---|
| [7z](https://7-zip.opensource.jp/chm/cmdline/index.htm) | `7z a archive.7z file1 file2` | `7z x archive.7z` | `7z e -so archive.7z file1` | `7z l archive.7z` |
| [dar(1)](https://manned.org/dar.1) | `dar -c archive -g file1 -g file2` | `dar -x archive` |  | `dar -l archive` |
| [tar(1)](https://man.archlinux.org/man/tar.1) | `tar acvf archive.format file1 file2` | `tar xfv archive.format` | `tar xfvO archive.format` | `tar tvf archive.format` |
| [rar(1)](https://manned.org/rar.1) | `rar a archive.rar file1 file2` | `rar x archive.rar` | `rar p -inul archive.rar file1` | `rar l archive.rar` |
| [zip(1)](https://man.archlinux.org/man/zip.1), [unzip(1)](https://man.archlinux.org/man/unzip.1) | `zip archive.zip file1 file2` | `unzip archive.zip` | `unzip -p archive.zip file1` | `unzip -l archive.zip` |
| [lha(1)](https://man.archlinux.org/man/lha.1) | `lha ao7 archive.lzh file1 file2` | `lha x archive.lzh` |  | minimal: `lha l archive.lzh` verbose: `lha v archive.lzh` |

## Convenience tools

See also [Bash/Functions#Extract](Bash/Functions.md#extract).

- **atool** — Script for managing file archives of various types.
  <https://www.nongnu.org/atool/> || [atool](https://archlinux.org/packages/?name=atool)

- **dtrx** — An intelligent archive extraction tool.
  <https://github.com/brettcs/dtrx> || [dtrx](https://aur.archlinux.org/packages/dtrx/) (AUR)

- **J7Z** — GUI for Linux in java which attempts to simplify data compression and backup. It can create 7z, BZip2, Zip, GZip, Tar archives.
  <https://sites.google.com/site/xavionsj7z> || [j7z](https://aur.archlinux.org/packages/j7z/) (AUR)

- **ouch** — A command line utility for easily compressing and decompressing files and directories.
  <https://github.com/ouch-org/ouch> || [ouch](https://archlinux.org/packages/?name=ouch)

- **patool** — Allows various archive types to be created, extracted, tested, listed, compared, searched and repacked.
  <https://wummel.github.io/patool/> || [patool](https://aur.archlinux.org/packages/patool/) (AUR)

- **python-unp** — Command line tool that can unpack archives easily.
  <https://github.com/mitsuhiko/unp> || [python-unp](https://aur.archlinux.org/packages/python-unp/) (AUR)

- **unp** — A script for unpacking a wide variety of archive formats.
  <https://tracker.debian.org/pkg/unp> || [unp](https://archlinux.org/packages/?name=unp)

- **unpack** — Wrapper script for handling multiple archive formats.
  <https://github.com/githaff/unpack> || [unpack-git](https://aur.archlinux.org/packages/unpack-git/) (AUR)

## Determining archive format

To extract an archive, its file format needs to be determined. If the file is properly named you can deduce its format from the file extension.

Otherwise you can use the [file](https://archlinux.org/packages/?name=file) tool, see [file(1)](https://man.archlinux.org/man/file.1).

## Esoteric, rare or deprecated tools

| Name | Packages | Ext | Description |
|---|---|---|---|
| [ARC](https://en.wikipedia.org/wiki/ARC_%28file_format%29) | [arc](https://aur.archlinux.org/packages/arc/) (AUR) | .arc, .ark | Was very popular during the early days of the dial-up BBS. Superseded by ZIP. |
| [ARJ](https://en.wikipedia.org/wiki/ARJ) | [arj](https://archlinux.org/packages/?name=arj) | .arj | An archiver used on DOS/Windows in mid-1990s. This is an open source clone. |
| [Cabinet](https://en.wikipedia.org/wiki/Cabinet_%28file_format%29) | [cabextract](https://archlinux.org/packages/?name=cabextract), [unshield](https://archlinux.org/packages/?name=unshield) | .cab, .exe | A variety of installation technologies in Windows use the CAB format. |
| [compress](https://en.wikipedia.org/wiki/compress) | [ncompress](https://archlinux.org/packages/?name=ncompress) | .Z | The de facto standard UNIX compression utility to success the Huffman-based [pack(1)](https://illumos.org/man/1/pack) before gzip become a thing. |
| [Inno Setup](https://en.wikipedia.org/wiki/Inno_Setup) | [innoextract](https://archlinux.org/packages/?name=innoextract) | .exe | Installers created by Inno Setup. |
| [PAR2](https://en.wikipedia.org/wiki/Parchive) | [par2cmdline](https://archlinux.org/packages/?name=par2cmdline) | .par2 | Parity archiver for increased data integrity. See also [Parchive](Parchive.md). |
| [shar](https://en.wikipedia.org/wiki/shar) | [sharutils](https://archlinux.org/packages/?name=sharutils) | .shar | Creates self-extracting archives that are valid shell scripts. |
| [Zoo](https://en.wikipedia.org/wiki/Zoo_%28file_format%29) | [zoo](https://aur.archlinux.org/packages/zoo/) (AUR) | .zoo | Was mostly popular on the [OpenVMS](https://en.wikipedia.org/wiki/OpenVMS) operating system before PKZIP became popular. |

## File system compression

Some [file systems](File_systems.md) support on-the-fly compression of file data:

- [Btrfs](Btrfs/configuring-the-file-system.md#compression) can be configured to compress individual files, directories, or entire volumes by default.
- On [ZFS](ZFS/tuning.md), compression can be enabled on pools or file systems.

## Device mapper compression

The open-sourced VDO project was integrated into the Linux kernel project, which provides a deduplication and compression device mapper layer in the interest of increasing storage efficiency. A userspace tools for managing VDO volumes is available in the AUR: [vdo](https://aur.archlinux.org/packages/vdo/) (AUR)

## Compression libraries

- **[Brotli](https://en.wikipedia.org/wiki/Brotli)** — Compression algorithm for data streams using the LZ77 algorithm, Huffman coding and 2nd order context modeling.
  <https://github.com/google/brotli> || [brotli](https://archlinux.org/packages/?name=brotli)

- **[libzip](https://en.wikipedia.org/wiki/libzip)** — Provides creation and extraction of ZIP files. Used by KDE and Deepin in place of the zip/unzip tools.
  <https://libzip.org> || [libzip](https://archlinux.org/packages/?name=libzip)

- **[zlib](https://en.wikipedia.org/wiki/zlib)** — Compression library implementing the deflate compression method found in gzip and PKZIP.
  <https://www.zlib.net/> || [zlib](https://archlinux.org/packages/?name=zlib)

- **[Zopfli](https://en.wikipedia.org/wiki/Zopfli)** — High compress ratio file compressor from Google, using a deflate-compatible algorithm called zopfli. Also available as compression level 11 in [pigz](https://archlinux.org/packages/?name=pigz).
  <https://github.com/google/zopfli> || [zopfli-git](https://aur.archlinux.org/packages/zopfli-git/) (AUR)

## Troubleshooting

### Garbled file names when extracted

See [Character encoding#Troubleshooting](Character_encoding.md#troubleshooting).

## See also

- [List of applications/Utilities#Archiving and compression tools](List_of_applications/Utilities/files.md#archiving-and-compression-tools)
- [List of applications/Multimedia#Image compression](List_of_applications/Multimedia/image.md#image-compression)
- [Wikipedia:Comparison of file archivers](https://en.wikipedia.org/wiki/Comparison_of_file_archivers)
- [Wikipedia:List of archive formats](https://en.wikipedia.org/wiki/List_of_archive_formats)
- [Wikipedia:Comparison of archive formats](https://en.wikipedia.org/wiki/Comparison_of_archive_formats)
