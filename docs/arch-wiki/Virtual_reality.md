---
title: "Virtual reality"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Virtual_reality"
license: "GFDL-1.3-or-later"
categories: ["Graphics"]
revision: 886213
updated: "2026-09-25"
---

# Virtual reality

> **This article or section needs expansion.** **Reason:** Rewrite in progress: many things in this article are outdated (Discuss in [Talk:Virtual reality#A rewrite or A complete Rewrite of the virtual reality page](https://wiki.archlinux.org/title/Talk:Virtual_reality#A_rewrite_or_A_complete_Rewrite_of_the_virtual_reality_page))

[Virtual reality](https://en.wikipedia.org/wiki/Virtual_reality) is the process of simulating an environment for a user, using a variety of peripherals, head mounted displays or [CAVEs](https://en.wikipedia.org/wiki/Cave_automatic_virtual_environment), and trackers. Instead of showing you a static viewpoint from a screen, it renders your viewpoint relative to where you are standing, on a head-attached or projected surface, to give an effect identical to your own eyes.

A number of peripherals have been released or are about to be released recently which have brought affordable, extremely immersive virtual reality to everyone. Most of these peripherals have full or partial Linux support, and many have [AUR](https://wiki.archlinux.org/title/Arch_User_Repository) packages.

## Hardware compatibility

The following is a non-exhaustive list of currently supported VR/XR devices, and what software supports them.

### PCVR HMDs

| Device | SteamVR | Monado |
|---|---|---|
| **Valve Index** | Yes | Yes |
| **HTC Vive/Vive Pro** | Yes | Yes |
| **HTC Vive Pro Eye** | Yes (eye tracking WIP) | Yes (eye tracking WIP) |
| **HTC Vive Pro 2** | Yes ([custom driver and patches](https://github.com/CertainLach/VivePro2-Linux-Driver) needed) | Yes (AMD GPUs only, 2 kernel patches required: [1](https://github.com/CertainLach/VivePro2-Linux-Driver/blob/master/kernel-patches/0002-drm-edid-parse-DRM-VESA-dsc-bpp-target.patch) [2](https://github.com/CertainLach/VivePro2-Linux-Driver/blob/master/kernel-patches/0003-drm-amd-use-fixed-dsc-bits-per-pixel-from-edid.patch)) |
| **Bigscreen Beyond** | Yes (AMD GPUs only, [kernel patch](https://gist.github.com/galister/08cddf10ac18929647d5fb6308df3e4b/raw/0f6417b6cb069f19d6c28b730499c07de06ec413/combined-bsb-6-10.patch) required) | Yes (AMD GPUs only, [kernel patch](https://gist.github.com/galister/08cddf10ac18929647d5fb6308df3e4b/raw/0f6417b6cb069f19d6c28b730499c07de06ec413/combined-bsb-6-10.patch) required) |
| **Pimax HMDs** | No (planned) | WIP (might work with [kernel patch](https://gist.githubusercontent.com/TayouVR/60e3ee5f95375827a66a8898bea02bec/raw/c85135c8d8821ebb2fa85629d837a41de57e12ef/pimax.patch)) |
| **WMR** | Yes (common HMDs, Monado SteamVR plugin) | Yes (6DoF controllers experimental) |
| **Oculus Rift CV1** | Yes (OpenHMD recommended) | Yes (OpenHMD recommended) |
| **Oculus Rift S** | Yes (Monado SteamVR plugin) | Yes (6DoF controllers experimental) |
| **Varjo HMDs** | Yes\*see notes | Untested |

Most Varjo HMDs will work out of the box. However on XR/VR series HMDs may not track correctly if you are not using the lighthouse tracking mode. On XR series headsets, they will not have all cameras active. This is because a custom driver is needed for these to work correctly This also includes LIDAR if your headset supports it. eye tracking WIP.

In addition, there is an experimental PC-PC stream client for WiVRn that might work with the above HMDs that are supported by Monado.

### Standalone HMDs

Entries marked with "Yes" but without store links can be sideloaded from their corresponding project websites.

| Device | WiVRn | SteamVR through ALVR | SteamVR through Steam Link |
|---|---|---|---|
| **Meta Quest 2/3/3S/Pro** | Yes ([Meta Quest Store](https://www.meta.com/experiences/7959676140827574/)) | Yes ([Meta Quest Store](https://www.meta.com/experiences/7674846229245715)) | Yes ([Meta Quest Store](https://www.oculus.com/experiences/quest/5841245619310585/)) |
| **Meta Quest 1** | Yes | Yes ([Sidequest](https://sidequestvr.com/app/9/alvr)) | No |
| **Pico 4/4 Ultra** | Yes | Yes | Yes ([Pico Store](https://store-global.picoxr.com/global/detail/1/7494362493653958711)) |
| **Pico Neo 3** | Yes | Yes | Yes ([Pico Store](https://store-global.picoxr.com/global/detail/1/7494362493653958711)) |
| **HTC Vive Focus 3** | Yes | Yes | Yes ([Viveport](https://www.viveport.com/apps/88fa627f-6c4e-4dc2-a3f2-f593d14c3207)) |
| **HTC Vive XR Elite** | Yes | Yes | Yes ([Viveport](https://www.viveport.com/apps/88fa627f-6c4e-4dc2-a3f2-f593d14c3207)) |
| **Lynx R1** | Yes | Yes | No |
| **Apple Vision Pro** | No | Yes ([Apple App Store](https://apps.apple.com/app/alvr/id6479728026)) | No |
| **Samsung Galaxy XR** | Yes | No ([partially working](https://github.com/alvr-org/ALVR/issues/3070)) | No |
| **Steam Frame** | No ([GitHub issue](https://github.com/WiVRn/WiVRn/issues/1114)) | Untested | Yes, see [#Steam Frame](Virtual_reality.md#steam-frame) |

#### Steam Frame

To enable Multi-Link streaming via the provided dongle, set your [regulatory domain](Network_configuration/Wireless/tips-and-tricks.md#respecting-the-regulatory-domain).

After installing [SteamVR](Virtual_reality.md#openvr--steamvr), if you have issues with the default version, right click on the application in Steam, select "Manage" and go to the "Game Versions & Betas" section. Select "beta".

### Tracking devices

| Device | SteamVR | Monado | WiVRn |
|---|---|---|---|
| **Vive/Tundra trackers** | Yes (native or spacecal) | Yes (native or motoc) | Yes (motoc) |
| **SlimeVR trackers** | Yes | Yes | Yes |
| **Project Babble** | Yes (oscavmgr) | Yes (oscavmgr) | Yes (oscavmgr) |
| **Eyetrack VR** | Yes (oscavmgr) | Yes (oscavmgr) | Yes (oscavmgr) |
| **Mercury hand tracking** | No | Yes (survive driver only) | No |
| **Lucid VR gloves** | ? | Yes (survive driver only) | No |
| **Kinect based FBT** | Yes | Yes (experimental) | WIP |
| **Standable FBT** | Setup-dependant¹ | No | No |

1. Depending on your SteamVR setup, may require modifications to SteamVR and/or Proton to allow the proper communication.

## Supported runtimes and toolkits

### OpenXR

[OpenXR](https://www.khronos.org/openxr/) is an open, royalty-free standard for access to virtual reality and augmented reality platforms and devices. It is maintained by the Khronos Group and adopted by most of the industry. Most runtimes support OpenXR.

### Monado

[Monado](https://monado.dev/) is an open source OpenXR runtime developed by Collabora. It is under heavy development and aims to provide a common runtime supporting most headsets. Current progress can be found here: <https://monado.freedesktop.org/>

Install using [monado](https://aur.archlinux.org/packages/monado/) (AUR).

#### Envision

[Envision](https://gitlab.com/gabmus/envision) is a graphical app that acts as an orchestrator to get a full [Monado](https://lvra.gitlab.io/docs/fossvr/monado/) setup up and running with a few clicks. Envision attempts to construct a working runtime with both a native OpenXR and an OpenVR API, provided by [XRizer](https://github.com/Supreeeme/xrizer) or [OpenComposite](https://lvra.gitlab.io/docs/fossvr/opencomposite/), for client applications to utilize.

#### WiVRn

[WiVRn](https://github.com/WiVRn/WiVRn/) is a runtime based on Monado, capable of streaming to standalone headsets. It currently supports most available Android based HMDs, and also has experimental support for PC to PC streaming.

Upstream recommends to install [wivrn-server](https://aur.archlinux.org/packages/wivrn-server/) (AUR), [xrizer](https://aur.archlinux.org/packages/xrizer/) (AUR) or [xrizer-git](https://aur.archlinux.org/packages/xrizer-git/) (AUR) (for compatibility with Steam games and OpenVR applications), and optionally [wivrn-dashboard](https://aur.archlinux.org/packages/wivrn-dashboard/) (AUR) for the dashboard. It is also available [via Flatpak](https://flathub.org/apps/io.github.wivrn.wivrn). You can install the Android client from your devices' store, download the prebuilt Android client from the [GitHub releases](https://github.com/WiVRn/WiVRn/releases) to sideload, or compile it yourself according to the [build documentation](https://github.com/WiVRn/WiVRn/blob/master/docs/building.md#client-headset).

### OpenVR / SteamVR

OpenVR is an effort by Valve to create an open API for VR development. Unfortunately, while the API is open, the actual default implementation (SteamVR) is not. SteamVR also provides an OpenXR runtime.

#### Setting up SteamVR

[Install](Help/Reading.md#installation-of-packages) [Vulkan](Vulkan.md) and [Steam](Steam.md). If using [NVIDIA](NVIDIA.md) drivers, you may need to set the [VK_DRIVER_FILES](Vulkan.md#nvidia---vulkan-is-not-working-and-can-not-initialize) environment variable. Required dependencies for 32-bit packages are: [lib32-gtk2](https://aur.archlinux.org/packages/lib32-gtk2/) (AUR), [lib32-libva](https://archlinux.org/packages/?name=lib32-libva), [lib32-libvdpau](https://aur.archlinux.org/packages/lib32-libvdpau/) (AUR).

From Steam, install SteamVR from the tools menu.

#### ALVR

ALVR is a SteamVR driver which allows streaming to standalone headsets like the Meta/Oculus Quest. It is available in the [alvr](https://aur.archlinux.org/packages/alvr/) (AUR) package.

#### Steam Link

Valve's closed-source Steam Link App allows streaming games from a PC running SteamVR to supported headsets without relying on third-party software. It supports both a VR mode for proper VR games and a flat-screen mode for desktop games. If the App finds your PC but fails to connect to SteamVR, you may have to open some ports in your firewall as described [here](https://help.steampowered.com/faqs/view/3E3D-BE6B-787D-A5D2).

### OpenHMD

[OpenHMD](http://www.openhmd.net/) is currently not maintained, and should be treated as deprecated for all but older HMD's. It aimed to provide a Free and Open Source API and drivers for immersive technology, such as head mounted displays with built in head tracking. The aim was to implement support for as many devices as possible in a portable, cross-platform package.

OpenHMD only supports older devices such as Oculus Rift, HTC Vive, Sony PSVR, Deepoon E2 and others, so it is not needed for newer devices, and should not be considered. Most of the HMD driver efforts are now going towards Monado. There's a [fork](https://github.com/thaytan/OpenHMD) focusing on Oculus Rift CV1 tracking, and it's still recommended for that specific headset; use Monado otherwise.

#### SteamVR support

It is possible to use OpenHMD with SteamVR. To do that, you need to install [steamvr-openhmd-git](https://aur.archlinux.org/packages/steamvr-openhmd-git/) (AUR) and create a symlink that points to the OpenHMD SteamVR driver inside your SteamVR drivers directory, for example:

```
$ ln -s /usr/lib/steamvr/openhmd ~/.steam/steam/steamapps/common/SteamVR/drivers/openhmd
```

## Other software

### vr-video-player

A simple tool to view any [X11](Xorg.md) window inside your VR headset. vr-video-player supports stereoscopic/180°/360° videos/games. vr-video-player also lets you view regular videos/games/windows inside VR as a flat screen.

Available as [vr-video-player](https://aur.archlinux.org/packages/vr-video-player/) (AUR).

#### xr-video-player

A fork of vr-video-player for OpenXR and wayland that uses pipewire to capture a window or screen/s.

Available as [xr-video-player-git](https://aur.archlinux.org/packages/xr-video-player-git/) (AUR).

#### Bino

A video player with a focus on 3D and Virtual Reality. Bino can play stereoscopic 3D and 360°/180° videos, and display them on 3D displays and in Virtual Reality environments including SteamVR and CAVEs.

Available as [bino](https://aur.archlinux.org/packages/bino/) (AUR), [bino-git](https://aur.archlinux.org/packages/bino-git/) (AUR) or [Flatpak](https://flathub.org/en/apps/org.bino3d.bino).

### SideQuest

SideQuest can be used to install [APK files](https://en.wikipedia.org/wiki/APK_file) to your Oculus Quest. It is available as [sidequest-bin](https://aur.archlinux.org/packages/sidequest-bin/) (AUR).

See <https://sidequestvr.com/setup-howto> for installation steps:

1. Create an Oculus developer account.
2. Turn on Quest in developer mode (e.g., with your phone) and connect your Quest via cable.
3. Press *Allow USB debugging* inside Quest.

See the [SideQuest website](https://sidequestvr.com) for more information.

### WayVR

[WayVR](https://github.com/wlx-team/wayvr) is a lightweight OpenXR/OpenVR overlay that can mirror and control X11/Wayland desktops. It can also act as a Wayland compositor.

Available as [wayvr](https://aur.archlinux.org/packages/wayvr/) (AUR) and [wayvr-git](https://aur.archlinux.org/packages/wayvr-git/) (AUR).

### Stardust XR

[Stardust XR](https://stardustxr.org/) ([GitHub](https://github.com/StardustXR)) is a modular XR display server. It can act as an overlay (and can run side by side with wlx-overlay-s) or as a standalone application. It can provide a Wayland compositor using [stardust-xr-flatland](https://aur.archlinux.org/packages/stardust-xr-flatland/) (AUR), an application launcher with [stardust-xr-protostar](https://aur.archlinux.org/packages/stardust-xr-protostar/) (AUR), skyboxes/home environments with [stardust-xr-atmosphere](https://aur.archlinux.org/packages/stardust-xr-atmosphere/) (AUR) and several other features using [other packages](https://aur.archlinux.org/packages?K=stardust-xr). Install the server with [stardust-xr-server](https://aur.archlinux.org/packages/stardust-xr-server/) (AUR); you can also install [stardust-xr-telescope](https://aur.archlinux.org/packages/stardust-xr-telescope/) (AUR) for a premade startup script.

### Standable

[Standable: Full Body Estimation](https://store.steampowered.com/app/2370570/Standable_Full_Body_Estimation/) is a paid application specifically to help with full body tracking and estimation. In some areas, Standable can be quite useful mostly in the terms of tracker calibration. Standable is well known for not being easy to work with on Linux. This is because of how SteamVR handles loopback/virtual devices on Linux. Multiple things have to be modified for Standdable work correctly. Namely the correct SteamVR directories have to be told to Standable & [Proton](Steam.md#proton-steam-play) . It is also notable that **Standable only works on SteamVR** due to the fact that it is a SteamVR plugin and requires [SteamDRM](https://partner.steamgames.com/doc/features/drm).

## Troubleshooting

### SteamVR support

#### Configuration or startup errors

SteamVR/OpenVR creates a directory `~/.openvr` that can get misconfigured over the various versions. Delete that directory and completely uninstall/reinstall SteamVR.

It can also apparently have trouble accessing different HMD's under some configurations. Please refer to the HMD compatibilty chart to see if your headset is compatible.

### Games/Programs

Most XR applications run without major issues through [Proton](Steam.md#proton-steam-play) or Proton GE. [Proton-GE-RTSP](https://github.com/SpookySkeletons/proton-ge-rtsp), which provides targeted fixes for VRChat and other social VR platforms, can be installed using [protonup-qt](https://aur.archlinux.org/packages/protonup-qt/) (AUR) or [protonup-rs](https://aur.archlinux.org/packages/protonup-rs/) (AUR). If a game has issues running through Proton, please refer to the game's Linux/Wine compatibility information, [ProtonDB](https://www.protondb.com/) and documentation for the XR runtimes and compatibility layers in use for possible fixes.

### Other Issues

Because of the nature of VR on Linux it is very common for a wide variety of issues to pop up, and because of the sheer amount of possible issues, it is not possible to write out everything here. Instead, please refer to either the software's respective documentation, the [Linux VR Adventures Wiki](https://lvra.gitlab.io), or the [Linux VR Adventures Discord](https://discord.gg/phCEHFyMZP) for help on any possible issue you are facing.
