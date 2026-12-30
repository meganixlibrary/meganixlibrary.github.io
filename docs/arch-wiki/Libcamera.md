---
title: "Libcamera"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Libcamera"
license: "GFDL-1.3-or-later"
categories: ["Digital imaging", "Input devices"]
revision: 859362
updated: "2025-12-31"
---

# Libcamera

**Related articles**

- [Webcam setup](Webcam_setup.md)

*Libcamera* is a camera support library. It includes support for cameras that have poor or no support by upstream drivers.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [libcamera](https://archlinux.org/packages/?name=libcamera) package. Install the [pipewire-libcamera](https://archlinux.org/packages/?name=pipewire-libcamera) package to add support for [PipeWire](PipeWire.md).

## Usage

For applications that support it, libcamera can be used as is. Some applications need to use V4L2, so `libcamerify` from [libcamera-tools](https://archlinux.org/packages/?name=libcamera-tools) can use LD_PRELOAD to add a virtual V4L2 device that points to libcamera, for example running [cheese](https://aur.archlinux.org/packages/cheese/) (AUR) through this virtual device:

```
$ libcamerify cheese
```

## Debugging

Running `qcam` as provided by [libcamera-tools](https://archlinux.org/packages/?name=libcamera-tools) can show whether the camera in use is working even if other software does not support the libcamera APIs.

## See also

- [Libcamera website](https://libcamera.org/)
- [IPU6 camera support/guide in Fedora, including ways to debug libcamera](https://fedoraproject.org/wiki/Changes/IPU6_Camera_support)
- [Enabling/debugging libcamera in Firefox](https://jgrulich.cz/2024/12/13/when-your-webcam-doesnt-work-solving-firefox-and-pipewire-issues/)
