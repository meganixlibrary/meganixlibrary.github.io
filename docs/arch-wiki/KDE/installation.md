---
title: "KDE: Installation"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/KDE#Installation"
license: "GFDL-1.3-or-later"
aliases: ["KDE4", "KWin"]
categories: ["KDE"]
revision: 888518
updated: "2026-10-22"
part_of: "KDE.md"
---

# KDE: Installation

## Plasma

[Install](../Help/Reading.md#installation-of-packages) the [plasma-meta](https://archlinux.org/packages/?name=plasma-meta) meta-package or the [plasma](https://archlinux.org/groups/x86_64/plasma/) group. For differences between [plasma-meta](https://archlinux.org/packages/?name=plasma-meta) and [plasma](https://archlinux.org/groups/x86_64/plasma/) see [Meta package and package group#Difference between meta package and package group](https://wiki.archlinux.org/title/Meta_package_and_package_group#Difference_between_meta_package_and_package_group). Alternatively, for a more minimal Plasma installation, install the [plasma-desktop](https://archlinux.org/packages/?name=plasma-desktop) package. Upstream KDE has [package and setup recommendations](https://community.kde.org/Distributions/Packaging_Recommendations) to get a fully-featured Plasma session.

If you are an [NVIDIA](../NVIDIA.md) user, ensure the [DRM kernel mode setting](../NVIDIA.md#drm-kernel-mode-setting) is enabled.

## Plasma Mobile

[Install](../Help/Reading.md#installation-of-packages) [plasma-mobile](https://archlinux.org/packages/?name=plasma-mobile) and [plasma-settings](https://archlinux.org/packages/?name=plasma-settings).

## Plasma Bigscreen

[Install](../Help/Reading.md#installation-of-packages) [plasma-bigscreen](https://archlinux.org/packages/?name=plasma-bigscreen).

## KDE applications

To install the full set of KDE applications, install the [kde-applications-meta](https://archlinux.org/packages/?name=kde-applications-meta) meta-package or the [kde-applications](https://archlinux.org/groups/x86_64/kde-applications/) group. If you only want KDE applications for a certain category, like gaming or education, install the relevant dependency of [kde-applications-meta](https://archlinux.org/packages/?name=kde-applications-meta). Note that installing applications alone will not install any version of Plasma.

## Unstable releases

See [Official repositories#kde-unstable](https://wiki.archlinux.org/title/Official_repositories#kde-unstable) for beta releases.
