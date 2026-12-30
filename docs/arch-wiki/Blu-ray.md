---
title: "Blu-ray"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Blu-ray"
license: "GFDL-1.3-or-later"
categories: ["Multimedia", "Optical disc"]
revision: 887673
updated: "2026-10-13"
---

# Blu-ray

**Related articles**

- [Optical disc drive](Optical_disc_drive.md)

This article is designed to help Linux users to play the Blu-ray discs they have legally purchased on their computers.

> **Note:** Since no commercial Blu-ray player software is available on their system, Linux users have to use open-source libraries capable of handling the DRM schemes that protect these disc contents. This is legal in most countries where interoperability allows this.

## How it works

### Blu-ray DRM

Contrary to the DVD CSS, which was definitely compromised once the unique encryption key had been discovered, Blu-ray uses stronger DRM mechanisms, which makes it a lot more difficult to manage. Firstly, the AACS standard uses a lot more complicated cryptographic process to protect the disc content, but also allows the industry to revoke compromised keys and distribute new keys through new discs. Secondly, Blu-ray may also use another layer of protection: BD+. Although most of commercial discs use AACS, a few of them additionally use BD+. In 2007, the AACS system was compromised and decryption keys were published on the Internet. Many decryption programs were made available, but the interest to Linux users was the capability of playing their discs - legally purchased - on their computers. Although the industry was able to revoke the first leaked decryption keys, new keys are regularly published in a cat and mouse play.

#### AACS

The AACS specification and decryption process are publicly available at [\[1\]](https://aacsla.com/aacs-specifications/). Many articles and research papers describe it in detail at [\[2\]](https://forum.doom9.org/showthread.php?t=122363), [\[3\]](https://web.archive.org/web/20170809220215/http://cacr.uwaterloo.ca/~dstinson/papers/AACS-journal.pdf) or [\[4\]](https://www.iis.sinica.edu.tw/papers/lcs/5007-F.pdf).

[libaacs](https://archlinux.org/packages/?name=libaacs) is a research project from the VideoLAN developer team to implement the Advanced Access Content System specification, and distributed as an open-source library [\[5\]](https://www.videolan.org/developers/libaacs.html). This project does not offer any key or certificate that could be used to decode encrypted copyrighted material. However, combined with a key database file, it is possible to use it to play Blu-ray discs that use the AACS standard. This file is called `KEYDB.cfg` and is accessed by libaacs in `$XDG_CONFIG_DIRS/aacs`. The format of this file is available at [\[6\]](https://code.videolan.org/videolan/libaacs/-/blob/master/KEYDB.cfg).

##### AACS decryption process

The AACS decryption process for a protected disc by a licensed player goes through four stages:

1. The software/embedded player's Device Keys, together with the disc's Media Key Block (MKB) data are used to retrieve a "Processing Key", and with that (plus another datum from the MKB) to compute the Media Key.
2. That Media Key, together with the disc's Volume ID (VID) obtained by the player presenting a valid Host Certificate to the drive is used to compute the Volume Unique Key (VUK).
3. This VUK is used to unscramble the disc's scrambled Title Keys.
4. Finally those Title Keys unscramble the disc's protected media content.

Note that it is the disc that contains the MKB. MKBs have been renewed since the first commercial Blu-ray release in 2006. The latest MKB is version 78, and many discs actually share the same MKB. The software player provides the Host key and certificate, whereas the drive contains a list of the Host key/certificates that have been revoked. Host key/certification revocation occurs when a newer disc (containing a higher MKB than the previous played disc) is decrypted, or played, or attempted to decrypt or play (the mere insertion of a disc does not update the drive). When this happens, the drive forever loses its capability to use older Host key/certificates.

Using [libaacs](https://archlinux.org/packages/?name=libaacs), the decryption process can skip some of these stages to reach the last step, which allows the media player to play the disc. This is either by providing in the `KEYDB.cfg` file either (or both):

- a valid (corresponding to the MKB version of the disc) Processing key and a valid (i.e. non revoked by the drive) Host key/certificate
- a valid VUK for the specific disc.

If libaacs finds a valid processing key for the disc MKB version as well as a valid Host key and certificates, it can start the decryption process from step 2. However, the Host key/certificates are regularly revoked through the propagation of new Blu-ray discs. Once revoked, a drive is not able to read both new and older discs. This is usually irreversible and can only be fixed by providing a more recent Host key/certificate (for Windows users, this corresponds to updating their software player). The advantage of this method is that until the Host key/certificate is revoked, and as long as the disc uses an MKB version for which the Processing key is known, libaacs is able to compute the VUK of any disc.

Thankfully, in case no valid Processing key is available and/or the Host certificate has been revoked, libaacs has an alternative way to decrypt a disc: by providing a valid VUK in the `KEYDB.cfg` file. This allows libaacs to skip directly to step 3. Contrary to the Processing keys, VUKs are unique and specific to one disc ; however the great advantage is that once computed the VUK cannot be revoked. Note that if libaacs is able to perform step 2 (with a valid Host key/certificate), then it stores the VUK calculated in step 3 in `~/.cache/aacs/vuk`. At subsequent viewings of the same disc, libaacs can reuse the stored VUK. Thus it may be a good idea to backup these VUKs or, even better, share them online.

There have been several efforts to compile VUKs from various sources. Early attempts were provided in various forums, such as [Doom9.org](https://forum.doom9.org/forumdisplay.php?f=9). As the community got organised, a centralised VUK database was created at [\[7\]](https://web.archive.org/web/20170726015555/http://www.labdv.com/aacs) with more than 24,000 published VUKs ; however, this website appears to be no longer maintained. A new initiative by the author of the [FindVUK tool](https://forum.doom9.org/showthread.php?t=172472) was then created at <https://fvonline-db.bplaced.net/> with more than 150,000 downloadable entries, which makes it the most comprehensive source of public VUKs available.

#### BD+

BD+ is an additional but optional component of the Blu-ray DRM. In December 2013, VideoLAN released the long awaited [libbdplus](https://aur.archlinux.org/packages/libbdplus/) (AUR) which provides experimental support for BD+ decryption. The library does not provide keys or certificates required for BD+ decryption, you need to retrieve and install them separately.

BD+ mainly works by adding errors to the video stream, not enough to make it unwatchable but enough to make it unpleasant to watch due to near constant artifacting. These are fixed in official players by using "fixup tables", which are downloaded from the internet and provide a mapping to convert the broken video stream into the correct video stream.

## Playback

### Preparation

1. [Install](Help/Reading.md#installation-of-packages) [libbluray](https://archlinux.org/packages/?name=libbluray) and [libaacs](https://archlinux.org/packages/?name=libaacs).
2. Download a `KEYDB.cfg` file (uppercase matters) from [\[8\]](https://fvonline-db.bplaced.net/) and copy it in the directory `~/.config/aacs` or `/etc/xdg/aacs`. This file contains VUK data required for attempting the decryption process described below for more than 90,000 discs. Note that all languages contain the same information to read a disc, only the name of the disc is translated. You may want to update this file regularly, as new versions are provided from time to time.
3. Optionally, copy the PK and Host K/C data provided at [\[9\]](https://forum.doom9.org/showpost.php?p=1883655&postcount=3) at the beginning of that `KEYDB.cfg` file. This provides PK and Host K/C data for discs up to MKB v68. This is only necessary for discs that may not already be listed in the VUK list, and will only work for drives that have never read a disc using MKB v70 or above.
4. If necessary (i.e. if volumes are not mounted automatically on your system), mount the disc to a directory, *e.g.*:
   ```
   # mount /dev/sr0 /media/blurays
   ```

### Querying your disc

The `bd_info` tool that comes with [libbluray](https://archlinux.org/packages/?name=libbluray) is a useful tool to identify what specific encryption and DRM schemes are used on your target disc and whether it is decryptable with your current setup. For example:

`# bd_info /dev/sr0`
```
Using libbluray version 1.2.1
aacs.c:597: Error calculating media key. Missing right processing key ?
mmc.c:386: AACS not active or supported by the drive
bluray.c:1091: WARNING: BluRay profile 6 BD-J menu support is experimental
Volume Identifier   : TITLE
BluRay detected     : yes
First Play supported: yes
Top menu supported  : yes
HDMV titles         : 8
BD-J titles         : 3
UNSUPPORTED titles  : 0

BD-J detected       : yes
Java VM found       : yes
BD-J handled        : yes
BD-J organization ID: XXXXX
BD-J disc ID        : XX000000000000000000000000XXXXX

AACS detected       : yes
libaacs detected    : yes
Disc ID             : XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
AACS MKB version    : 76
AACS handled        : yes

BD+ detected        : no
...
```

Note the `AACS handled: yes` that indicates this disc is decryptable and playback should not be an issue.

### Decryption process

Launch a Blu-ray software player, such as VLC, and try to play the disc (on VLC, select *Media > Open Disc*, then in the *Disc* tab, choose *Blu-ray*. Be sure *No disc Menus* is checked.). The software player will then apply the decryption process described below:

1. The user starts playing a Blu-ray with a video player having libbluray and libaacs support.
2. If the BR disc is not scrambled with AACS, go to 4.1.
3. If the BR disc is scrambled with AACS, libaacs will:
   1. Check if a valid VUK for the disc is already available in `~/.cache/aacs/vuk/`. If yes, go to step 4.1, if not continue to next step.
   2. Read `$XDG_CONFIG_DIRS/KEYDB.cfg`:
      1. If a valid VUK is available, go to 4.1, if not continue to next step.
      2. If a valid PK (*i.e.* corresponding to the disc MKB version) and a valid (non-revoked by drive) Host key/certificate is available, libaacs will attempt to compute the VUK. The VUK is then stored in `~/.cache/aacs/vuk` for future use. Go to step 4.1. If no valid PK/HKC are available, go to step 4.2.
4. Result
   1. The software player is able to play the disc content.
   2. The software player fails to read the disc content.

#### Decrypting using VUK (step 3.1 or 3.2.1)

Using the VUK specific to your disc will always work, and cannot be revoked by the industry, as it is the most downstream decryption key for a Blu-ray disc. However, there is one unique VUK per disc, corresponding to one VID, making this method rely on VUK lists or databases. The VUK will be known if either of these are true:

- decrypting using PK and Host K/C described below has worked once, and the generated VUK for your disc has been stored in `~/.cache/aacs/vuk`, or
- the valid VUK for your disc has been obtained from a third party (*i.e.* is available in `KEYDB.cfg`). This allows you to read a disc, even if the PK and host key/certificate have been revoked for your disc MKB version.

If none of these are true, then the software player will attempt decrypting the disc using the second method.

#### Decrypting using PK and Host K/C (step 3.2.2)

This method uses the Processing keys and a Host Key/Certificate present at the beginning of the `KEYDB.cfg` file and will only work if they have not been revoked in your drive.

> **Note:** As of August 2019, latest commercial Blu-ray discs come with MKB v70. Because the latest publicly available PK and Host K/C are valid up to MKB v68, this method can only be used for drives that have only opened discs using MKB v68 or below. If you have opened a disc using MKB v70 or above, all publicly known Host K/C have been revoked on your drive, and you can only rely on the [former](Blu-ray.md#decrypting-using-vuk-step-31-or-321) method.

If this method is successful, after you play the disc, libaacs will store the VUK in `~/.cache/aacs/vuk`. The filename is the disc ID and its content is the VUK itself. VLC will reuse this VUK even if it does not find a valid `KEYDB.cfg` file, so it could be a good idea to backup this directory for the future.

#### BD+ support

[libbdplus](https://aur.archlinux.org/packages/libbdplus/) (AUR) provides experimental support for BD+ decryption, but if this fails, users will have to use commercial solutions, such as [makemkv](https://aur.archlinux.org/packages/makemkv/) (AUR) or [DVDFab](Blu-ray.md#see-also) (under Wine).

Since version 0.2.0, libbdplus supports cached tables that are used to correct the streams, thus circumventing the need to fully emulate the BD+ virtual machine.

In order for libbdplus to work, the following preparation needs to be done:

1. Download the BD+ virtual machine files and the archives of the cached tables from the Doom9’s forum [\[10\]](https://forum.doom9.org/showthread.php?t=176924).
2. Move the virtual machine files to `~/.config/bdplus/vm0/`.
3. Extract the cached tables and move them to `~/.cache/bdplus/convtab/`.

Now, when playing a BD+ protected disc, libbdplus should find the appropriate table and fix the stream.

#### Firmware

> **Warning:** Like any other firmware flash, be very careful - there is the possibility of bricking your device.

Some Blu-ray drives are designed to perform decryption on the drive itself (at least for certain types of discs such as UHD 4K discs). These drives do not allow reading the raw encrypted data from the disc as Linux software like VLC requires. However, you may be able to flash your drive with custom firmware that enables the entire disc to be read. Such firmware may also enable you to read the disc's Volume ID without needing a Host Certificate, which would enable derivation of the VUK if you also have a valid Media Key. Running with custom firmware is referred to as [LibreDrive](https://forum.makemkv.com/forum/viewtopic.php?t=18856) mode.

`makemkvcon`, which is part of MakeMKV, may work to flash your drive, but the last version of makemkvcon that works on Linux is [1.17.7](https://www.makemkv.com/download/old/makemkv-bin-1.17.7.tar.gz) which must be manually downloaded. You can run `./bin/amd64/makemkvcon` from the extracted tarball without running `make install` if you have [makemkv](https://aur.archlinux.org/packages/makemkv/) (AUR) already installed. Carefully follow the instructions in the [Ultimate UHD Drives Flashing Guide](https://forum.makemkv.com/forum/viewtopic.php?t=19634) to determine what firmware to use and when options like `enc` are required.

Once flashed, the new firmware is persistent. Nevertheless, some drives need MakeMKV to send a command that puts the drive into the correct mode. If VLC still cannot read the disc, try opening MakeMKV in the background before opening VLC.

### Media players

These are media players capable of using libbluray and libaacs to play AACS-scrambled Blu-ray discs.

#### mplayer

To play Blu-ray discs in mplayer the basic playback command is:

```
$ mplayer br:////bluray/mount/dir
```

or:

```
$ mplayer br://title number -bluray-device /bluray/mount/dir
```

##### Stuttering video

It is likely that you will need to enable hardware acceleration and multi core CPU support for the Blu-ray to play smoothly.

For nvidia cards, enable hardware acceleration by installing libvdpau and using the option `--hwdec=auto` with mplayer. e.g:

```
$ mplayer --hwdec=auto br:////bluray/mount/dir
```

For multi core CPU support use the options `--vd-lavc-threads=N`, where `N` is the number of cores, e.g:

```
$ mplayer --vd-lavc-threads=4 br:////bluray/mount/dir
```

##### Incorrect audio language

You can scroll through the playback languages using the `#` key.

##### Out-of-sync audio

From your first mplayer output, you must find the codec used for the Blu-ray. It will be at the end of the line "Selected video codec".

For H.264 discs use the option `-vc ffh264vdpau`. e.g:

```
$ mplayer -vc ffh264vdpau br:////bluray/mount/dir
```

For VC-1 discs use `-vc ffvc1vdpau`. e.g:

```
$ mplayer -vc ffvc1vdpau br:////bluray/mount/dir
```

For MPEG discs use `-vc ffmpeg12vdpau`. e.g:

```
$ mplayer -vc ffmpeg12vdpau br:////bluray/mount/dir
```

#### mpv

Blu-Ray playback can simply be achieved with:

```
$ mpv bd://title/device
```

#### VLC

[Install](Help/Reading.md#installation-of-packages) [vlc-plugin-bluray](https://archlinux.org/packages/?name=vlc-plugin-bluray). Note that this package is installed by both [vlc-plugins-extra](https://archlinux.org/packages/?name=vlc-plugins-extra) and [vlc-plugins-all](https://archlinux.org/packages/?name=vlc-plugins-all).

Start playback with:

```
$ vlc bluray:///bluray/mount/dir
```

VLC can also play Blu-ray discs without mounting, directly from the block device:

```
$ vlc bluray:///dev/sr0
```

##### Blu-ray menus do not load with "Failed to start bluray playback. Please try without menu support."

Some Blu-ray disc menus may not work with [Java](Java.md) 18 or above. [Installing](Help/Reading.md#installation-of-packages) [jre17-openjdk](https://archlinux.org/packages/?name=jre17-openjdk) and [switching to it](Java.md#switching-between-jvm) may allow these menus to function:

```
# archlinux-java set java-17-openjdk
```

Alternatively, start the Blu-ray without menus, by checking the "No disc menus" checkbox in VLC's "Open Media" dialog (*VLC > Open Disc*).

##### VLC loading endlessly

If VLC is endlessly loading the video without giving an error message, see [VLC media player#Media does not load](VLC_media_player.md#media-does-not-load).

#### xine

Start playback with:

```
$ xine bluray:///bluray/mount/dir
```

### Troubleshooting

#### Absent KEYDB.cfg file

If a valid VUK is found in `~/.cache/aacs/vuk`, then libaacs does not need to use `KEYDB.cfg` to decrypt the content. However, a `KEYDB.cfg` file in `$XDG_CONFIG_DIRS/aacs/` is still required (even if that file is empty).

#### Revoked Host key/certificate

Unfortunately, what may happen when trying to play a newer Blu-ray disc is the revocation of host key/certificates (which are keys of licensed software players) by your drive. When this happens, [aacskeys](https://aur.archlinux.org/packages/aacskeys/) (AUR) will return this message:

```
The given Host Certficate / Private Key has been revoked by your drive.
```

This is part of the AACS protection scheme: editors are able to revoke old software player host keys that have leaked on the Internet and distribute the lists on newer commercial disc releases. This is irreversible and cannot be fixed even after reflashing the drive. The only two ways to correct this would be:

- to update the host key/certificate part in `KEYDB.cfg` to ones that have not been revoked (yet)
- to add in `KEYDB.cfg` the VUK of each specific disc instead, [as explained above](Blu-ray.md#decrypting-using-vuk-step-31-or-321). VUKs cannot be revoked by the industry.

When a disc (using mplayer or vlc) is successfully decrypted, libaacs will store the VUK in `~/.cache/aacs/vuk`. If the host key/certificate in `KEYDB.cfg` is subsequently revoked, VLC will still be able to use the stored VUK, so it could be a good idea to backup the `~/.cache/aacs` directory for the future.

#### Using aacskeys

Install [aacskeys](https://aur.archlinux.org/packages/aacskeys/) (AUR). You need to run [aacskeys](https://aur.archlinux.org/packages/aacskeys/) (AUR) from a directory that contains valid host key/certificate and processing keys:

```
$ cd /usr/share/aacskeys
```

and run:

```
$ aacskeys /bluray/mount/dir
```

eg:

$ cd /usr/share/aacskeys && aacskeys /media/blurays

If you wish, you may add the Blu-ray to the key database: edit `$XDG_CONFIG_DIRS/KEYDB.cfg` and add the information output by aacskeys using this syntax:

```
0xunit key file hash = Film Title    | V | 0xvolume unique key
```

##### If aacskeys is not able to generate the key

Try [makemkv](https://aur.archlinux.org/packages/makemkv/) (AUR), it may give you clearer error messages if nothing else.

#### If you have the corresponding VUK but the Blu-ray will not play

Some drives need the sg module loaded.

```
# modprobe sg
```

## See also

Below are some options for Blu-ray/HD-DVD decryption users can employ to backup a commercial Blu-ray movie under Fair Use guidelines:

- [aacskeys](https://aur.archlinux.org/packages/aacskeys/) (AUR)—Open-source program to retrieve decryption keys for HD discs.
- [Aiseesoft Blu-ray Player](https://www.aiseesoft.com/blu-ray-player/)—Commercial software player for Windows and Mac, works fine using [Wine](Wine.md).
- [Blu-ray playback with libaacs and libbdplus](https://forum.doom9.org/showthread.php?t=176924)—Doom9's forum thread.
- [DVDFab HD Decrypter](https://www.dvdfab.cn/dvdfab-hd-decrypter.htm)—Free part of commercial software for Windows and Mac; works fine using Wine, for more information see the [AppDB entry](https://appdb.winehq.org/objectManager.php?sClass=application&iId=2377).
- [MakeMKV](https://www.makemkv.com/) ([makemkv](https://aur.archlinux.org/packages/makemkv/) (AUR))—Closed-source DVD and Blu-ray to [Matroska](https://en.wikipedia.org/wiki/Matroska) converter. It has a [native Linux version](https://forum.makemkv.com/forum/viewforum.php?f=3).
