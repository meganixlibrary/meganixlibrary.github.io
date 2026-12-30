---
title: "ObexFTP"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/ObexFTP"
license: "GFDL-1.3-or-later"
categories: ["Bluetooth"]
revision: 826353
updated: "2025-02-04"
---

# ObexFTP

[ObexFTP](http://dev.zuckschwerdt.org/openobex/wiki/ObexFtp) implements the [OBEX](https://en.wikipedia.org/wiki/OBject_EXchange) protocol, used to transfer files. OBEX was adopted by the organization overseeing the [Bluetooth](Bluetooth.md) standards and [Android](Android.md) supports it since version 2.1.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [obexftp](https://aur.archlinux.org/packages/obexftp/) (AUR) package.

For a Tcl/Tk front-end [install](Help/Reading.md#installation-of-packages) [obextool](https://aur.archlinux.org/packages/obextool/) (AUR).

> **Note:** Since a [2024](https://gitlab.archlinux.org/archlinux/packaging/packages/bluez/-/commit/3dc43f553660cf4409532b8b0b3c2dc9c6e4f1a9) package split [bluez-obex](https://archlinux.org/packages/?name=bluez-obex) must also be installed and its service enabled according to [Bluetooth#Installation](Bluetooth/installation.md) instructions. If this was missed earlier, doing so alone may already provide file-transfer functionality with other bluetooth tools.

## Usage

### Obex Object Push

To send a file, find out the channel of the OBEX Push service:

```
$ sdptool search --bdaddr MAC_address OPUSH
```

Then send the file to that channel using the following command from [\[1\]](http://dev.zuckschwerdt.org/openobex/wiki/ObexFtpExamples/#Obex-PUSH-over-Bluetooth):

```
$ obexftp --nopath --noconn --uuid none --bluetooth MAC_address --channel channel --put file
```

### ObexFTP

If your device supports the Obex FTP service but you do not wish to mount the device you can transfer files to and from the device using the obexftp command.

To send a file to a device run the command:

```
$ obexftp -b MAC_address -p /path/to/file
```

To retrieve a file from a device run the command:

```
$ obexftp -b MAC_address -g filename
```

> **Note:** Ensure that the file you are retrieving is in the device's *exchange folder*. If the file is in a subfolder of the exchange folder then provide the correct path in the command.

### ObexFS

Another option, rather than using KDE or Gnome Bluetooth packages, is ObexFS which allows for the mounting of phones which are treated like any other filesystem.

> **Note:** To use ObexFS, one needs a device that provides an ObexFTP service (e.g. the [BlueFTP](https://www.medieval.it/apps/native/android/blueftp) freeware ObexFTP server).

Mount supported phones by running:

```
$ obexfs -b MAC_address mountpoint
```

Once you have finished, to unmount the device use the command:

```
$ fusermount -u mountpoint
```

For more mounting options see <http://dev.zuckschwerdt.org/openobex/wiki/ObexFs>

> **Note:** Ensure that the bluetooth device you are mounting is **not** set to mount *read-only*. You should be able to do this from the device's settings. If the device is mounted *read-only* you may encounter a permissions error when trying to transfer files to the device.
