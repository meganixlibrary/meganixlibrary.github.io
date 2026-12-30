---
title: "Optical disc drive"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Optical_disc_drive"
license: "GFDL-1.3-or-later"
aliases: ["DVD Writing", "Optical Disc Drive"]
categories: ["Multimedia", "Optical disc"]
revision: 883746
updated: "2026-08-21"
---

# Optical disc drive

**Related articles**

- [Codecs](Codecs_and_containers.md)
- [MPlayer](MPlayer.md)
- [dvdbackup](Dvdbackup.md)
- [MEncoder](MEncoder.md)
- [Blu-ray](Blu-ray.md)
- [Convert any Movie to DVD Video](Convert_any_Movie_to_DVD_Video.md)

From [Wikipedia](https://en.wikipedia.org/wiki/Optical_disc_drive):

In computing, an optical disc drive (ODD) is a disc drive that uses laser light or electromagnetic waves within or near the visible light spectrum as part of the process of reading or writing data to or from optical discs. Some drives can only read from discs, but recent drives are commonly both readers and recorders, also called burners or writers. Compact discs, DVDs, and Blu-ray discs are common types of optical media which can be read and recorded by such drives. Optical drive is the generic name; drives are usually described as "CD" "DVD", or "Blu-ray", followed by "drive", "writer", etc.

## Burning

> **This article or section needs expansion.** **Reason:** Are any command-line tools to arrange files into volumes to fit on a disc (like GAFFitter or cdrkit's dirsplit) packaged for Arch Linux? (Discuss in [Talk:Optical disc drive](https://wiki.archlinux.org/title/Talk:Optical_disc_drive))

> **Warning:** The quality of optical drives and the discs themselves varies greatly. Generally, using a slow burn speed is recommended for reliable burns. If you are experiencing unexpected behaviour from the disc, try burning at the lowest speed supported by your burner.

The burning process of optical disc drives consists of creating or obtaining an image and writing it to an optical medium. The image may in principle be any data file. If you want to mount the resulting medium, then it is usually an ISO 9660 file system image file. Audio and multi-media CDs are often burned from a *.bin* file, under control of a *.toc* file or a *.cue* file which tell the desired track layout.

### Install burning utilities

If you want to use programs with graphical user interface, then follow [#Burning CD/DVD/BD with a GUI](Optical_disc_drive.md#burning-cddvdbd-with-a-gui).

The programs listed here are command line oriented. They are the back ends which are used by most free GUI programs for CD, DVD, and BD. GUI users might get to them when it comes to troubleshooting or to scripting of burn activities.

You need at least one program for creation of file system images and one program that is able to burn data onto your desired media type.

Available programs for ISO 9660 image creation are:

- [mkisofs(8)](https://man.archlinux.org/man/mkisofs.8) from [cdrtools](https://archlinux.org/packages/?name=cdrtools)
- [xorriso(1)](https://man.archlinux.org/man/xorriso.1) and [xorrisofs(1)](https://man.archlinux.org/man/xorrisofs.1) from [libisoburn](https://archlinux.org/packages/?name=libisoburn)

The traditional choice is *mkisofs*, because it is the older one.

Available programs for burning to media are:

- [cdrdao(1)](https://man.archlinux.org/man/cdrdao.1) from [cdrdao](https://archlinux.org/packages/?name=cdrdao) (CD only, TOC/CUE/BIN only)
- [cdrecord(1)](https://man.archlinux.org/man/cdrecord.1) from [cdrtools](https://archlinux.org/packages/?name=cdrtools)
- [cdrskin(1)](https://man.archlinux.org/man/cdrskin.1) from [libburn](https://archlinux.org/packages/?name=libburn)
- [growisofs(1)](https://man.archlinux.org/man/growisofs.1) from [dvd+rw-tools](https://archlinux.org/packages/?name=dvd%2Brw-tools) (DVD and BD only)
- [xorriso(1)](https://man.archlinux.org/man/xorriso.1) and [xorrecord(1)](https://man.archlinux.org/man/xorrecord.1) from [libisoburn](https://archlinux.org/packages/?name=libisoburn)

The traditional choices are *cdrecord* for CD and *growisofs* for DVD and Blu-ray Disc, because *cdrecord* was first to offer CD writing without description file and *growisofs* was first to offer writing to DVD and BD without artificial restrictions by the burn program. For writing TOC/CUE/BIN files to CD, install [cdrdao](https://archlinux.org/packages/?name=cdrdao).

The free GUI programs for CD, DVD, and BD burning depend on at least one of the above packages.

*xorrisofs* supports the *mkisofs* options which are shown in this document.

*cdrskin* supports the shown *cdrecord* options; *xorrecord* also supports those which do not deal with audio CD.

### Making an ISO image from existing files

The simplest way to create an ISO image is to first copy the needed files to one directory, for example: `./for_iso`.

Then generate the image file with *mkisofs*:

```
$ mkisofs -V "ARCHIVE_2013_07_27" -J -r -o isoimage.iso ./for_iso
```

Each of those options are explained in the following sections.

#### Basic options

- **`-V`**: Specifies the name (that is assigned to) of the file system. The ISO 9660 standard specs impose the limitations of 32-character string length, as well as limiting the characters allowed to sets of: "A" to "Z", "0" to "9", and "\_". This volume label will probably show up as mount point if the medium is mounted automatically.
- **`-J`**: Enables [Joliet](https://en.wikipedia.org/wiki/Joliet_%28file_system%29) extension, which allocates special space to store file names in Unicode (up to 64 UTF-16 characters for each file).
- **`-joliet-long`**: Increases maximum length of file names from 64 to 103 UTF-16 characters in Joliet table. Non-compliant to Joliet specs and not commonly supported.
- **`-r`**: Enables [Rock Ridge](https://en.wikipedia.org/wiki/Rock_Ridge) extension, which adds POSIX file system semantics to an image, including support of long 255-character filenames and Unix-style file permissions.
- **`-o`**: Sets the file path for the resulting ISO image.

#### graft-points

It is also possible to let *mkisofs* to collect files and directories from various paths

```
$ mkisofs -V "BACKUP_2013_07_27" -J -r -o backup_2013_07_27.iso \
  -graft-points \
  /photos=/home/user/photos \
  /mail=/home/user/mail \
  /photos/holidays=/home/user/holidays/photos
```

`-graft-points` enables the recognition of *pathspecs* which consist of a target address in the ISO file system (e.g. `/photos`) and a source address (e.g. `/home/user/photos`). Both are separated by a "=" character.

So this example puts the directories `/home/user/photos`, `/home/user/mail` and `/home/user/holidays/photos`, respectively in the ISO image as `/photos`, `/mail` and `/photos/holidays`.

Programs *mkisofs* and *xorrisofs* accept the same options. For secure backups, consider using *xorrisofs* with option `--for_backup`, which records eventual ACLs and stores an MD5 checksum for each data file.

See the [mkisofs(8)](https://man.archlinux.org/man/mkisofs.8) and [xorrisofs(1)](https://man.archlinux.org/man/xorrisofs.1) man pages for more info about their options.

### Mounting an ISO image

You can mount an ISO image if you want to browse its files. To mount the ISO image, we can use:

```
# mount -t iso9660 -o ro,loop /path/to/file.iso /mount-point
```

Do not forget to unmount the image when your inspection of the image is done:

```
# umount /mount-point
```

See also [Mounting images as user](FuseISO.md) for mounting without root privileges.

### Converting img/ccd to an ISO image

To convert an `img`/`ccd` image, you can use [ccd2iso](https://archlinux.org/packages/?name=ccd2iso):

```
$ ccd2iso ~/image.img ~/image.iso
```

### Learning the name of your optical drive

For the remainder of this section the name of your recording device is assumed to be `/dev/sr0`.

Check this by

```
$ cdrecord dev=/dev/sr0 -checkdrive
```

which should report `Vendor_info` and `Identification` fields of the drive.

If no drive is found, check whether any `/dev/sr*` exist and whether they offer read/write permission (`wr-`) to you or your group. If no `/dev/sr*` exists then try [loading](Kernel_module.md) module `sr_mod` manually.

### Reading the volume label of a CD or DVD

If you want to get the name/label of the media, use *dd*:

```
$ dd if=/dev/sr0 bs=1 skip=32808 count=32
```

### Creating an ISO image from a CD, DVD, or BD

In order to only copy actual data from the disc and not the empty blocks filling it up, first retrieve its block/sector count and size (2048 most of the time):

`$ isosize -x /dev/sr0`
```
sector count: 2041796, sector size: 2048
```

or alternatively:

`$ isoinfo -d -i /dev/sr0 | awk '/block size|Volume size/'`
```
Logical block size is: 2048
Volume size is: 2041796
```

> **Note:** Do not forget to replace `/dev/sr0` with your optical drive device name.

Then use [dd](Dd.md) to copy the data using the obtained values:

```
$ dd if=/dev/sr0 of=discmage.iso bs=sector_size count=sector_count status=progress
```

> **Tip:** If the medium is damaged, it is preferable to use a dedicated utility such as [ddrescue](https://archlinux.org/packages/?name=ddrescue). See [Disk cloning#Using ddrescue](Disk_cloning.md#using-ddrescue).

If the original medium was bootable, then the copy will be a bootable image. You may use it as a pseudo CD for a virtual machine or burn it onto an optical medium which should then become bootable. [\[1\]](https://askubuntu.com/questions/147800/ripping-dvd-to-iso-accurately#874945)

### Using dvdisaster to create error recovery data

[dvdisaster](https://aur.archlinux.org/packages/dvdisaster/) (AUR) or [dvdisaster-speed47](https://aur.archlinux.org/packages/dvdisaster-speed47/) (AUR) is a tool, that adds error correction data to optical media. This data can help recover content from scratched or damaged discs.

1. Insert the CD, DVD, or Blu-ray Disc into your optical drive.
2. Make sure the disc is not mounted. You can unmount it using:
   ```
   # umount /dev/cdrom
   ```
3. Run dvdisaster from the command line or find it in your application menu.
4. In the dvdisaster interface, choose *Create error correction data*.
5. Select the disc type (CD/DVD/BD) from the drop-down menu.
6. Click the *Load Disc* button to scan the contents of your optical media.
7. dvdisaster will analyze the disc and display its structure.
8. Choose a location where the error recovery (ECC) file will be saved.
9. Set the *error correction level*. Higher levels provide better recovery at the cost of larger ECC file sizes.
10. Click *Generate* to begin creating the error correction data.
11. The process may take several minutes depending on the size of your disc.
12. Once the ECC file is created, dvdisaster will prompt you to verify the file.
13. Save both the original disc image (ISO) and the ECC file for future use.
14. It is recommended to store your ISO and ECC files on multiple devices or cloud storage for maximum safety.

To get the best results:

- Use high-quality discs for creating backups.
- Store your ECC files alongside ISO images for easy recovery.
- dvdisaster can work in conjunction with ISO files without needing the original disc.

### Rebuilding damaged discs using dvdisaster

If your optical disc becomes scratched or otherwise damaged, dvdisaster can help recover lost data using an error correction (ECC) file.

1. Insert the damaged CD, DVD, or Blu-ray Disc into your optical drive.
2. Unmount the disc to avoid conflicts:
   ```
   # umount /dev/cdrom
   ```
3. Start dvdisaster
4. In the dvdisaster interface, choose *Scan and Repair* mode.
5. Load the damaged disc by selecting the drive from the dropdown menu or using the *Load Disc* button.
6. Click *Load ECC* to select the corresponding error correction file (usually `.ecc`) created when you first burned the disc.
7. Ensure the ECC file matches the exact disc structure. If you do not have a matching ECC file, this method will not work.
8. Click *Scan* to begin reading the disc and identifying damaged sectors.
9. dvdisaster will display a visual representation of the disc’s status, showing good, unreadable, and corrected sectors.
10. Once scanning is complete, click *Repair* to rebuild missing or corrupt data using the ECC file.
11. The recovered data will be written to a new ISO image file.
12. Choose a destination to save the rebuilt ISO image. Example: `/home/user/recovered_disc.iso`
13. Click *Save* to complete the process.
14. Mount the ISO to verify that files have been successfully recovered:
    ```
    # mount -o loop /home/user/recovered_disc.iso /mnt
    ```
15. Check the contents at `/mnt` to ensure data integrity.

To get the best results:

- Use a reliable optical drive that reads damaged discs well.
- Ensure the ECC file is stored safely with your ISO backups.
- If recovery fails, clean the disc and attempt to scan again.

### Erasing CD-RW and DVD-RW

Used CD-RW media need to be erased before you can write over the previously recorded data. This is done by

```
$ cdrecord -v dev=/dev/sr0 blank=fast
```

There are two options for blanking: `blank=fast` and `blank=all`. Full blanking lasts as long as a full write run. It overwrites the payload data on the CD. Nevertheless this should not be considered as securely making those data unreadable. For that purpose, several full write runs with random data are advised.

Alternative commands are:

```
$ cdrskin -v dev=/dev/sr0 blank=fast
$ xorriso -outdev /dev/sr0 -blank as_needed
```

To erase the DVD-RW use the *dvd+rw-format* utility from [dvd+rw-tools](https://archlinux.org/packages/?name=dvd%2Brw-tools):

```
$ dvd+rw-format -blank=fast /dev/sr0
```

Alternative commands are:

```
$ cdrecord -v dev=/dev/sr0 blank=fast
$ cdrskin -v dev=/dev/sr0 blank=deformat_sequential_quickest
$ xorriso -outdev /dev/sr0 -blank deformat_quickest
```

Such fastly blanked DVD-RW are not suitable for multi-session and cannot take input streams of unpredicted length. For that purpose one has to use one of:

```
$ cdrecord -v dev=/dev/sr0 blank=all
$ dvd+rw-format -blank=full /dev/sr0
$ cdrskin -v dev=/dev/sr0 blank=as_needed
$ xorriso -outdev /dev/sr0 -blank as_needed
```

The other media types are either write-once (CD-R, DVD-R, DVD+R, BD-R) or are overwritable without the need for erasing (DVD-RAM, DVD+RW, BD-RE).

### Formatting DVD-RW

Formatted DVD-RW media can be overwritten without previous erasure. So consider to apply once in their life time

```
$ dvd+rw-format -force /dev/sr0
$ cdrskin -v dev=/dev/sr0 blank=format_if_needed
$ xorriso -outdev /dev/sr0 -format as_needed
```

Unlike DVD-RAM, DVD+RW, and BD-RE, formatted DVD-RW cannot be used as (slow) hard disk directly, but rather need the mediation of driver pktcdvd. See [pktsetup(8)](https://man.archlinux.org/man/pktsetup.8).

### Formatting BD-RE and BD-R

BD-RE need formatting before first use. This is done automatically by the burn programs when they detect the unformatted state. Nevertheless the size of the payload area can be influenced by expert versions of the format commands shown above for DVD-RW.

BD-R can be used unformatted or formatted. Unformatted they are written with full nominal speed and offer maximum storage capacity. Formatted they get checkread during write operations and bad blocks get replaced by blocks from the Spare Area. This reduces write speed to a half or less of nominal speed. The default sized Spare Area reduces the storage capacity by 768 MiB.

growisofs formats BD-R by default. The others do not. growisofs can be kept from formatting. cdrskin and xorriso can write with full nominal speed on formatted BD-RE or BD-R:

```
 $ growisofs -use-the-force-luke=spare:none ...growisofs.or.mkisofs.options...
 $ cdrskin stream_recording=on ...cdrecord.options...
 $ xorriso -stream_recording on ...xorriso.commands...
```

### Burning an ISO image to CD, DVD, or BD

To burn a readily prepared ISO image file `isoimage.iso` onto an optical medium, run for CD:

```
$ cdrecord -v -sao dev=/dev/sr0 isoimage.iso
```

and for DVD or BD:

```
$ growisofs -dvd-compat -Z /dev/sr0=isoimage.iso
```

and for CD, DVD or BD:

```
$ xorriso -as cdrecord -v -sao dev=/dev/sr0 isoimage.iso
```

> **Note:**
> - Make sure that the medium is not mounted when you begin to write to it. Mounting may happen automatically if the medium contains a readable file system. In the best case, it will prevent the burn programs from using the burner device. In the worst case, there will be misburns because read operations disturbed the drive. So if in doubt, do:
>   ```
>   # umount /dev/sr0
>   ```
> - *growisofs* has a [small bug](https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=713016) with blank BD-R media. It issues an error message after the burning is complete. Programs like *k3b* then believe the whole burn run failed. To prevent this, either
>   - format the blank BD-R by `dvd+rw-format /dev/sr0` before submitting it to *growisofs*
>   - or use *growisofs* option `-use-the-force-luke=spare:none`

### Verifying the burnt ISO image

You can verify the integrity of the burnt medium to make sure it contains no errors. Always eject the medium and reinsert it before verifying; it will guarantee that any kernel cache will not be used to read the data.

First calculate the MD5 checksum of the original ISO image:

`$ md5sum isoimage.iso`
```
 e5643e18e05f5646046bb2e4236986d8 isoimage.iso
```

Next calculate the MD5 checksum of the ISO file system on the medium. Although some media types deliver exactly the same amount of data as have been submitted to the burn program, many others append trailing garbage when being read. So you should restrict reading to the size of the ISO image file.

```
$ blocks=$(expr $(du -b isoimage.iso | awk '{print $1}') / 2048)
```

`$ dd if=/dev/sr0 bs=2048 count=$blocks | md5sum`
```
43992+0 records in
43992+0 records out
90095616 bytes (90 MB, 86 MiB) copied, 0.359539 s, 251 MB/s
e5643e18e05f5646046bb2e4236986d8  -
```

Both runs should yield the same MD5 checksum (here: `e5643e18e05f5646046bb2e4236986d8`). If they do not, you will probably also get an I/O error message from the `dd` run. [dmesg](Core_utilities.md#essentials) might then tell about SCSI errors and block numbers, if you are interested.

### ISO 9660 and burning on-the-fly

It is not necessary to store an emerging ISO file system on hard disk before writing it to optical media. Only very old CD drives in very old computers could suffer failed burns due to an empty drive buffer.

If you omit option `-o` from *mkisofs* then it writes the ISO image to standard output. This can be piped into the standard input of burn programs.

```
$ mkisofs -V "ARCHIVE_2013_07_27" -J -r ./for_iso | \
  cdrecord -v dev=/dev/sr0 -waiti -
```

Option `-waiti` is not really needed here. It prevents *cdrecord* from writing to the medium before *mkisofs* starts its output. This would allow *mkisofs* to read the medium without disturbing an already started burn run. See next section about multi-session.

On DVD and BD, you may let *growisofs* operate *mkisofs* for you and burn its output on-the-fly:

```
$ growisofs -Z /dev/sr0 -V "ARCHIVE_2013_07_27" -r -J ./for_iso
```

### Multi-session

ISO 9660 multi-session means that a medium with readable file system is still writable at its first unused block address, and that a new ISO directory tree gets written to this unused part. The new tree is accompanied by the content blocks of newly added or overwritten data files. The blocks of data files, which shall stay as in the old ISO tree, will not be written again.

Linux and many other operating systems will mount the directory tree in the last session on the medium. This youngest tree will normally show the files of the older sessions, too.

#### Multi-session by cdrecord

CD-R and CD-RW stay writable (aka "appendable") if cdrecord option `-multi` was used

```
$ cdrecord -v -multi dev=/dev/sr0 isoimage.iso
```

Then the medium can be inquired for the parameters of the next session

```
$ m=$(cdrecord dev=/dev/sr0 -msinfo)
```

By help of these parameters and of the readable medium in the drive you can produce the add-on ISO session

```
$ mkisofs -M /dev/sr0 -C "$m" \
   -V "ARCHIVE_2013_07_28" -J -r -o session2.iso ./more_for_iso
```

Finally append the session to the medium and keep it appendable again

```
$ cdrecord -v -multi dev=/dev/sr0 session2.iso
```

Programs *cdrskin* and *xorrecord* do this too with DVD-R, DVD+R, BD-R and unformatted DVD-RW. Program *cdrecord* does multi-session with at least DVD-R and DVD-RW. They all do with CD-R and CD-RW, of course.

Most re-usable media types do not record a session history that would be recognizable for a mounting kernel. But with ISO 9660 it is possible to achieve the multi-session effect even on those media.

*growisofs* and *xorriso* can do this and hide most of the complexity.

#### Multi-session by growisofs

By default, *growisofs* uses *mkisofs* as a backend for creating ISO images forwards most of its program arguments to . See above examples of *mkisofs*. It bans option `-o` and deprecates option `-C`. By default it uses the *mkisofs*. You may specify to use one of the others compatible backend program by setting environment variable `MKISOFS`:

```
$ export MKISOFS="xorrisofs"
```

The wish to begin with a new ISO file system on the optical medium is expressed by option `-Z`

```
$ growisofs -Z /dev/sr0 -V "ARCHIVE_2013_07_27" -r -J ./for_iso
```

The wish to append more files as new session to an existing ISO file system is expressed by option `-M`

```
$ growisofs -M /dev/sr0 -V "ARCHIVE_2013_07_28" -r -J ./more_for_iso
```

For details see the [growisofs(1)](https://man.archlinux.org/man/growisofs.1) manual and the manuals of *mkisofs* and *xorrisofs*.

#### Multi-session by xorriso

*xorriso* learns the wish to begin with a new ISO file system from the blank state of the medium. So it is appropriate to blank it if it contains data. The command `-blank as_needed` applies to all kinds of re-usable media and even to ISO images in data files on hard disk. It does not cause error if applied to a blank write-once medium.

```
$ xorriso -outdev /dev/sr0 -blank as_needed \
          -volid "ARCHIVE_2013_07_27" -joliet on -add ./for_iso --
```

On non-blank writable media *xorriso* appends the newly given disc files if command `-dev` is used rather than `-outdev`. Of course, no command `-blank` should be given here

```
$ xorriso -dev /dev/sr0 \
          -volid "ARCHIVE_2013_07_28" -joliet on -add ./more_for_iso --
```

For details see the [xorriso(1)](https://man.archlinux.org/man/xorriso.1) man page and especially its examples.

### BD Defect Management

BD-RE and formatted BD-R media are normally written with enabled Defect Management. This feature reads the written blocks while they are still stored in the drive buffer. In case of poor read quality the blocks get written again or redirected to the *Spare Area* where the data get stored in replacement blocks.

This checkreading reduces write speed to at most half of the nominal speed of drive and BD medium. Sometimes it is even worse. Heavy use of the Spare Area causes long delays during read operations. So Defect Management is not always desirable.

*cdrecord* does not format BD-R. It has no means to prevent Defect Management on BD-RE media, though.

*growisofs* formats BD-R by default. The Defect Management can be prevented by option `-use-the-force-luke=spare:none`. It has no means to prevent Defect Management on BD-RE media, though.

*cdrskin*, *xorriso* and *xorrecord* do not format BD-R by default. They do with `cdrskin blank=format_if_needed`, resp. `xorriso -format as_needed`, resp. `xorrecord blank=format_overwrite`. These three programs can disable Defect Management with BD-RE and already formatted BD-R by `cdrskin stream_recording=on`, resp. `xorriso -stream_recording on`, resp. `xorrecord stream_recording=on`.

### Burning an audio CD

Create your audio tracks and store them as uncompressed, 16-bit, 44100-Hz, stereo WAV files.

If the files are 24 bit encoded (for example, an online music service only provides 24 bit WAV files), they need to be converted to 16 bit in order to play in RedBook-compliant CD players. To check, ensure [sox](https://archlinux.org/packages/?name=sox) is installed, *cd* to the directory with your WAV files, and run:

```
$ soxi *.wav
```

If the file have the wrong encoding, convert the files using [sox](https://archlinux.org/packages/?name=sox):

```
$ for f in *.wav; do sox "$f" -b 16 output.wav; mv output.wav "$f"; done
```

To convert MP3 to WAV, ensure [lame](https://archlinux.org/packages/?name=lame) is installed, *cd* to the directory with your MP3 files, and run:

```
$ for FILE in *.mp3; do lame --decode "$FILE" "${FILE%.mp3}.wav"; done
```

In case you get an error when trying to burn WAV files converted with LAME, try decoding with [mpg123](https://archlinux.org/packages/?name=mpg123):

```
$ for FILE in *.mp3; do mpg123 --rate 44100 --stereo --buffer 3072 --resync -w "${FILE%.mp3}.wav" "$FILE"; done
```

To convert AAC to WAV ensure [faad2](https://archlinux.org/packages/?name=faad2) is installed and run:

```
$ for FILE in *.m4a; do faad "$FILE"; done
```

To fix the bitrate of an already existing WAV file (or many other formats), try using [sox](https://archlinux.org/packages/?name=sox):

```
$ for FILE in *.wav; do sox "$FILE" -c 2 -r 44100 "${FILE%.wav}-ok.wav"; done
```

Name the audio files in a manner that will cause them to be listed in the desired track order when listed alphabetically, such as `01.wav`, `02.wav`, `03.wav`, etc.

With [cdrtools](https://archlinux.org/packages/?name=cdrtools), use the following command to simulate burning the WAV files as an audio CD:

```
$ cdrecord -dummy -v -pad speed=X dev=/dev/sr0 -dao -swab *.wav
```

If everything worked, you can remove the `-dummy` flag to actually burn the CD.

> **Note:** The produced disc may not play in all CD players. For an audio-only disc (discarding some track metadata), add the `-audio` flag.

Alternatively, with [cdrdao](https://archlinux.org/packages/?name=cdrdao), create a "Table of content" file with the following command:

```
$ {
    echo "CD_DA"
    printf 'TRACK AUDIO\nFILE "%s" 0\n' *.wav
  } > toc
```

This will make it so that no gaps exits between tracks. Optionally, if you would like to insert a X-second gap between certain tracks, you can edit the toc file and insert the following line between the TRACK AUDIO and FILE lines for that track:

```
PREGAP 00:0X:00
```

Then, we burn the CD:

```
$ cdrdao write --speed X toc
```

The speed can be adjusted, lower speed producing a higher quality result. This is because the Audio-CD format has less advanced error correction than the data storage format.

To test the new audio CD, use [MPlayer](MPlayer.md):

```
$ mplayer cdda://
```

### Burning a BIN/CUE

To burn a BIN/CUE image run:

```
$ cdrdao write --device /dev/sr0 image.cue
```

#### TOC/CUE/BIN for mixed-mode discs

ISO images only store a single data track. If you want to create an image of a mixed-mode disc (data track with multiple audio tracks) then you need to make a TOC/BIN pair:

```
$ cdrdao read-cd --read-raw --datafile image.bin --driver generic-mmc:0x20000 --device /dev/cdrom image.toc
```

Some software only likes CUE/BIN pair, you can make a CUE sheet with *toc2cue* (part of [cdrdao](https://archlinux.org/packages/?name=cdrdao)):

```
$ toc2cue image.toc image.cue
```

### Burn backend problems

If you are experiencing problems, you may ask for advice at mailing list [cdwrite@other.debian.org](mailto:cdwrite@other.debian.org), or try to write to the one of support mail addresses if some are listed near the end of the program's man page.

Tell the command lines you tried, the medium type (e.g. CD-R, DVD+RW, ...), and the symptoms of failure (program messages, disappointed user expectation, ...). You will possibly get asked to obtain the newest release or development version of the affected program and to make test runs. But the answer might as well be, that your drive dislikes the particular medium.

### Burning CD/DVD/BD with a GUI

There are several applications available to burn CDs in a graphical environment.

See also [Wikipedia:Comparison of disc authoring software](https://en.wikipedia.org/wiki/Comparison_of_disc_authoring_software).

- **[AcetoneISO](https://en.wikipedia.org/wiki/AcetoneISO)** — All-in-one ISO tool (supports BIN, MDF, NRG, IMG, DAA, DMG, CDI, B5I, BWI, PDI and ISO).
  <https://sourceforge.net/projects/acetoneiso> || [acetoneiso2](https://aur.archlinux.org/packages/acetoneiso2/) (AUR)

- **BashBurn** — Lightweight terminal based menu frontend for CD/DVD burning tools.
  <https://web.archive.org/web/20161118032849/https://bashburn.dose.se/> || [bashburn](https://archlinux.org/packages/?name=bashburn)

- **[Brasero](https://en.wikipedia.org/wiki/Brasero_%28software%29)** — Disc burning application for the GNOME desktop that is designed to be as simple as possible.
  <https://wiki.gnome.org/Apps/Brasero> || [brasero](https://archlinux.org/packages/?name=brasero)

- **cdw** — Ncurses frontend to *cdrecord*, *mkisofs*, *growisofs*, *dvd+rw-mediainfo*, *dvd+rw-format* and *xorriso*.
  <https://cdw.sourceforge.net/> || [cdw](https://aur.archlinux.org/packages/cdw/) (AUR)

- **Gnome CD Master (gcdmaster)** — GUI frontend for creating audio CDs and burning them using cdrdao.
  <https://cdrdao.sourceforge.net/gcdmaster/> || [gcdmaster](https://archlinux.org/packages/?name=gcdmaster)

- **Graveman** — GTK-based CD/DVD burning application. It requires configuration to point to correct devices.
  <https://graveman.tuxfamily.org/> || [graveman](https://aur.archlinux.org/packages/graveman/) (AUR)

- **isomaster** — ISO image editor.
  <http://littlesvr.ca/isomaster> || [isomaster](https://aur.archlinux.org/packages/isomaster/) (AUR)

- **[K3b](https://en.wikipedia.org/wiki/K3b)** — Feature-rich and easy to handle CD burning and ripping application based on KDElibs. Part of [kde-multimedia](https://archlinux.org/groups/x86_64/kde-multimedia/).
  <https://apps.kde.org/k3b/> || [k3b](https://archlinux.org/packages/?name=k3b)

- **[X-CD-Roast](https://en.wikipedia.org/wiki/X-CD-Roast)** — Lightweight *cdrtools* front-end for CD and DVD writing.
  <http://www.xcdroast.org/> || [xcdroast](https://aur.archlinux.org/packages/xcdroast/) (AUR)

- **[Xfburn](https://en.wikipedia.org/wiki/Xfce#Xfburn)** — Simple front-end to the libburnia libraries with support for CD/DVD(-RW), ISO images, and BurnFree.
  <https://docs.xfce.org/apps/xfburn/start> || [xfburn](https://archlinux.org/packages/?name=xfburn)

- **xorriso-tcltk** — Graphical front-end to ISO and CD/DVD/BD burn tool xorriso
  <https://www.gnu.org/software/xorriso/> || [libisoburn](https://archlinux.org/packages/?name=libisoburn)

## Playback

### CD

Playback of audio CDs requires the [libcdio](https://archlinux.org/packages/?name=libcdio) package. To enable KDE Applications like Dolphin to read audio CDs install [audiocd-kio](https://archlinux.org/packages/?name=audiocd-kio).

### DVD

If you wish to play encrypted DVDs, you must install the libdvd\* packages:

- [libdvdread](https://archlinux.org/packages/?name=libdvdread)
- [libdvdcss](https://archlinux.org/packages/?name=libdvdcss)
- [libdvdnav](https://archlinux.org/packages/?name=libdvdnav)

Additionally, you must install player software. Popular DVD players are [MPlayer](MPlayer.md), [xine](https://en.wikipedia.org/wiki/Xine) and [VLC](VLC_media_player.md). See the [video players](List_of_applications/Multimedia/video.md#video-players) list, the specific instructions for [MPlayer](MPlayer.md#dvd-playing), and the specific instructions for [VLC](VLC_media_player.md#cannot-open-dvd).

### Blu-ray

See [Blu-ray#Playback](Blu-ray.md#playback).

## Ripping

[Ripping](https://en.wikipedia.org/wiki/Ripping) is the process of copying audio or video content to a hard disk, typically from removable media or media streams.

### Multi-format

- **Aaru** — Software for archival ripping of CDs, DVDs, and harddrives
  <https://aaru.app> || [aaru-git](https://aur.archlinux.org/packages/aaru-git/) (AUR)

- **redumper** — An advanced byte perfect disc dumper supporting incremental dumps, advanced SCSI/C2 repair, intelligent audio CD offset detection and a lot of other features.
  <https://github.com/superg/redumper> || [redumper](https://aur.archlinux.org/packages/redumper/) (AUR)

- **Redumper-GUI** — A cross-platform digital fidget spinner and GUI for redumper.
  <https://github.com/Deterous/Redumper-GUI> || [redumper-gui-bin](https://aur.archlinux.org/packages/redumper-gui-bin/) (AUR)

### Audio CD

#### Console

- **abcde** — Comprehensive command-line tool for ripping audio CDs.
  <https://abcde.einval.com/> || [abcde](https://aur.archlinux.org/packages/abcde/) (AUR)

- **cdda2wav** — CD-audio extraction program with paranoia support.
  <http://www.cdda2wav.de/> || [cdrtools](https://archlinux.org/packages/?name=cdrtools)

- **[cdparanoia](https://en.wikipedia.org/wiki/cdparanoia)** — Compact Disc Digital Audio (CDDA) Digital Audio Extraction (DAE) tool.
  <https://xiph.org/paranoia/index.html> || [cdparanoia](https://archlinux.org/packages/?name=cdparanoia)

- **cyanrip** — Extensive CD ripper with musicbraniz integration, error detection, log generation, many formats, HDCD decoding, cover art automatic download.
  <https://github.com/cyanreg/cyanrip/> || [cyanrip](https://aur.archlinux.org/packages/cyanrip/) (AUR)

- **[ripit](https://en.wikipedia.org/wiki/ripit)** — Command-line ripper that supports MusicBrainz, freeddb and various codecs.
  <https://www.ripit.pl/> || [ripit](https://aur.archlinux.org/packages/ripit/) (AUR)

- **ripright** — Minimal CD ripper modeled on autorip.
  <https://www.mcternan.me.uk/ripright/> || [ripright](https://aur.archlinux.org/packages/ripright/) (AUR)

- **shnsplit** — Splits .wav and .flac files according to a CUE sheet and encodes the resulting pieces. A useful companion to ABCDE.
  <http://shnutils.freeshell.org/shntool/> || [shntool](https://aur.archlinux.org/packages/shntool/) (AUR)

- **whipper** — CD ripper aiming for accuracy over speed. Uses cdparanoia, MusicBrainz, AccurateRip.
  <https://github.com/whipper-team/whipper> || [whipper](https://archlinux.org/packages/?name=whipper)

#### Graphical

- **[Asunder](https://en.wikipedia.org/wiki/Asunder_%28software%29)** — GTK-based CD ripping program.
  <http://littlesvr.ca/asunder/> || [asunder](https://aur.archlinux.org/packages/asunder/) (AUR)

- **Audex** — Audio grabber tool for CD-ROM drives based on KDE. Part of [kde-multimedia](https://archlinux.org/groups/x86_64/kde-multimedia/).
  <https://apps.kde.org/audex/> || [audex](https://archlinux.org/packages/?name=audex)

- **[fre:ac](https://en.wikipedia.org/wiki/Fre:ac)** — Audio converter and CD ripper with support for various popular formats and encoders.
  <https://freac.org/> || [freac](https://aur.archlinux.org/packages/freac/) (AUR)

- **Goobox** — CD player and ripper for GNOME.
  <https://gitlab.gnome.org/Archive/goobox> || [goobox](https://archlinux.org/packages/?name=goobox)

- **[Grip](https://en.wikipedia.org/wiki/Grip_%28software%29)** — Fast and light CD ripper within the GNOME project that resembles [Audiograbber](https://en.wikipedia.org/wiki/Audiograbber).
  <https://sourceforge.net/projects/grip/> || [grip](https://aur.archlinux.org/packages/grip/) (AUR).

- **[K3b](https://en.wikipedia.org/wiki/K3b)** — Feature-rich and easy to handle CD/DVD burning and ripping application based on KDElibs. Part of [kde-multimedia](https://archlinux.org/groups/x86_64/kde-multimedia/).
  <https://apps.kde.org/k3b/> || [k3b](https://archlinux.org/packages/?name=k3b)

- **KAudioCreator** — KDE program for ripping and encoding Audio-CDs. Unmaintained and [does not start anymore](https://bugs.archlinux.org/task/67618).
  <https://invent.kde.org/unmaintained/kaudiocreator> || [kaudiocreator-git](https://aur.archlinux.org/packages/kaudiocreator-git/) (AUR)

- **ripperX** — GTK program to rip CD audio tracks and encode them to the Ogg, MP3, or FLAC formats.
  <https://sourceforge.net/projects/ripperx/> || [ripperx](https://aur.archlinux.org/packages/ripperx/) (AUR)

- **rubyripper** — Audio disc ripper that tries to deliver a secure rip through multiple rippings of the same track and corrections of any differences.
  <https://github.com/bleskodev/rubyripper> || [rubyripper](https://aur.archlinux.org/packages/rubyripper/) (AUR)

- **[Sound Juicer](https://en.wikipedia.org/wiki/Sound_Juicer)** — CD ripper for GNOME.
  <https://wiki.gnome.org/Apps/SoundJuicer> || [sound-juicer](https://archlinux.org/packages/?name=sound-juicer)

- **soundKonverter** — Front-end to various audio converters.
  <https://www.linux-apps.com/p/1126634> || [soundkonverter](https://aur.archlinux.org/packages/soundkonverter/) (AUR)

### DVD-Video

See also [Wikipedia:Comparison of DVD ripper software](https://en.wikipedia.org/wiki/Comparison_of_DVD_ripper_software).

Often, the process of ripping a DVD can be broken down into two subtasks:

1. **Data extraction** — Copying the audio and/or video data to a hard disk,
2. [Transcoding](https://en.wikipedia.org/wiki/Transcode) — Converting the extracted data into a suitable format.

Some utilities perform both tasks, whilst others focus on one aspect or the other.

#### Console

- **[dvdbackup](Dvdbackup.md)** — Tool for pure data extraction which does not transcode. It is useful for creating *exact* copies of encrypted DVDs in conjunction with **libdvdcss** or for decrypting video for other utilities unable to read encrypted DVDs.
  <https://dvdbackup.sourceforge.net/> || [dvdbackup](https://archlinux.org/packages/?name=dvdbackup)

- **[FFmpeg](FFmpeg.md)** — Complete and free Internet live audio and video broadcasting solution for Linux/Unix, capable to do a direct rip in any format (audio/video) from a DVD-Video ISO image, just select the input as the ISO image and proceed with the desired options. It also allows to downmixing, shrinking, spliting, selecting streams among other features.
  <https://ffmpeg.org/> || [ffmpeg](https://archlinux.org/packages/?name=ffmpeg)

- **[HandBrake CLI](https://en.wikipedia.org/wiki/HandBrake)** — Simple yet powerful video transcoder ideal for batch mkv/x264 ripping.
  <https://handbrake.fr/> || [handbrake-cli](https://archlinux.org/packages/?name=handbrake-cli)

- **[MEncoder](MEncoder.md)** — Free command line video decoding, encoding and filtering tool. It supports ripping and transcoding DVD-Video.
  <http://www.mplayerhq.hu/> || [mencoder](https://archlinux.org/packages/?name=mencoder)

- **subtitleripper** — Convert DVD subtitles into text format.
  <https://subtitleripper.sourceforge.net/> || [subtitleripper](https://aur.archlinux.org/packages/subtitleripper/) (AUR)

- **Transcode** — Video/DVD ripper and encoder for the terminal/console. It is [outdated/no longer actively maintained](https://www.linuxfromscratch.org/blfs/view/8.3/multimedia/transcode.html).
  || [transcode](https://aur.archlinux.org/packages/transcode/) (AUR)

- **Vobcopy** — Copies DVD *.vob* files to hard disk, decrypting them on the way.
  <https://github.com/barak/vobcopy> || [vobcopy](https://aur.archlinux.org/packages/vobcopy/) (AUR)

#### Graphical

- **dvd::rip** — Front-end to [transcode](https://aur.archlinux.org/packages/transcode/) (AUR), used to extract DVD's to the hard disk and transcode or extract and transcode on-the-fly.
  <https://www.exit1.org/dvdrip/> || [dvdrip](https://aur.archlinux.org/packages/dvdrip/) (AUR)

- **[HandBrake](https://en.wikipedia.org/wiki/HandBrake)** — Simple yet powerful video transcoder ideal for batch mkv/x264 ripping. GTK version.
  <https://handbrake.fr/> || [handbrake](https://archlinux.org/packages/?name=handbrake)

- **[K3b](https://en.wikipedia.org/wiki/K3b)** — Feature-rich and easy to handle CD/DVD burning and ripping application based on KDElibs. Part of [kde-multimedia](https://archlinux.org/groups/x86_64/kde-multimedia/).
  <https://apps.kde.org/k3b/> || [k3b](https://archlinux.org/packages/?name=k3b)

- **OGMRip** — An application and a set of libraries for ripping and encoding DVD into AVI, OGM, MP4, or Matroska files using a wide variety of codecs. It relies on mplayer, mencoder, ogmtools, mkvtoolnix, mp4box, oggenc, lame, and faac to perform its tasks.
  <https://ogmrip.sourceforge.net/> || [ogmrip](https://aur.archlinux.org/packages/ogmrip/) (AUR)

### DVD-Audio

- **Python Audio Tools** — Includes dvda2track, which is easy to use command line tool to extract DVD-Audio tracks to uncompressed wav files.
  <https://audiotools.sourceforge.net/> || [audiotools](https://aur.archlinux.org/packages/audiotools/) (AUR)

## Troubleshooting

### Brasero fails to normalize audio CD

If you try to burn it may stop at the first step called Normalization.

As a workaround you can disable the normalization plugin using the *Edit > Plugins* menu

### VLC: Error "... could not open the disc /dev/dvd"

If you get an error like

```
vlc dvdread could not open the disc "/dev/dvd"
```

it may be because there is no device node `/dev/dvd` on your system. Udev no longer creates `/dev/dvd` and instead uses `/dev/sr0`. To fix this, edit the VLC configuration file (`~/.config/vlc/vlcrc`):

```
# DVD device (string)
dvd=/dev/sr0
```

### DVD drive is noisy

If playing DVD videos causes the system to be very loud, it may be because the disc is spinning faster than it needs to. To temporarily change the speed of the drive, run:

```
# eject -x 12 /dev/dvd
```

Sometimes:

```
# hdparm -E12 /dev/dvd
```

Any speed that is supported by the drive can be used, or 0 for the maximum speed.

[Setting CD-ROM and DVD-ROM drive speed](https://michal.kosmulski.org/computing/tips/cd-rom-speed.html)

If optical drive is constantly checking for a new disc causing it to make unnecessary noise, consider turning SATA "Hot Plug" on for your optical drive in BIOS.

### Playback does not work with new computer (new DVD-Drive)

If playback does not work and you have a new computer (new DVD-Drive) the reason might be that the [region code](https://en.wikipedia.org/wiki/DVD_region_code) is not set. You can read and set the region code with the [regionset](https://aur.archlinux.org/packages/regionset/) (AUR) package.

### None of the above programs are able to rip/encode a DVD to my hard disk!

Make sure the region of your DVD reader is set correctly; otherwise, you will get loads of inexplicable [CSS](https://en.wikipedia.org/wiki/Content_Scramble_System)-related errors. Use the [regionset](https://aur.archlinux.org/packages/regionset/) (AUR) package to do so.

If ripping still does not work with the correct region set, refer to the [libdvdcss developer documentation](https://videolan.videolan.me/libdvdcss/) for enabling log messages and setting other relevant options.

### GUI program log indicates problems with backend program

If you use a GUI program and experience problems which the program's log blames on some backend program, then try to reproduce the problem by the logged backend program arguments. Whether you succeed with reproducing or not, you may report the logged lines and your own findings to the places mentioned in [#Burn backend problems](Optical_disc_drive.md#burn-backend-problems) section.

#### Special case: medium error / write error

Here are some typical messages about the drive disliking the medium. This can only be solved by using a different drive or a different medium. A different program will hardly help.

Brasero with backend growisofs:

```
BraseroGrowisofs stderr: :-[ WRITE@LBA=0h failed with SK=3h/ASC=0Ch/ACQ=00h]: Input/output error
```

Brasero with backend libburn:

```
BraseroLibburn Libburn reported an error SCSI error on write(16976,16): [3 0C 00] Write error
```

### BD-R DL 50GB errors on trying to burn second layer

Using *growisofs* from [dvd+rw-tools](https://archlinux.org/packages/?name=dvd%2Brw-tools) for burning 50GB BD-R DL discs might result in a fatal error and damaged media, such as:

`$ growisofs -Z /dev/sr0 -J -R -V "label" files`
```
Executing 'mkisofs -J -R -V label files | builtin_dd of=/dev/sr0 obs=32k seek=0'
I: -input-charset not specified, using utf-8 (detected in locale settings)
  0.03% done, estimate finish Fri Jan 29 19:50:36 2016
  0.05% done, estimate finish Fri Jan 29 19:50:36 2016
  0.08% done, estimate finish Fri Jan 29 19:50:36 2016
/dev/sr0: pre-formatting blank BD-R for 49.8GB...
/dev/sr0: "Current Write Speed" is 8.2x4390KBps.
  0.11% done, estimate finish Sat Jan 30 03:29:13 2016
  0.13% done, estimate finish Sat Jan 30 02:10:01 2016
...
 63.20% done, estimate finish Fri Jan 29 20:43:45 2016
:-[ WRITE@LBA=b6d820h failed with SK=3h/WRITE ERROR]: Input/output error
:-( write failed: Input/output error
/dev/sr0: flushing cache
/dev/sr0: closing track
/dev/sr0: closing session
:-[ CLOSE SESSION failed with SK=5h/INVALID FIELD IN CDB]: Input/output error
/dev/sr0: reloading tray
```

This happened at the 25GB boundary when starting to write the second layer. Using *cdrecord* from [cdrtools](https://archlinux.org/packages/?name=cdrtools) works with no problems. Tested with a 'HL-DT-ST BD-RE WH16NS40' LG burner, and Verbatim BD-R DL 6x discs (#96911). [FS#47797](https://bugs.archlinux.org/task/47797)

### Disc tray autocloses

If after ejecting a cd, either by using the `eject` command, or pushing the drive button, the drive disc tray autocloses before being able to remove the disc, try the following command:

```
# sysctl -w dev.cdrom.autoclose=0
```

If that solves the problem, make the change permanent:

`/etc/sysctl.d/60-cdrom-autoclose.conf`
```
dev.cdrom.autoclose = 0
```

If the above does not work and as a last resort measure, you can unload the disc module from the kernel via:

```
# rmmod sr_mod
```

the disc drive should now behave as expected but will not mount disc anymore. After putting a disc into the drive, reactivate the module via:

```
# modprobe sr_mod
```

the disc should now mount.

### External optical drive not recognized

See [General troubleshooting#Cannot use some peripherals after kernel upgrade](General_troubleshooting.md#cannot-use-some-peripherals-after-kernel-upgrade).

## See also

- In the United States, backup of physically obtained media is allowed under these conditions: [About Piracy - RIAA](https://www.riaa.com/resources-learning/about-piracy/).
- [Main page of the project Libburnia](https://dev.lovelyhq.com/libburnia/web/wiki)
- [Cdrtools web page](https://cdrtools.sourceforge.net/private/cdrecord.html)
