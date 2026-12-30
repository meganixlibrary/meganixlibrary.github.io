---
title: "QEMU: SPICE"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/QEMU#SPICE"
license: "GFDL-1.3-or-later"
categories: ["Emulation", "Hypervisors"]
revision: 887944
updated: "2026-10-15"
part_of: "QEMU.md"
---

# QEMU: SPICE

The [SPICE project](https://www.spice-space.org/) aims to provide a complete open source solution for remote access to virtual machines in a seamless way.

## Enabling SPICE support on the host

The following is an example of booting with SPICE as the remote desktop protocol, including the support for copy and paste from host:

```
$ qemu-system-x86_64 -vga qxl -device virtio-serial-pci -spice port=5930,disable-ticketing=on -device virtserialport,chardev=spicechannel0,name=com.redhat.spice.0 -chardev spicevmc,id=spicechannel0,name=vdagent
```

The parameters have the following meaning:

1. `-device virtio-serial-pci` adds a virtio-serial device
2. `-spice port=5930,disable-ticketing=on` set TCP port `5930` for spice channels listening and allow client to connect without authentication

   > **Tip:** Using [Unix sockets](https://en.wikipedia.org/wiki/Unix_socket) instead of TCP ports does not involve using network stack on the host system. It does not imply that packets are encapsulated and decapsulated to use the network and the related protocol. The sockets are identified solely by the inodes on the hard drive. It is therefore considered better for performance. Use instead `-spice unix=on,addr=/tmp/vm_spice.socket,disable-ticketing=on`.
3. `-device virtserialport,chardev=spicechannel0,name=com.redhat.spice.0` opens a port for spice vdagent in the virtio-serial device,
4. `-chardev spicevmc,id=spicechannel0,name=vdagent` adds a spicevmc chardev for that port. It is important that the `chardev=` option of the `virtserialport` device matches the `id=` option given to the `chardev` option (`spicechannel0` in this example). It is also important that the port name is `com.redhat.spice.0`, because that is the namespace where vdagent is looking for in the guest. And finally, specify `name=vdagent` so that spice knows what this channel is for.

## Connecting to the guest with a SPICE client

A SPICE client is necessary to connect to the guest. In Arch, the following clients are available:

- **virt-viewer** — SPICE client recommended by the protocol developers, a subset of the virt-manager project.
  <https://virt-manager.org/> || [virt-viewer](https://archlinux.org/packages/?name=virt-viewer)

- **spice-gtk** — SPICE GTK client, a subset of the SPICE project. Embedded into other applications as a widget.
  <https://www.spice-space.org/> || [spice-gtk](https://archlinux.org/packages/?name=spice-gtk)

For clients that run on smartphone or on other platforms, refer to the *Other clients* section in [spice-space download](https://www.spice-space.org/download.html).

### Manually running a SPICE client

One way of connecting to a guest listening on Unix socket `/tmp/vm_spice.socket` is to manually run the SPICE client using `$ remote-viewer spice+unix:///tmp/vm_spice.socket` or `$ spicy --uri="spice+unix:///tmp/vm_spice.socket"`, depending on the desired client. Since QEMU in SPICE mode acts similarly to a remote desktop server, it may be more convenient to run QEMU in daemon mode with the `-daemonize` parameter.

> **Tip:** To connect to the guest through SSH tunneling, the following type of command can be used:
> ```
> $ ssh -fL 5999:localhost:5930 my.domain.org sleep 10; spicy -h 127.0.0.1 -p 5999
> ```
>
> This example connects *spicy* to the local port `5999` which is forwarded through SSH to the guest's SPICE server located at the address *my.domain.org*, port `5930`. Note the `-f` option that requests ssh to execute the command `sleep 10` in the background. This way, the ssh session runs while the client is active and auto-closes once the client ends.

### Running a SPICE client with QEMU

QEMU can automatically start a SPICE client with an appropriate socket, if the display is set to SPICE with the `-display spice-app` parameter. This will use the system's default SPICE client as the viewer, determined by your [mimeapps.list](../XDG_MIME_Applications.md#mimeappslist) files.

## Enabling SPICE support on the guest

For **Arch Linux guests**, for improved support for multiple monitors or clipboard sharing, the following packages should be installed:

- [spice-vdagent](https://archlinux.org/packages/?name=spice-vdagent): Xorg SPICE agent client that enables copy and paste between client and X-session and more. (Refer to this [issue](https://github.com/systemd/systemd/issues/18791), until fixed, for workarounds to get this to work on non-GNOME desktops.)
- [xf86-video-qxl](https://archlinux.org/packages/?name=xf86-video-qxl): Xorg QXL video driver
- [wl-clipboard](https://archlinux.org/packages/?name=wl-clipboard): Wayland clipboard support
- [x-resize](https://aur.archlinux.org/packages/x-resize/) (AUR): Desktop environments other than GNOME do not react automatically when the SPICE client window is resized. This package uses a [udev](../Udev.md) rule and [xrandr](../Xrandr.md) to implement auto-resizing for all X11-based desktop environments and window managers.

For guests under **other operating systems**, refer to the *Guest* section in spice-space [download](https://www.spice-space.org/download.html).

## Password authentication with SPICE

If you want to enable password authentication with SPICE you need to remove `disable-ticketing` from the `-spice` argument and instead add `password=yourpassword`. For example:

```
$ qemu-system-x86_64 -vga qxl -spice port=5900,password=yourpassword -device virtio-serial-pci -device virtserialport,chardev=spicechannel0,name=com.redhat.spice.0 -chardev spicevmc,id=spicechannel0,name=vdagent
```

Your SPICE client should now ask for the password to be able to connect to the SPICE server.

## TLS encrypted communication with SPICE

You can also configure TLS encryption for communicating with the SPICE server. First, you need to have a directory which contains the following files (the names must be exactly as indicated):

- `ca-cert.pem`: the CA master certificate.
- `server-cert.pem`: the server certificate signed with `ca-cert.pem`.
- `server-key.pem`: the server private key.

An example of generation of self-signed certificates with your own generated CA for your server is shown in the [Spice User Manual](https://www.spice-space.org/spice-user-manual.html#_generating_self_signed_certificates).

Afterwards, you can run QEMU with SPICE as explained above but using the following `-spice` argument: `-spice tls-port=5901,password=yourpassword,x509-dir=/path/to/pki_certs`, where `/path/to/pki_certs` is the directory path that contains the three needed files shown earlier.

It is now possible to connect to the server using [virt-viewer](https://archlinux.org/packages/?name=virt-viewer):

```
$ remote-viewer spice://hostname?tls-port=5901 --spice-ca-file=/path/to/ca-cert.pem --spice-host-subject="C=XX,L=city,O=organization,CN=hostname" --spice-secure-channels=all
```

Keep in mind that the `--spice-host-subject` parameter needs to be set according to your `server-cert.pem` subject. You also need to copy `ca-cert.pem` to every client to verify the server certificate.

> **Tip:** You can get the subject line of the server certificate in the correct format for `--spice-host-subject` (with entries separated by commas) using the following command:
> ```
> $ openssl x509 -noout -subject -in server-cert.pem | cut -d' ' -f2- | sed 's/\///' | sed 's/\//,/g'
> ```

The equivalent [spice-gtk](https://archlinux.org/packages/?name=spice-gtk) command is:

```
$ spicy -h hostname -s 5901 --spice-ca-file=ca-cert.pem --spice-host-subject="C=XX,L=city,O=organization,CN=hostname" --spice-secure-channels=all
```
