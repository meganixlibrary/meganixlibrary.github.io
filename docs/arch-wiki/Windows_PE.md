---
title: "Windows PE"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Windows_PE"
license: "GFDL-1.3-or-later"
categories: ["System administration"]
revision: 871763
updated: "2026-04-20"
---

# Windows PE

[Windows PE](https://learn.microsoft.com/en-us/windows-hardware/manufacture/desktop/winpe-intro?view=windows-11) (WinPE) is a lightweight version of Windows intended to be used for its installation, as well as for system maintenance. It runs entirely from memory and can be booted from the network.

> **Note:** Not to be confused with the [Portable Executable](https://en.wikipedia.org/wiki/Portable_Executable) (PE) binary executable format.

Windows PE images are normally created in Windows using the [Windows ADK](https://learn.microsoft.com/en-us/windows-hardware/get-started/adk-install). This page describes how customized Windows PE images can be created, and optionally published on the network, using an (Arch) Linux machine. This might be useful if :

- you need to install Windows from the network, or boot Windows PE from the network for system administration, using an Arch Linux-based server. This may be because you do not have a Windows-based server, or you prefer using a Linux server because of its improved security and configurability, or you are already using a Linux server for other purposes.
- you need to run a Windows environment to run Win32 programs, you do not have a Windows machine available, and you do not want to use [Wine](Wine.md) or the programs will not run correctly with [Wine](Wine.md).
- you need to [update firmware](Windows_PE.md#update-intel-management-engine-firmware) for which your device manufacturer only provides Windows binaries.

> **Warning:** By downloading the Windows Automated Installation Kit, you may be bound by its license, which prevents you from, among other things, using Windows PE as a general-purpose operating system.

## Creating a bootable Windows PE image

Install [wimlib](https://archlinux.org/packages/?name=wimlib).

### Obtain a Windows ISO or WAIK image

You need a copy of Windows installation media, in order to extract the `boot.wim` file that contains the initial copy of Windows PE, along with some boot files. Different versions of Windows contain different versions of Windows PE. For the relationship between Windows versions and Windows PE versions, refer to [Wikipedia](https://en.wikipedia.org/wiki/Windows_Preinstallation_Environment#Versions).

The simplest method is to download the latest [Windows 11 ISO](https://www.microsoft.com/en-us/software-download/windows11).

> **Tip:**
> - For a 32-bit version of Windows PE, download a [Windows 10 iso](https://www.microsoft.com/en-us/software-download/windows10ISO), as Windows 11 has dropped support for 32-bit.
> - For versions prior to Windows 8, you can download the Windows Automated Installation Kit (WAIK) image instead. See [\[1\]](https://www.microsoft.com/download/details.aspx?id=10333), [\[2\]](https://www.microsoft.com/download/details.aspx?id=5753)
> - It may be possible to use [httpfs2-2gbplus](https://aur.archlinux.org/packages/httpfs2-2gbplus/) (AUR) to avoid downloading the entire image file.

> **Warning:** Make sure to select the correct architecture depending on your target usage: either x86 (32-bit) or x64 (64-bit). Compatibility of 32-bit programs on Windows x64 is generally good, but your mileage may vary.

### Prepare a bootable Windows PE ISO

Mount the installation image, e.g.:

```
# mount --mkdir winimg.iso /media/winimg
```

Use the `mkwinpeimg` script provided with [wimlib](https://archlinux.org/packages/?name=wimlib) to create a bootable Windows PE ISO :

```
$ mkwinpeimg --iso --windows-dir=/media/winimg winpe.iso
```

> **Note:** If using a WAIK image, use `--waik-dir` instead of `--windows-dir`.

See [mkwinpeimg(1)](https://man.archlinux.org/man/mkwinpeimg.1) for more information, including the `--overlay` option to copy files into the image. You may want to do this to add additional Windows applications that you want to run in Windows PE, or to add any additional drivers that Windows PE needs. Drivers can be loaded using the `drvload` command within Windows PE.

Unmount the source ISO:

```
# umount /media/winimg
```

### Prepare bootable Windows PE media for UEFI systems

`mkwinpeimg` cannot build a bootable UEFI system natively, but the necessary UEFI boot files are included in the Windows installation media.

These can be used for creating a bootable USB key or a bootable ISO file for UEFI systems.

The following steps assume that `winimg.iso` is still mounted at `/media/winimg`.

Create a directory `winpe_uefi` which will contain the files necessary for creating UEFI boot media.

Mount the newly created Windows PE ISO file and copy the necessary files over to `winpe_uefi`:

```
# mount --mkdir winpe.iso /media/winpe
# cp -r /media/winpe/* winpe_uefi
# cp -r /media/winimg/efi winpe_uefi
```

> **Warning:** Make sure you selected an appropriate architecture for your Windows ISO image (x86 or x64). This guide has only been tested with x64, i.e. it boots using `/efi/boot/bootx64.efi`. It is unknown whether a UEFI system would boot a x86 image of Windows this way. Please update this page if you can test.

#### Option 1: Create an ISO file for UEFI systems

Use the following command to create a version of the ISO file which can be booted from UEFI systems:

```
$ mkisofs \
    -no-emul-boot \
    -b "efi/microsoft/boot/efisys.bin" \
    -iso-level 4 \
    -udf \
    -joliet \
    -disable-deep-relocation \
    -omit-version-number \
    -relaxed-filenames \
    -output "winpe_uefi.iso" \
    winpe_uefi
```

You can now unmount all ISO. Your `winpe_uefi.iso` file is ready to boot on UEFI systems now.

#### Option 2: Create an USB key for UEFI systems

On a USB key, [create a GPT partition table](Fdisk.md#create-a-partition-table-and-partitions) with a single partition of type `EFI System`, and format the partition [to FAT32](FAT.md#file-system-creation).

Copy the files prepared in the `winpe_uefi` directory over to the USB key:

```
# mount --mkdir /dev/sdX1 /media/usb
# cp -r winpe_uefi/* /media/usb/
```

You can now umount all ISO and the USB key, your USB key is ready to boot.

## Booting Windows PE

After creating a bootable ISO of Windows PE (`winpe.iso`) as described in the previous section, you may want to boot Windows PE in the following ways:

### In virtual machine

Run a virtual machine with `winpe.iso` attached as a CD-ROM. Be sure to give it adequate memory, definitely more than the size of the ISO, since Windows PE runs from memory. See [Category:Hypervisors](Category/Hypervisors.md) for a list of available virtualization software.

### From USB key

If you have prepared a USB key for UEFI systems according to the guide above, it should just boot. It may take some time to boot (10 to 20 seconds is not uncommon, depending on your USB key) because the loader seems to copy some/all data to RAM.

### From CD

Simply [burn](Optical_disc_drive.md#burning) `winpe.iso` onto a CD, and you can boot from it.

### From Network

> **This article or section is a candidate for merging with [PXE](Preboot_Execution_Environment.md).** **Notes:** The PXE article already describes most of this stuff, no need for duplication. Just make sure that configuration file is not lost if it is necessary for windows. Besides that everything is dupe. (Discuss in [Talk:Windows PE](https://wiki.archlinux.org/title/Talk:Windows_PE))

Windows PE can be booted from the network using [PXELINUX](https://wiki.syslinux.org/wiki/index.php/PXELINUX) and its [MEMDISK](https://wiki.syslinux.org/wiki/index.php/MEMDISK) module on BIOS systems. For UEFI systems, [wimboot](https://ipxe.org/wimboot) and [iPXE](https://ipxe.org) can be used.

Install [syslinux](https://archlinux.org/packages/?name=syslinux) and [tftp-hpa](https://archlinux.org/packages/?name=tftp-hpa).

Copy needed PXELINUX files to the [TFTP server](TFTP.md) root directory.

```
# rsync -aq /usr/lib/syslinux/bios/ /var/tftpboot/
```

Put `winpe.iso` in the [TFTP server](TFTP.md) root directory.

```
# mv winpe.iso /var/tftpboot
```

Create a [configuration file](Syslinux.md#configuration) for PXELINUX similar to the following:

`/var/tftpboot/pxelinux.cfg/default`
```
UI         menu.c32
MENU TITLE Network Boot
TIMEOUT    50

LABEL      winpe
MENU LABEL Boot Windows PE from network
KERNEL     /memdisk
INITRD     winpe.iso
APPEND     iso raw

LABEL      localboot
MENU LABEL Boot from local disk
LOCALBOOT  0
```

Start the [TFTP server](TFTP.md).

Configure your DHCP server (such as [Dhcpd](Dhcpd.md) or [Dnsmasq](Dnsmasq.md)) to point to `pxelinux.0` as the boot file, with the Linux server's IP address. Beware: if your DHCP server is on a router, it may not be possible to do this without installing custom firmware.

After completing the above steps, you should be able to boot Windows PE from the network.

> **Note:** With the given PXELINUX configuration file, Windows PE will start by default after 5 seconds.

> **Tip:** TFTP is not designed to be used to transfer large files, such as `winpe.iso`, which may be 118MB or more and take about 30 seconds to load. Performance may be improved by using the `gpxelinux.0` [boot loader](Arch_boot_process.md#boot-loader) instead of `pxelinux.0` and loading `winpe.iso` using HTTP rather than TFTP.

## Installing Windows from Windows PE

Once booted into Windows PE, you can install Windows from an installation media.

The installation media can be a network share (Samba). See [Samba](Samba.md) for seting up a Samba server on another machine on the LAN. To share the installation image mounted at `/media/winimg`, add the following share definition to `/etc/samba/smb.conf`:

`/etc/samba/smb.conf`
```
[REMINST]
browsable = true
read only = no
guest ok = yes
path = /media/winimg
```

Once booted into Windows PE command prompt, run the following command to initialize the network interface, obtain the IP of the Samba server (assuming Windows PE was booted over PXE from a machine that runs the DHCP, TFTP, and Samba server, the server IP will usually be the Gateway IP), mount the share, and launch the GUI setup:

```
 > wpeinit
 > ipconfig
 > net use I: \\IP.ADDRESS.OF.SAMBA.SERVER\REMINST
 > I:\setup.exe
```

## Tips and tricks

### Update Intel Management Engine firmware

You can use Windows PE in order to install updates for firmware such as [Intel ME](https://en.wikipedia.org/wiki/Intel_Management_Engine) if your hardware manufacturer only provides Windows binaries, and you cannot update via [Fwupd](Fwupd.md).

You will need to download :

- your manufacturer's Intel ME update tool
- drivers for the Intel Management Engine.

Store both extracted archives in a folder, e.g.

```
/vendor_files
  ├── me_driver
  └── update_tool
```

> **Note:** You might need to use [Wine](Wine.md) and/or [cabextract](https://archlinux.org/packages/?name=cabextract) in order to extract the drivers, according to how they are packaged.

Proceed with [#Creating a bootable Windows PE image](Windows_PE.md#creating-a-bootable-windows-pe-image) but make sure to :

- choose a windows PE version for which your device vendor provides Intel ME drivers, i.e. 32-bit or 64-bit.
- include the device drivers and update tool with `--overlay`, e.g. :

```
$ mkwinpeimg --iso --windows-dir=/media/winimg --overlay=vendor_files winpe.iso
```

Proceed with [#Booting Windows PE](Windows_PE.md#booting-windows-pe), then load the drivers with:

```
X:\Windows\Systems32>cd \
X:\>drvload me_driver\...\heci.inf
```

Finally, update the Intel ME firmware by using the update tool.

> **Tip:** You can use the [Intel CSME version detection tool](https://www.intel.com/content/www/us/en/download/19392/intel-converged-security-and-management-engine-version-detection-tool-intel-csmevdt.html) to check for vulnerabilities.

### Custom Windows PE images

Tools like [Hiren's BootCD](https://www.hirensbootcd.org/download/) and others include Windows PE and are around half the size (~2.8GB) of a full Windows ISO. They are often fuller featured boot environments and can include Internet Explorer, which may be helpful to look up `bcdedit` or `bootrec` commands to repair Windows boot manager.

Hiren's BootCD is not already bootable. A bootable partition needs to be created before copying the contents of the ISO to it. Make sure the USB key uses a GPT partition, and that there is a FAT32 partition of type EFI System on it—see [#Prepare bootable Windows PE media for UEFI systems](Windows_PE.md#prepare-bootable-windows-pe-media-for-uefi-systems).

Mount the ISO and the partition on the USB key, for example:

```
# mount --mkdir HBCD_PE_x64.iso /media/hbcd_iso
# mount --mkdir /dev/sdXY /media/usb
```

Copy the contents of the ISO onto the USB:

```
# cp -r /media/hbcd_iso/* /media/usb/
```

You may now unmount all ISOs and removable partitions. The USB should now be bootable.

## Troubleshooting

### System error 58 has occurred. The specified server cannot perform the requested operation

If you are getting the following error when using the `net use` command:

```
System error 58 has occurred.

The specified server cannot perform the requested operation.
```

1\. Make sure you have not accidentally unmounted the `/media/winimg` directory.

2\. Add a `map to guest` to `/etc/samba/smb.conf`. Add the following at the top of the file:

`/etc/samba/smb.conf`
```
[global]
map to guest = Bad User
...
```

3\. Restart the `smbd.service`.

4\. Specify any username/password in the net use command:

```
net use I: \\IP.ADDRESS.OF.SAMBA.SERVER\REMINST /user:user pass
```

This is happening because Windows 10 connects to anonymous shares by checking some username and password to see if it is able to log in, and if so it allows an anonymous connection. Apparently whatever part hides this from the user did not make it into the PE build.

## See also

- [Microsoft's documentation for Windows PE](https://technet.microsoft.com/en-us/library/cc766093%28v=ws.10%29.aspx)
- [Another article about making Windows PE images on Linux](https://www.thinkwiki.org/wiki/Windows_PE)
- [Windows 10 PE Unable to map network drive anonymously](https://serverfault.com/a/858269)
- [Wim](Wim.md)
