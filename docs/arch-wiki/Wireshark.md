---
title: "Wireshark"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Wireshark"
license: "GFDL-1.3-or-later"
categories: ["Security", "Networking"]
revision: 873115
updated: "2026-05-06"
---

# Wireshark

[Wireshark](https://www.wireshark.org/) is a free and open-source packet analyzer. It is used for network troubleshooting, analysis, software and communications protocol development, and education.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [wireshark-qt](https://archlinux.org/packages/?name=wireshark-qt) package for the Wireshark GUI or [wireshark-cli](https://archlinux.org/packages/?name=wireshark-cli) for just the [tshark(1)](https://man.archlinux.org/man/tshark.1) CLI.

> **Note:** The deprecated GTK interface has been removed in Wireshark 3.0.

[termshark](https://archlinux.org/packages/?name=termshark) is an alternative terminal UI.

## Capturing privileges

Do not run Wireshark as root; it is insecure. Wireshark has implemented privilege separation, which means that the Wireshark GUI (or the tshark CLI) can run as a normal user while the dumpcap capture utility runs as root[\[1\]](https://gitlab.com/wireshark/wireshark/-/wikis/CaptureSetup/CapturePrivileges#most-unixes).

The [wireshark-cli](https://archlinux.org/packages/?name=wireshark-cli) [install script](https://wiki.archlinux.org/title/PKGBUILD#install) sets packet capturing [capabilities](Capabilities.md) on the `/usr/bin/dumpcap` executable.

`/usr/bin/dumpcap` can only be executed by root and members of the `wireshark` group, so to use Wireshark as a normal user, you have to add your user to the `wireshark` [user group](Users_and_groups.md#group-management).

## A few capturing techniques

There are a number of different ways to capture exactly what you are looking for in Wireshark, by applying [capture filters](https://gitlab.com/wireshark/wireshark/-/wikis/CaptureFilters) or [display filters](https://gitlab.com/wireshark/wireshark/-/wikis/DisplayFilters).

> **Note:** To learn the capture filter syntax, see [pcap-filter(7)](https://man.archlinux.org/man/pcap-filter.7). For display filters, see [wireshark-filter(4)](https://man.archlinux.org/man/wireshark-filter.4).

### Filtering TCP packets

If you want to see all the current TCP packets, type `tcp` into the *Filter* bar or in the CLI, enter:

```
$ tshark -f "tcp"
```

### Filtering UDP packets

If you want to see all the current UDP packets, type `udp` into the *Filter* bar or in the CLI, enter:

```
$ tshark -f "udp"
```

### Filter packets to a specific IP address

To observe traffic around a specific address, say `1.2.3.4`, there are a few filter options. Note that IPv6 addresses can be filtered similarly but using `ipv6` instead of `ip`.

- `ip.dst == 1.2.3.4` shows all traffic sent to a that address.
- `ip.src == 1.2.3.4` shows all traffic sent from that address.
- `ip.addr == 1.2.3.4` shows all traffic both sent to and sent from that address.
- `ip.addr != 1.2.3.4` shows all traffic not sent either to or from that address.

### Filter packets to IPv4 LAN

To only see LAN traffic and no internet traffic use this display filter to show traffic on private network addresses.

```
(ip.src==10.0.0.0/8 AND ip.dst==10.0.0.0/8) OR (ip.src==172.16.0.0/12 AND ip.dst==172.16.0.0/12) OR (ip.src==192.168.0.0/16 and ip.dst==192.168.0.0/16)
```

### Filter packets by port

See all traffic on specific TCP or UDP ports via `tcp.port` or `udp.port` respectively.

```
tcp.port == 80
```

### Headless capturing with dumpcap

*dumpcap* is part of Wireshark and can be used for capturing packets without the GUI. Used in combination with [tmux](Tmux.md) will allow the capture of packets in a detached session.

To see all dumpcap options, use the `-h` flag.

The following example will provide a ringbuffer capture. It captures twenty `.pcap` files of 100MB each, replacing the oldest file with the twenty-first file and so on… This allows a continuous capture without exhausting disk space.

```
# dumpcap -i 1 -b filesize:100000 -b files:20 -w mycapture.pcapng
```

- `-i` − interface number (listed from `dumpcap -D`)

- `-b filesize:` − file size in kB before starting a new `.pcap` file

- `-b files:` − the number of files to capture before overwriting the oldest

- `-w` − write the output to the file `mycaptureidentifier.pcapng`
