---
title: "MTP"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/MTP"
license: "MIT"
updated: "2026-09-27"
revision: 34788
categories: ["Applications"]
---

# MTP

The [Media Transfer Protocol (MTP)](https://en.wikipedia.org/wiki/Media_Transfer_Protocol) can be used to transfer media files to and from many mobile phones (mostly [Android](Android.md) devices) and media players (e.g. Creative Zen).

MTP devices are usually mounted via [FUSE](https://wiki.archlinux.org/title/FUSE) and then appear as a more or less regular file system.

> **Tip:** You usually need to unlock and change the connection mode to "File Transfer" for an Android device to appear as an MTP device

## go-mtpfs

[`go-mtpfs`](https://github.com/hanwen/go-mtpfs) is a simple implementation of the MTP filesystem, which has its own limitations, but the main advantage is that it does not need to be installed. You can just run:

```shell
$ mkdir mnt
$ go-mtpfs mnt
(your device gets automatically found and mounted)
```

Sometimes, `go-mtpfs` can crash, and you have to first run `umount mnt` before restarting `go-mtpfs`.

## jmtpfs

> **Warning:** `jmtpfs` will be removed in 26.11, so you should not rely on it.

Install `jmtpfs`:

```shell
$ nix-env -f "<nixpkgs>" -iA jmtpfs
```

To mount the only available device:

```shell
$ mkdir mountpoint
$ jmtpfs mountpoint
```

If there are several connected devices, use `-l` to find them and `-device=` to specify which one to mount.

To unmount:

```shell
$ fusermount -u
```

## gvfs

On NixOS, file managers that support gvfs, such as PCManFM, can mount mtp devices by adding this to `configuration.nix`:

```nix
{
  services.gvfs.enable = true;
}
```

The above should suffice, but there also exists a more manual method. This method apparently only works well with GTK/Gnome-based desktops like [Gnome Shell](GNOME.md) or [Xfce](Xfce.md). It relies on having `gvfs` listed in the environment variable `GIO_EXTRA_MODULES`, for example:

`GIO_EXTRA_MODULES=/nix/store/my9jjhq7s19l05zqk969h69jhrrijpkz-gvfs-1.34.2/lib/gio/modules`

First identify your device with `lsusb`:

```shell
$ lsusb
Bus 002 Device 007: ID 1234:5678 The device
...
```

The adress of the device will then be `mtp://[usb:002,007]/`.

You need the `gio` from the `glib` package. Then:

```shell
$ gio mount "mtp://[usb:002,007]/"
```

to mount and

```shell
$ gio mount -u "mtp://[usb:002,007]/"
```

to unmount.

The device will appear in your favorite file manager.
