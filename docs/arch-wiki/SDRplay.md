---
title: "SDRplay"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/SDRplay"
license: "GFDL-1.3-or-later"
categories: ["Hardware"]
revision: 853278
updated: "2025-11-17"
---

# SDRplay

**Related articles**

- [GNU Radio](GNU_Radio.md)
- [RTL-SDR](RTL-SDR.md)

[SDRplay](https://www.sdrplay.com/) is a manufacturer for a range of Software Defined Radio (SDR) receivers all based on the Mirics Semiconductor [MSi2500](https://web.archive.org/web/20190412195809/http://www.mirics.com/MSi2500%20Datasheet%20R1P1.pdf) which is used in a variety of applications from DVB-T to AM Radio.

## Installation

The SDRplay driver is closed source so it is only available in binary format: it can be [downloaded](https://www.sdrplay.com/dlfinishs/) or preferably [installed](Help/Reading.md#installation-of-packages) from [libsdrplay](https://aur.archlinux.org/packages/libsdrplay/) (AUR).

[Start/enable](Help/Reading.md#control-of-systemd-units) `sdrplay.service`.

## SoapySDR

Not many applications currently support libmirsdrapi-rsp so it is a good idea to install [soapysdr](https://archlinux.org/packages/?name=soapysdr) or [soapysdr-git](https://aur.archlinux.org/packages/soapysdr-git/) (AUR).

The SoapySDRPlay module is also required and is available from [soapysdrplay3-git](https://aur.archlinux.org/packages/soapysdrplay3-git/) (AUR).

## GNU Radio

> **This article or section is out of date.** **Reason:** The package is broken and has been removed.[\[1\]](https://lists.archlinux.org/archives/list/aur-requests@lists.archlinux.org/message/PZADZTVOAIXKYTR6POGFHOI5KQWYWDK4/) Can [gnuradio-osmosdr](https://archlinux.org/packages/?name=gnuradio-osmosdr) maybe replace that? (Discuss in [Talk:SDRplay](https://wiki.archlinux.org/title/Talk:SDRplay))

Users wanting to use the SDRplay with [GNU Radio](GNU_Radio.md) will need to install [gr-osmosdr-nonfree-git](https://aur.archlinux.org/packages/gr-osmosdr-nonfree-git/) (AUR) \[[broken link](https://wiki.archlinux.org/title/Help:Procedures#Fix_broken_package_links): package not found\].

## Other applications

- [cubicsdr](https://aur.archlinux.org/packages/cubicsdr/) (AUR) provides a fully functional and easy to use SDR application.
- [gqrx](https://archlinux.org/packages/?name=gqrx) another easy to use SDR application built on GNU Radio.
- [sdrangel-bin](https://aur.archlinux.org/packages/sdrangel-bin/) (AUR) or [sdrangel-git](https://aur.archlinux.org/packages/sdrangel-git/) (AUR) a versatile tool with a nice looking interface, can also decode digital voice

## See also

- [Official Website](https://www.sdrplay.com/)
- [Official Forum (suspended)](https://www.sdrplay.com/community/) \[[dead link](https://en.wikipedia.org/wiki/Wikipedia:Link_rot) 2025-11-17—HTTP 404\]
- [Official Forum (current)](https://sdrplayusers.net/forum/)
- [Community Forum](https://groups.io/g/SDRPlayUsers)
