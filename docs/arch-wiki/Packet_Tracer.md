---
title: "Packet Tracer"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Packet_Tracer"
license: "GFDL-1.3-or-later"
categories: ["Networking", "Simulation"]
revision: 885409
updated: "2026-09-09"
---

# Packet Tracer

**Related articles**

- [GNS3](GNS3.md)

[Packet Tracer](https://en.wikipedia.org/wiki/Packet_Tracer) is a cross-platform visual network simulation tool for [Cisco](https://en.wikipedia.org/wiki/Cisco) hardware on the [CCNA](https://en.wikipedia.org/wiki/CCNA) level and can be used to prepare for the Cisco CCNA certification exam.

[Packet Tracer](https://www.netacad.com/courses/packet-tracer/) is an integral part of the [Cisco Networking Academy](https://en.wikipedia.org/wiki/Cisco_Networking_Academy), and provides authoring, assessment, and collaboration capabilities.

## Installation

> **Note:**
> - Understand if you have permission from Cisco Systems to use this software. If you do not meet eligibility, discontinue your progress and consider alternatives such as [GNS3](GNS3.md).
> - From [Cisco's website](https://www.netacad.com/cisco-packet-tracer): "Cisco Packet Tracer is available for free to all Cisco Networking Academy instructors, students, and alumni."

[Install](Help/Reading.md#installation-of-packages) the [packettracer](https://aur.archlinux.org/packages/packettracer/) (AUR) package. Keep in mind you need to manually download the upstream files:

- Log into [Cisco Networking Academy](https://www.netacad.com/) (Skills For All / NetAcad) using your Cisco Account. Register an account if you do not have it.
- Once in the Networking Academy portal, [download Cisco Packet Tracer](https://www.netacad.com/resources/lab-downloads).
- Place the *.deb* file inside the folder where [packettracer](https://aur.archlinux.org/packages/packettracer/) (AUR)'s build files are located — that is the same folder where the [PKGBUILD](https://wiki.archlinux.org/title/PKGBUILD) file is found.

> **Note:** Read the copyright file at `/usr/share/licenses/packettracer/COPYRIGHT` for the [End-user License Agreement (EULA)](https://www.cisco.com/c/en/us/about/legal/cloud-and-software/end_user_license_agreement.html) and the [Supplemental End-user License Agreement (SEULA)](https://www.cisco.com/c/dam/en_us/about/doing_business/legal/seula/cisco-packet-tracer-software.pdf).

## Usage

The installation process will put a AppImage executable file as `/usr/lib/packettracer/packettracer.AppImage`.

Please note that there will be no desktop file right after the installation. Packet Tracer will require a first run to accept the EULA via the command line:

```
$ /usr/lib/packettracer/packettracer.AppImage
```

then you can find a desktop file or keep running it via the AppImage as above.

> **The factual accuracy of this article or section is disputed.** **Reason:** If any of the [FUSE](FUSE.md) packages is needed, it must be placed in the [depends](https://wiki.archlinux.org/title/PKGBUILD#depends) array of the [packettracer](https://aur.archlinux.org/packages/packettracer/) (AUR) package. (Discuss in [Talk:Packet Tracer](https://wiki.archlinux.org/title/Talk:Packet_Tracer))

Executing packettracer requires [FUSE](FUSE.md) for execution.

## Troubleshooting

### Crashes under Wayland

If Packet Tracer crashes when started in a Wayland session, try running it with the `QT_QPA_PLATFORM` environment variable set to `xcb`. See [Wayland#Qt](Wayland.md#qt) for more details.

### Wrong UI Size

If Packet Tracer's UI is rendered incorrectly, try modifying the `QT_DEVICE_PIXEL_RATIO` [environment variable](Environment_variables.md), and then either reboot or logout.
