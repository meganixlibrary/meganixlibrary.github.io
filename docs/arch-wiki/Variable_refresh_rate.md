---
title: "Variable refresh rate"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Variable_refresh_rate"
license: "GFDL-1.3-or-later"
categories: ["Graphics", "X server", "Gaming"]
revision: 887484
updated: "2026-10-11"
---

# Variable refresh rate

**Related articles**

- [Xrandr](Xrandr.md)
- [Xorg](Xorg.md)
- [AMDGPU](AMDGPU.md)
- [NVIDIA](NVIDIA.md)
- [Sway](Sway.md)

[Variable refresh rate](https://en.wikipedia.org/wiki/Variable_refresh_rate) (VRR), also referred to as adaptive sync, allows the monitor to adjust its refresh rate to the output signal. This allows for games to eliminate screen tearing with less of the usual downsides of Vsync (such as stuttering). For a comprehensive look at VRR see [PC Gaming Wiki](https://pcgamingwiki.com/wiki/Glossary:Variable_refresh_rate_%28VRR%29).

## Overview

> **This article or section is out of date.** **Reason:** It looks like this needs to be updated to reflect the latest Intel GPUs. (Discuss in [Talk:Variable refresh rate](https://wiki.archlinux.org/title/Talk:Variable_refresh_rate))

There are multiple implementations of VRR:

- [FreeSync](https://en.wikipedia.org/wiki/FreeSync) is AMD's implementation of VESA's VRR standard, and the phrases are often used interchangeably. FreeSync branded monitors should be compatible with all VESA compatible drivers.
- [G-SYNC](https://en.wikipedia.org/wiki/G-SYNC) is NVIDIA's proprietary hardware and software implementation of VRR.
- Intel implements VESA's standard [starting with 11th Gen integrated graphics](https://software.intel.com/content/www/us/en/develop/articles/enabling-intel-adaptive-sync-with-11th-generation-intel-processor-graphics-and-microsoft.html) and dedicated GPUs.

For setup purposes, it is necessary to differentiate between "native" G-SYNC monitors that licenses Nvidia's own chip, and *G-SYNC Compatible* monitors, FreeSync monitors which support a subset of G-SYNC's functionality. [\[1\]](https://www.howtogeek.com/755346/g-sync-compatible-vs-g-sync-whats-the-difference/) Within the category of G-SYNC Compatible monitors, the monitor may or may not be validated by NVIDIA. [\[2\]](https://www.nvidia.com/en-us/geforce/news/g-sync-ces-2019-announcements/) [\[3\]](https://www.nvidia.com/en-us/geforce/news/g-sync-compatible-validation/) Even if a VRR monitor has not passed NVIDIA's validation (and thus would not be called G-SYNC Compatible in marketing material), you may still be capable of using it with G-SYNC.

**VRR compatibility and implementations**

| Driver | VESA | G-SYNC |
|---|---|---|
| **[AMDGPU](AMDGPU.md)** | FreeSync | No |
| **[Intel](Intel_graphics.md)** | Yes | No |
| **[Nouveau](Nouveau.md)** | No | No |
| **[NVIDIA](NVIDIA.md)** | G-SYNC Compatible | G-SYNC |

> **Note:** Nvidia GPUs older than their 10 series do not support G-SYNC Compatible monitors.

## Hardware configuration

The monitor must be plugged in via DisplayPort. Some displays which implement (at least part of) the HDMI 2.1 specification also support VRR over HDMI. This is [supported](https://www.phoronix.com/scan.php?page=news_item&px=NVIDIA-440.31-Linux-Release) by the Nvidia driver and is supported by the AMD driver (pre HDMI 2.1) in Kernel 5.13 and later [\[4\]](https://www.phoronix.com/scan.php?page=news_item&px=Linux-5.13-Released).

Some monitors may not support VRR at their maximum refresh rate. For example, a monitor that supports 165Hz may only support VRR when set to use 144Hz or less.

## Wayland configuration

> **Note:** For NVIDIA graphics cards, VRR Wayland using the proprietary driver [requires a Volta GPU architecture or newer](https://forums.developer.nvidia.com/t/wayland-information-for-r545-beta-release/214275).
>
> NVIDIA has shipped VRR Wayland support starting with driver version 525. Until 545, there are forced VSync issues. Past that, there are still remaining issues which are covered by the [VRR Wayland thread](https://forums.developer.nvidia.com/t/feature-g-sync-freesync-under-wayland-session/220822/5) on NVIDIA forums.

### Desktop environments

#### GNOME

Since GNOME [version 50](https://release.gnome.org/50/#:~:text=Improved%20Variable%20Refresh,in%20GNOME%2050.), the variable refresh rate functionality is enabled by default and can be activated for capable monitors in the GNOME settings app, under the *Display* section.

When enabled, GNOME automatically enables VRR for all fullscreen applications.

#### KDE Plasma

The default Plasma session has `Adaptive sync` set to `Never`.[\[5\]](https://invent.kde.org/plasma/kwin/-/commit/701f1cec07753b3b27d11b9a71e95fab929d3a8a)

To enable it, go to *System Settings > Display & Monitor > Display Configuration > Adaptive sync*. [Three options](https://www.reddit.com/r/kde/comments/vm5nt8/comment/idzt81l/) are available:

- **Never**: ignore VRR and always run at the highest configured refresh rate.
- **Automatic**: enabled only for opaque fullscreen windows.
- **Always**: always enabled regardless of window state.

### Window managers

#### Sway

Sway supports variable refresh rate. To enable it for all of your outputs you can add the following to the sway configuration, or apply the setting to on a per output basis:

```
output * adaptive_sync on
```

You can verify that your display supports adaptive sync with swaymsg:

`$ swaymsg -t get_outputs`
```
Output DP-1 'Display Name'
  Adaptive sync: enabled
```

> **Note:** VRR may not work if an application is full screen in sway. Direct scanout must be disabled by launching sway with `-D noscanout`. <https://github.com/swaywm/sway/issues/7370#issuecomment-1380986291>

#### Hyprland

Hyprland supports variable refresh rate. To enable it, you need to add either `vrr = 1` or `vrr = 2`[\[6\]](https://wiki.hypr.land/Configuring/Basics/Variables/#misc) in the misc section of your `hyprland.lua` :

```
hl.config({
    misc = {
        vrr = 1,
    },
})
```

Alternatively you can define `vrr` as an extra argument for the monitor(s)[\[7\]](https://wiki.hypr.land/Configuring/Basics/Monitors/#vrr) variable:

```
-- Example monitor configuration
hl.monitor({
    output   = "DP-1",
    mode     = "2560x1440@240",
    position = "0x0",
    scale    = 1,
    vrr      = 1,
})

hl.monitor({
    output    = "DP-2",
    mode      = "2560x1440@165",
    position  = "-1440x-600",
    scale     = 1,
    transform = 1,
    vrr       = 1,
})
```

`vrr = 1` always enables variable refresh rate, while `vrr = 2` only enables it for fullscreen applications.

You can verify that your display supports adaptive sync with hyprctl:

`$ hyprctl monitors`
```
Monitor DP-1 (ID 0):
	...
	vrr: true
	...
     
Monitor DP-2 (ID 1):
	...
	vrr: true
	...
```

#### niri

Niri supports variable refresh rate. To enable it, you need to add either `variable-refresh-rate` or `variable-refresh-rate on-demand=true`[\[8\]](https://yalter.github.io/niri/Configuration%3A-Outputs.html) in your output section of your `config.kdl` :

```
output "DP-1" {
   variable-refresh-rate
}
```

`variable-refresh-rate` always enables variable refresh rate, while `variable-refresh-rate on-demand=true` will only enable VRR when a window matches the variable-refresh-rate window rule[\[9\]](https://yalter.github.io/niri/Configuration%3A-Window-Rules.html). This is helpful to avoid various issues with VRR, since it can be disabled most of the time, and only enabled for specific windows, like games or video players.

You can check whether an output supports VRR:

`$ niri msg outputs`
```
 Output "Display Name" (DP-1)
  ...
  Variable refresh rate: supported
```

## Xorg configuration

### Enable on AMDGPU

> **Note:** Enabling VariableRefresh on AMDGPU using Xorg also requires TearFree to be enabled, or instability may occur. See [AMDGPU#Xorg configuration](AMDGPU.md#xorg-configuration)

FreeSync is only available if your [monitor is compatible with FreeSync](https://www.amd.com/en/products/freesync-monitors), as well as if your [GPU is compatible with FreeSync](https://www.amd.com/en/products/graphics/technologies/freesync.html#faq):

Compatible GPUs include all AMD Radeon™ graphics cards beginning with Radeon™ RX 200 Series, released in 2013, and all newer Radeon consumer graphics products that use GCN 2.0 architecture and later.

#### Using an Xorg conf file

Add the line to your AMDGPU [.conf](AMDGPU.md#xorg-configuration) file in the `Section "OutputClass"` block:

```
Option "VariableRefresh" "true"
```

Verify *vrr_capable* is set to *1* using [xrandr](Xrandr.md):

`$ xrandr --props`
```
vrr_capable: 1
        range: (0, 1)
```

xrandr will show the properties for all video output ports; make sure to look at the one that's actually connected to your monitor - the other outputs will report vrr_capable: 0.

#### Multi-monitor configuration

Suppose you have a new 144Hz FreeSync capable monitor and want to use it as your primary monitor and connect your old 60Hz monitor as secondary monitor. In that case you may want to enable the AsyncFlipSecondaries option in your AMDGPU [.conf](AMDGPU.md#xorg-configuration) file in the `Section "OutputClass"` block:

```
Option "AsyncFlipSecondaries" "true"
```

This option is available since xorg-server release 21.1.0 and will allow synchronized page flips up to the highest refresh rate your primary monitor supports. Your secondary monitor(s) may exhibit tearing however.

### Enable on NVIDIA

#### Using a Xorg conf file

> **This article or section needs expansion.** **Reason:** This section needs info. (Discuss in [Talk:Variable refresh rate](https://wiki.archlinux.org/title/Talk:Variable_refresh_rate))

#### Via nvidia-settings

"Native" G-SYNC and validated G-SYNC Compatible monitors should automatically have VRR enabled. To check the state of your monitors, open [nvidia-settings](https://archlinux.org/packages/?name=nvidia-settings) and navigate to your GPU (e.g. *GPU 0*), under which there will be an node for each active monitor (e.g. *DP-0*, *HDMI-0*). In each of those monitor frames, the *G-SYNC Mode Available* indicates the status of G-SYNC support, either: [\[10\]](https://github.com/NVIDIA/nvidia-settings/blob/510/src/gtk+-2.x/ctkdisplaydevice.c#L872-L905) [\[11\]](https://github.com/NVIDIA/nvidia-settings/blob/510/src/libXNVCtrl/NVCtrl.h#L3541-L3551)

- *G-SYNC*, indicating that this is a "native" G-SYNC monitor. Full G-SYNC support is enabled by default.
- *G-SYNC Compatible*, indicating that this is a validated G-SYNC Compatible monitor. G-SYNC support is enabled by default.
- *G-SYNC Unvalidated*, indicating that this is an unvalidated G-SYNC Compatible monitor. G-SYNC support is not enabled by default. [\[12\]](https://github.com/NVIDIA/nvidia-settings/blob/510/src/gtk+-2.x/ctkdisplayconfig.c#L4628-L4674)
- *None*, indicating that this monitor does not seem to support G-SYNC. Note that there are some FreeSync VRR monitors which are not G-SYNC compatible at all. [\[13\]](https://www.howtogeek.com/755346/g-sync-compatible-vs-g-sync-whats-the-difference/)

If you have an unvalidated G-SYNC Compatible monitor, you can override NVIDIA's default and enable VRR with it:

- In [nvidia-settings](https://archlinux.org/packages/?name=nvidia-settings) go to the *X Server Display Configuration* page, then under the *Advanced* button is the option to *Allow G-SYNC on monitor not validated as G-SYNC Compatible*. Click *apply*.
- Now, under *OpenGL settings*, check *Allow G-SYNC/G-SYNC Compatible*. In the same menu, you can check the *show G-SYNC indicator* option to display an indicator that G-SYNC is working in the top right corner.

> **Note:** If a monitor did fail NVIDIA's certification to be G-SYNC compatible, there may be issues with the experience such as poor image quality, flickering, or lack of VRR activation due to limited refresh rate range. [\[14\]](https://www.nvidia.com/en-us/geforce/news/g-sync-compatible-validation/)

## Testing

> **The factual accuracy of this article or section is disputed.** **Reason:** This section lists both vrrtest and love packages, but also tells the user to clone the repository manually (which one?). It is confusing. Ideally, vrrtest should be removed and love should be the only one recommended, as it is officially packaged. (Discuss in [Talk:Variable refresh rate](https://wiki.archlinux.org/title/Talk:Variable_refresh_rate))

[VRRTest](https://github.com/Nixola/VRRTest) is a simple testing tool which should work for FreeSync and G-Sync. Install [vrrtest](https://aur.archlinux.org/packages/vrrtest/) (AUR), or manually install the [love](https://archlinux.org/packages/?name=love) package, clone the repository, then run

```
$ love /path/to/cloned/repository/src
```

With VRR off, if the application's FPS is less than the monitor's native refresh rate then the bars will stutter a lot since frames are being skipped. With VRR active, the bars will always move smoothly across the screen since the screen's refresh rate will match the application's refresh rate. Even with VRR functional you may experience tearing in which case you can also enable the [TearFree](AMDGPU.md#tear-free-rendering) option for AMDGPU; with both enabled there should be neither stuttering nor tearing (what is the nvidia equivalent?).

If you are using a Nvidia GPU, you can test G-SYNC compatibility with [gl-gsync-demo](https://aur.archlinux.org/packages/gl-gsync-demo/) (AUR). This program will allow you to test VRR and Vsync so you can observe resulting effects. See project's [Readme](https://github.com/dahenry/gl-gsync-demo/blob/master/README.md) for more information.

According to [this](https://linuxreviews.org/HOWTO_enable_Adaptive_Vertical_Sync_%28Freesync%29_on_AMD_GPUs#Get_ready_for_much_disappointment_once_you_have_it_working) page: "gl-gsync-demo is made with G-SYNC but that does not matter, it will test AMD adaptive sync just fine". However, it may still not work as expected for FreeSync testing.

## Change VRR range of a FreeSync monitor

Freesync monitors usually have a limited range for VRR that are much lower than their maximum refresh rate, or that does not extend to the minimum refresh it is capable of. It should be possible to underclock or overclock the monitor to change the Freesync range.

> **Warning:** Overclocking your monitor may cause it to run hot and possibly cause harm. **Underclocking**, however, should be safe.

### Obtaining the EDID file

External Display Identification Data (EDID) stores driver information about your monitor. By default, this file is sent by your monitor and read on connect.

#### NVIDIA

For NVIDIA users, you will need to extract this file using something like [read-edid](https://archlinux.org/packages/?name=read-edid) or [nvidia-settings](https://archlinux.org/packages/?name=nvidia-settings).

#### AMD

For modern AMD GPUs, the kernel should expose a read-only copy of the EDID via the sysfs (i.e. `/sys/class/drm/card0-DP-2/edid`).

### Editing the EDID File

You can edit this file with [wxedid](https://aur.archlinux.org/packages/wxedid/) (AUR).

#### Alternative method (AW EDID Editor)

Sometimes, wxedid will refuse to save the file with an error such as:

```
CEA_Set_DTD_Offset(): num_dbc=6, num_dtd=4, dtd_offs=42
[E!] Assemble EDID FAILED.
wxedid[2]: src/EDID_main.cpp.864 [-1] [E!] Invalid number of extension blocks
```

In that case, [AW EDID Editor](https://www.analogway.com/products/aw-edid-editor#downloads) (Windows, runs under Wine) can be used.

The relevant section will be under *EDID Base > Detailed Descriptor > Block Descriptor > Block 2*, then under *Block Descriptor Type > Display > Range Limits*.

### Applying the modified EDID

> **This article or section needs expansion.** **Reason:** This section needs verification from users with a freesync monitor please consider contributing. (Discuss in [Talk:Variable refresh rate](https://wiki.archlinux.org/title/Talk:Variable_refresh_rate))

#### X11

Make a Xorg [.conf](Xorg.md#using-conf-files) file for your monitor and add a path to the custom EDID file you have edited. See [xrandr](Xrandr.md) to find out the other information about your monitor.

`/etc/X11/xorg.conf.d/10-monitor.conf`
```
Section "Screen"
    Identifier "Screen0"
    Device "nvidia" # e.g. Radeon, nvidia
    Monitor "DP1"
    Option “CustomEDID” “MONITOR:/home/USER/Desktop/modified-edid.bin”
EndSection
```

> **Note:** Edit “MONITOR” in the file to be the correct display ID. You can get the display ID with the `xrandr -–query` command.

#### Wayland

The most reliable way to apply the EDID on [Wayland](Wayland.md) is to add your modified EDID to your [initramfs](Arch_boot_process.md#initramfs) (if using one) and then specifying it as a boot parameter.

> **Warning:** Overriding EDID with this method is port-specific and will not work properly if the monitors are **physically** re-ordered to another connector. It is not recommended to perform any change in hardware connectors while using this method. Unplugging monitors should be safe, but great care is required to re-attach them in the same connectors to prevent potential damage from applying an EDID incompatible with another monitor.

Firstly, create the required folder:

```
# mkdir /usr/lib/firmware/edid
```

Now, add your modified EDID inside it. Here we will use `vrr.bin` as the filename, but it can be anything:

```
# cp modified_edid.bin /usr/lib/firmware/edid/vrr.bin
```

Then, add the file to the initramfs:

`/etc/mkinitcpio.conf`
```
…
FILES=(/usr/lib/firmware/edid/vrr.bin)
…
```

Finally, add the command line parameter using your [boot loader](Arch_boot_process.md#boot-loader) configuration. The required parameter is `drm.edid_firmware=<connector>:<path>`. As example, to override the EDID for port DP-2, using the file located at `/usr/lib/firmware/edid/vrr.bin` the following needs to be added:

```
drm.edid_firmware=DP-2:edid/vrr.bin
```

[Regenerate the initramfs](Mkinitcpio.md#image-creation-and-activation) and reboot. You should be able to use the extended VRR range now.

## Tips and tricks

You may follow one of the guides of people changing the freesync range on Windows: [\[15\]](https://www.reddit.com/r/Amd/comments/5iux1q/updated_tutorial_on_increasing_and_decreasing/)[\[16\]](https://wccftech.com/amd-freesync-hack-expands-refresh-rate-range/)

Process of overclocking on Linux (works only on NVidia GPUs): [\[17\]](https://forum.level1techs.com/t/overclock-your-monitor-with-nvidia-windows-and-linux/109323)

### Remove applications from blacklist

Mesa has a list of blacklisted applications to avoid unexpected behavior, you can edit this blacklist here:

```
/usr/share/drirc.d/00-mesa-defaults.conf
```

## Troubleshooting

### Monitor occasionally drops signal with FreeSync enabled

This is most likely due to firmware issues or driver issues causing the refresh rate to fall below the minimum safety margin[\[18\]](https://forums.blurbusters.com/viewtopic.php?f=7&t=9249). You can mitigate it by raising the minimum vertical refresh range.

#### Using wxedid

See [#Editing the EDID File](Variable_refresh_rate.md#editing-the-edid-file) or refer to [this tutorial](https://forum.level1techs.com/t/how-to-fix-freesync-lfc-screen-blanking-issues-using-wxedid-linux-ubuntu/177867).

#### NVIDIA

Alternatively, you can edit the VertRefresh property in your [Xorg configuration file](Xorg.md#configuration) (the following example was generated by [nvidia-settings](https://archlinux.org/packages/?name=nvidia-settings)):

`/etc/xorg.conf.d/20-nvidia.conf`
```
Section "Monitor"
   # HorizSync source: edid, VertRefresh source: edid
   Identifier     "Monitor0"
   VendorName     "Monitor Vendor"
   ModelName      "Monitor Model"
   HorizSync       223.0 - 223.0
   VertRefresh     48.0 - 144.0
   Option         "DPMS"
EndSection
```

### Monitor does not show up as VRR capable in Wayland, despite supporting it

For some devices (such as laptop displays), GNOME/Plasma may not recognize VRR capability under Wayland, despite the display supporting it (and advertising support via [EDID](https://en.wikipedia.org/wiki/Extended_Display_Identification_Data).

This may be caused by your greeter (such as [GDM](GDM.md)/[SDDM](SDDM.md)) running on X11, while your desktop session is running on Wayland. To fix this, configure your greeter to use Wayland instead (see: [SDDM#Wayland](SDDM.md#wayland)).

## Known issues

- [Wayland](Wayland.md) is supported as of KDE Plasma 5.22 (any compatible GPU) and Sway (no Nvidia) [\[19\]](https://invent.kde.org/plasma/kwin/-/merge_requests/718) [\[20\]](https://gitlab.freedesktop.org/wayland/wayland/issues/84). GNOME Wayland is supported starting with version 46 as an experimental feature.
- If you want to use G-SYNC and possibly Freesync on X11, only the G-SYNC/Freesync monitor must be connected.
  - On X11, multiple monitors in a single X display will break G-SYNC/Freesync, however, this problem does not exist on Wayland.
  - A secondary monitor set as copy/duplicate of the primary monitor does not break G-SYNC/Freesync on the primary monitor.
  - If on X11, if you want to use multiple monitors and still use G-SYNC/Freesync, you can create a new X display which only covers the G-SYNC/Freesync monitor and run games there.
- Compositors will most likely need to be disabled before the OpenGl/Vulkan program is started (disabling compositors is not relevant or necessary on Wayland [\[21\]](https://mastransky.wordpress.com/2021/01/10/firefox-were-finally-getting-hw-acceleration-on-linux/#comment-15517)).
- On X11, Mesa [blacklists](Variable_refresh_rate.md#remove-applications-from-blacklist) many applications including video players.
- Although tearing is much less noticeable at higher refresh rates, FreeSync monitors often have a limited range for their VRR of 90Hz, which can be much lower than their max refresh rate. See [Change VRR Range of a FreeSync Monitor](Variable_refresh_rate.md#change-vrr-range-of-a-freesync-monitor).
