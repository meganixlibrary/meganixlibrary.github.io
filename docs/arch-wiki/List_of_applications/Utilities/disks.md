---
title: "List of applications/Utilities: Disks"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/List_of_applications/Utilities#Disks"
license: "GFDL-1.3-or-later"
categories: ["Applications", "Lists of software"]
revision: 889139
updated: "2026-10-30"
part_of: "List_of_applications/Utilities.md"
---

# List of applications/Utilities: Disks

## Partitioning tools

See [Partitioning#Partitioning tools](../../Partitioning.md#partitioning-tools).

## Formatting tools

See [File systems#Types of file systems](../../File_systems.md#types-of-file-systems).

## Cloning tools

See [Disk cloning](../../Disk_cloning.md).

## Mount tools

See also [udisks#Mount helpers](../../Udisks.md#mount-helpers).

- **9mount** — Mount 9p filesystems.
  <https://sqweek.net/code/9mount/> || [9mount](https://aur.archlinux.org/packages/9mount/) (AUR)

- **cryptmount** — Mount an encrypted file system as a regular user.
  <https://github.com/rwpenney/cryptmount/> || [cryptmount](https://aur.archlinux.org/packages/cryptmount/) (AUR)

- **KDiskFree** — Displays information about hard disks and other storage devices. It also allows to mount and unmount drives and view them in a file manager. Part of [kde-utilities](https://archlinux.org/groups/x86_64/kde-utilities/).
  <https://apps.kde.org/kdf/> || [kdf](https://archlinux.org/packages/?name=kdf)

- **ldm** — A lightweight daemon that mounts drives automagically using *udev*
  <https://github.com/LemonBoy/ldm> || [ldm](https://aur.archlinux.org/packages/ldm/) (AUR)

- **pmount** — Mount *source* as a regular user to an automatically created destination `/media/source_name`.
  [Debian:pmount](https://wiki.debian.org/pmount) || [pmount](https://aur.archlinux.org/packages/pmount/) (AUR)

- **pmount-safe-removal** — Mount removable devices as regular user with safe removal
  <https://mywaytoarch.tumblr.com/post/13111098534/pmount-safe-removal-of-usb-device> || [pmount-safe-removal](https://aur.archlinux.org/packages/pmount-safe-removal/) (AUR)

- **ws** — Mount Windows network shares ([CIFS](https://en.wikipedia.org/wiki/Server_Message_Block) and [VFS](https://en.wikipedia.org/wiki/Virtual_file_system)).
  <https://sourceforge.net/projects/winshares/> || [ws](https://aur.archlinux.org/packages/ws/) (AUR)

- **zulucrypt** — A GUI frontend for cryptsetup to create, manage and mount encrypted volumes; supports encfs as well
  <https://mhogomchungu.github.io/zuluCrypt/> || [zulucrypt](https://aur.archlinux.org/packages/zulucrypt/) (AUR)

## Disk usage display

### Console

- **duc** — A library and suite of tools for inspecting disk usage.
  <https://duc.zevv.nl/> || [duc](https://aur.archlinux.org/packages/duc/) (AUR)

- **dust** — A more intuitive version of du in rust.
  <https://github.com/bootandy/dust> || [dust](https://archlinux.org/packages/?name=dust)

- **gdu** — Disk usage analyzer with console interface written in Go.
  <https://github.com/Dundee/gdu> || [gdu](https://archlinux.org/packages/?name=gdu)

- **gt5** — Diff-capable "du-browser".
  <https://gt5.sourceforge.net> || [gt5](https://aur.archlinux.org/packages/gt5/) (AUR)

- **ncdu** — Simple ncurses disk usage analyzer.
  <https://dev.yorhel.nl/ncdu> || [ncdu](https://archlinux.org/packages/?name=ncdu)

### Graphical

- **[Filelight](https://en.wikipedia.org/wiki/Filelight)** — Disk usage analyzer that creates an interactive map of concentric, segmented rings that help visualise disk usage on your computer. Part of [kde-utilities](https://archlinux.org/groups/x86_64/kde-utilities/).
  <https://apps.kde.org/filelight/> || [filelight](https://archlinux.org/packages/?name=filelight)

- **File Size Viewer (part of Konqueror)** — KDE based disk usage analyzer that draws a map of rectangles sized according to file or dir sizes. Run with `fsview`. Part of [kde-network](https://archlinux.org/groups/x86_64/kde-network/).
  <https://apps.kde.org/konqueror/> || [konqueror](https://archlinux.org/packages/?name=konqueror)

- **[GNOME Disk Usage Analyzer](https://en.wikipedia.org/wiki/Disk_Usage_Analyzer)** — Disk usage analyzer for the [GNOME](../../GNOME.md) desktop to check folder sizes and available disk space. Part of [gnome](https://archlinux.org/groups/x86_64/gnome/).
  <https://apps.gnome.org/Baobab/> || [baobab](https://archlinux.org/packages/?name=baobab)

- **Graphical Disk Map** — Disk usage analyzer that draws a map of rectangles sized according to file or dir sizes.
  <https://gdmap.sourceforge.net/> || [gdmap](https://aur.archlinux.org/packages/gdmap/) (AUR)

- **MATE Disk Usage Analyzer** — Disk usage analyzing tool for MATE Desktop.
  <https://github.com/mate-desktop/mate-utils> || [mate-utils](https://archlinux.org/packages/?name=mate-utils)

- **qdirstat** — Qt-based directory statistics (KDirStat/K4DirStat without any KDE - from the original KDirStat author).
  <https://github.com/shundhammer/qdirstat> || [qdirstat](https://aur.archlinux.org/packages/qdirstat/) (AUR)

## Disk health status

See [S.M.A.R.T.#GUI applications](../../S.M.A.R.T.md#gui-applications).

## File recovery tools

See [File recovery#List of utilities](../../File_recovery.md#list-of-utilities).

## Disk cleaning

See also [Securely wipe disk](../../Securely_wipe_disk.md).

### Console

- **Czkawka CLI** — Simple, fast and free app to remove unnecessary files from your computer.
  <https://github.com/qarmin/czkawka> || [czkawka-cli](https://aur.archlinux.org/packages/czkawka-cli/) (AUR)

- **duff** — A command-line utility for quickly finding duplicates in a given set of files.
  <https://github.com/elmindreda/duff> || [duff](https://aur.archlinux.org/packages/duff/) (AUR)

- **fclones** — Very fast duplicate file Finder written in rust.
  <https://github.com/pkolaczk/fclones> || [fclones](https://archlinux.org/packages/?name=fclones)

- **[fdupes](https://en.wikipedia.org/wiki/fdupes)** — Program for identifying or deleting duplicate files residing within specified directories.
  <https://github.com/adrianlopezroche/fdupes> || [fdupes](https://archlinux.org/packages/?name=fdupes)

- **jdupes** — Identify and take actions upon duplicate files.
  <https://www.jdupes.com/> \[[dead link](https://en.wikipedia.org/wiki/Wikipedia:Link_rot) 2025-08-15—SSL error\] || [jdupes](https://archlinux.org/packages/?name=jdupes)

- **rdfind** — Command line tool that finds duplicate files. It compares files based on their content.
  <https://github.com/pauldreik/rdfind> || [rdfind](https://archlinux.org/packages/?name=rdfind)

- **rmlint** — Tool to quickly find (and optionally remove) duplicate files and other lint.
  <https://github.com/sahib/rmlint> || [rmlint-git](https://aur.archlinux.org/packages/rmlint-git/) (AUR)

### Graphical

- **[BleachBit](https://en.wikipedia.org/wiki/BleachBit)** — Frees disk space and guards your privacy; frees cache, deletes cookies, clears Internet history, shreds temporary files, deletes logs, and discards junk you did not know was there.
  <https://www.bleachbit.org/> || [bleachbit](https://archlinux.org/packages/?name=bleachbit)

- **Czkawka GUI** — Simple, fast and free app to remove unnecessary files from your computer. Looks similar to FSlint. Superseded by [Krokiet](https://github.com/qarmin/czkawka) but still receives bugfix updates.
  <https://github.com/qarmin/czkawka> || [czkawka-gui](https://aur.archlinux.org/packages/czkawka-gui/) (AUR)

- **Detwinner** — GUI tool to search and remove exact file duplicates and similar images.
  <https://neatdecisions.com/products/detwinner-linux/> || [detwinner](https://aur.archlinux.org/packages/detwinner/) (AUR)

- **dupeGuru** — GUI tool to find duplicate files in a system.
  <https://dupeguru.voltaicideas.net/> || [dupeguru](https://aur.archlinux.org/packages/dupeguru/) (AUR)

- **File Shredder** — File deletion program designed to permanently remove sensitive files from your computer, enhancing data privacy.
  <https://apps.gnome.org/Raider/> || [raider](https://archlinux.org/packages/?name=raider)

- **Krokiet** — New frontend for Czkawka using Slint.
  <https://github.com/qarmin/czkawka> || [krokiet](https://aur.archlinux.org/packages/krokiet/) (AUR)

- **Shredder** — Graphical user interface for rmlint.
  <https://github.com/sahib/rmlint> || [rmlint-shredder-git](https://aur.archlinux.org/packages/rmlint-shredder-git/) (AUR)

- **Spruce** — Lightweight cache cleaner and system maintenance tool.
  <https://github.com/sahib/rmlint> || [spruce-shonubot-git](https://aur.archlinux.org/packages/spruce-shonubot-git/) (AUR)

- **Sweeper** — System cleaning utility for KDE. Part of [kde-utilities](https://archlinux.org/groups/x86_64/kde-utilities/).
  <https://apps.kde.org/sweeper/> || [sweeper](https://archlinux.org/packages/?name=sweeper)

## Disk image writing

See also [Wikipedia:List of tools to create Live USB systems](https://en.wikipedia.org/wiki/List_of_tools_to_create_Live_USB_systems).

> **Warning:** Some disk image writing tools are known to be [adware](https://en.wikipedia.org/wiki/adware), for example [etcher](../../USB_flash_installation_medium.md).

- **Bytewalk** — Bytewalk is a firmware extraction tool and binwalk fork.
  <https://gitlab.com/bytesweep/bytewalk> || [bytewalk](https://aur.archlinux.org/packages/bytewalk/) (AUR)

- **Deepin Boot Maker** — Tool to make boot disk for Deepin OS.
  <https://www.deepin.org/en/original/deepin-boot-maker/> || [deepin-boot-maker](https://archlinux.org/packages/?name=deepin-boot-maker)

- **[Fedora Media Writer](https://en.wikipedia.org/wiki/Fedora_Media_Writer)** — Tool that helps users put Fedora images on their portable drives such as flash disks.
  <https://github.com/FedoraQt/MediaWriter> || [mediawriter](https://archlinux.org/packages/?name=mediawriter)

- **Image Burner** — Simple imageburner designed for elementary OS.
  <https://github.com/artemanufrij/imageburner> || [imageburner](https://aur.archlinux.org/packages/imageburner/) (AUR)

- **Impression** — Application to create bootable drives from disk images.
  <https://apps.gnome.org/Impression/> || [impression](https://archlinux.org/packages/?name=impression)

- **ISO Image Writer** — KDE tool to write a .iso file to a USB disk. Part of [kde-utilities](https://archlinux.org/groups/x86_64/kde-utilities/).
  <https://apps.kde.org/isoimagewriter/> || [isoimagewriter](https://archlinux.org/packages/?name=isoimagewriter)

- **MultiBootUSB** — Install multiple live distributions on a USB disk non-destructively and has an option to uninstall them.
  <https://github.com/mbusb/multibootusb/> || [multibootusb](https://aur.archlinux.org/packages/multibootusb/) (AUR)

- **MultiWriter** — Write an ISO file to multiple USB devices at once. Part of [gnome-extra](https://archlinux.org/groups/x86_64/gnome-extra/).
  <https://wiki.gnome.org/Apps/MultiWriter> || [gnome-multi-writer](https://archlinux.org/packages/?name=gnome-multi-writer)

- **Popsicle** — Utility for flashing multiple USB devices in parallel, written in Rust.
  <https://github.com/pop-os/popsicle> || [popsicle](https://aur.archlinux.org/packages/popsicle/) (AUR)

- **SUSE Studio ImageWriter** — Utility for writing raw disk images and hybrid ISOs to USB keys.
  <https://github.com/openSUSE/imagewriter> || [imagewriter](https://aur.archlinux.org/packages/imagewriter/) (AUR)

- **[UNetbootin](https://en.wikipedia.org/wiki/UNetbootin)** — Installs Linux/BSD distributions to a partition or USB drive.
  <https://unetbootin.github.io/> || [unetbootin](https://aur.archlinux.org/packages/unetbootin/) (AUR)

- **Usbimager** — Minimal GUI application to write compressed disk images to USB drives.
  <https://gitlab.com/bztsrc/usbimager> || [usbimager](https://aur.archlinux.org/packages/usbimager/) (AUR)

- **[Ventoy](../../Ventoy.md)** — A New Bootable USB Solution.
  <https://www.ventoy.net/> || [ventoy](https://aur.archlinux.org/packages/ventoy/) (AUR)

- **windows2usb** — Windows ISO to Flash Drive burning utility for Linux with MBR/GPT, BIOS/UEFI, FAT32/NTFS support.
  <https://github.com/ValdikSS/windows2usb> || [windows2usb-git](https://aur.archlinux.org/packages/windows2usb-git/) (AUR)

- **WoeUSB** — Simple tool to create USB stick windows installer from an ISO image or a real DVD. (Fork of WinUSB).
  <https://github.com/WoeUSB/WoeUSB> || [woeusb](https://aur.archlinux.org/packages/woeusb/) (AUR), [woeusb-ng](https://aur.archlinux.org/packages/woeusb-ng/) (AUR)
