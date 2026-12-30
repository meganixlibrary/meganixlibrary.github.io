---
title: "OpenRGB"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/OpenRGB"
license: "GFDL-1.3-or-later"
revision: 886224
updated: "2026-09-25"
---

# OpenRGB

> **This article or section needs expansion.** **Reason:** This page needs more detailing out in terms of configuration, supported devices, troubleshooting, etc. Also needs categorization and cross-linking to and from this page (Discuss in [Talk:OpenRGB](https://wiki.archlinux.org/title/Talk:OpenRGB))

The [OpenRGB](https://openrgb.org/) project aims to control RGB lighting devices while being vendor agnostic across Linux, Mac and Windows.

## Supported devices

OpenRGB supports over 2,500 different devices, and more are added all the time. A searchable list of supported devices is available in the OpenRGB website: <https://openrgb.org/devices.html>

## Installation

> **Warning:** OpenRGB interacts directly with hardware using reverse engineered protocols. While great efforts are made to prevent damage, there is always some risk of damage or bricking when interacting directly with hardware. By installing and using OpenRGB you accept this risk.

OpenRGB can be [installed](Help/Reading.md#installation-of-packages) with the [openrgb](https://archlinux.org/packages/?name=openrgb) package, which tracks the released version.

The [openrgb-git](https://aur.archlinux.org/packages/openrgb-git/) (AUR) package is also available, which is equivalent to the [Pipeline](https://openrgb.org/releases.html#pl) release of OpenRGB. It includes the latest bug fixes and hardware support, but is considered less stable.

Install the optional [i2c-tools](https://archlinux.org/packages/?name=i2c-tools) for RAM / Motherboard RGB control on desktop devices.

[Start/enable](Help/Reading.md#control-of-systemd-units) `openrgb.service` and enable "Load Profile on Service Startup" in the settings to have your profile apply on boot.

## Plugins

[Official plugins for OpenRGB](https://openrgb.org/plugins.html) are available in the [AUR](https://wiki.archlinux.org/title/Arch_User_Repository). Due to API changes being implemented recently (July 2026) [\[1\]](https://floss.social/@OpenRGB/116869819760926652), separate packages are available to maintain compatibility:

| Plugin | Plugin for Release ([openrgb](https://archlinux.org/packages/?name=openrgb)) | Plugin for Pipeline ([openrgb-git](https://aur.archlinux.org/packages/openrgb-git/) (AUR)) |
|---|---|---|
| [OpenRGB Effects Plugin](https://openrgb.org/plugin_effects.html) | [openrgb-plugin-effects](https://aur.archlinux.org/packages/openrgb-plugin-effects/) (AUR) | [openrgb-plugin-effects-git](https://aur.archlinux.org/packages/openrgb-plugin-effects-git/) (AUR) |
| [OpenRGB Visual Map Plugin](https://openrgb.org/plugin_visual_map.html) | [openrgb-plugin-visual-map](https://aur.archlinux.org/packages/openrgb-plugin-visual-map/) (AUR) | [openrgb-plugin-visual-map-git](https://aur.archlinux.org/packages/openrgb-plugin-visual-map-git/) (AUR) |
| [OpenRGB Hardware Sync Plugin](https://openrgb.org/plugin_hardware_sync.html) | [openrgb-plugin-hardware-sync](https://aur.archlinux.org/packages/openrgb-plugin-hardware-sync/) (AUR) | [openrgb-plugin-hardware-sync-git](https://aur.archlinux.org/packages/openrgb-plugin-hardware-sync-git/) (AUR) |
| [OpenRGB E1.31 Receiver Plugin](https://openrgb.org/plugin_e131_receiver.html) | [openrgb-plugin-e131-receiver](https://aur.archlinux.org/packages/openrgb-plugin-e131-receiver/) (AUR) | [openrgb-plugin-e131-receiver-git](https://aur.archlinux.org/packages/openrgb-plugin-e131-receiver-git/) (AUR) |
| [OpenRGB Scheduler Plugin](https://openrgb.org/plugin_scheduler.html) | [openrgb-plugin-scheduler](https://aur.archlinux.org/packages/openrgb-plugin-scheduler/) (AUR) | [openrgb-plugin-scheduler-git](https://aur.archlinux.org/packages/openrgb-plugin-scheduler-git/) (AUR) |
| [Http Hooks Plugin](https://gitlab.com/OpenRGBDevelopers/OpenRGBHttpHookPlugin) | [openrgb-plugin-http-hook](https://aur.archlinux.org/packages/openrgb-plugin-http-hook/) (AUR) | [openrgb-plugin-http-hook-git](https://aur.archlinux.org/packages/openrgb-plugin-http-hook-git/) (AUR) |

Other plugins may be available: [AUR search](https://aur.archlinux.org/packages?K=openrgb-plugin)

## Troubleshooting

### Prevent hardware detection at startup

OpenRGB can be launched with `--nodetect` to skip hardware detection as it starts. This allows you to change OpenRGB settings without it interacting with your hardware.

### Disable specific hardware

If you want to disable OpenRGB from interacting with certain devices, you can disable them in Settings -> Supported Devices. If the issue prevents you from reaching this menu, see [#Prevent hardware detection at startup](OpenRGB.md#prevent-hardware-detection-at-startup).

### System crashes or instability

Very rarely, OpenRGB may cause system instability with certain devices. Example (now fixed): [Sapphire Radeon RX 9070 XT](https://gitlab.com/CalcProgrammer1/OpenRGB/-/work_items/4888).

The first thing to try is to upgrade to the latest Pipeline version, where it may already be fixed - see [#Installation](OpenRGB.md#installation).

If the issue persists in Pipeline, you should disable the affected device in OpenRGB: [#Disable specific hardware](OpenRGB.md#disable-specific-hardware). This will prevent OpenRGB from using the device, while still allowing control of all other RGB devices. Search for open issues in the [issue tracker](https://gitlab.com/CalcProgrammer1/OpenRGB/-/work_items), or open a new issue if there is none.
