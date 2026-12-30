---
title: "GNU Radio"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/GNU_Radio"
license: "GFDL-1.3-or-later"
categories: ["Science"]
revision: 749904
updated: "2022-09-30"
---

# GNU Radio

**Related articles**

- [DVB-T](DVB-T.md)
- [RTL-SDR](RTL-SDR.md)

[GNU Radio](https://wiki.gnuradio.org/index.php/Main_Page) is a free & open-source software development toolkit that provides signal processing blocks to implement software radios. It can be used with readily-available low-cost external RF hardware to create software-defined radios, or without hardware in a simulation-like environment. It is widely used in hobbyist, academic and commercial environments to support both wireless communications research and real-world radio systems.

## Installation

The latest stable GNU Radio version can be [installed](Help/Reading.md#installation-of-packages) with [gnuradio](https://archlinux.org/packages/?name=gnuradio).

Bleeding edge is [gnuradio-git](https://aur.archlinux.org/packages/gnuradio-git/) (AUR), and in some cases VOLK may need to be built separately from [libvolk-git](https://aur.archlinux.org/packages/libvolk-git/) (AUR).

If you want `gnuradio-companion`, just install the [gnuradio-companion](https://archlinux.org/packages/?name=gnuradio-companion) package which will install GNU Radio, as well as some additional required packages.

Another popular package is [gnuradio-osmosdr](https://archlinux.org/packages/?name=gnuradio-osmosdr) which provides the GRC source blocks for many of the popular SDR devices (Funcube Dongle, [RTL-SDR](RTL-SDR.md), USRP, OsmoSDR, BladeRF and HackRF).

## Troubleshooting

### TypeError: in method 'source_sptr_set_gain_mode', argument 2 of type 'bool'

When using an (osmocom) RTL-SDR source, you might see this error. The workaround is to manually set the Gain Mode to `True` or `False`.
