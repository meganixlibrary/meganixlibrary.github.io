---
title: "ICC profiles"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/ICC_profiles"
license: "GFDL-1.3-or-later"
categories: ["Multimedia"]
revision: 888939
updated: "2026-10-28"
---

# ICC profiles

As it pertains to general desktop use, an [ICC profile](https://en.wikipedia.org/wiki/ICC_profile) is a binary file which contains precise data regarding the color attributes of an input, or output device. Single, or multiple profiles can be applied across a system and its devices to produce consistent and repeatable results for graphic and document editing and publishing. ICC profiles are typically calibrated with a [(tristimulus) colorimeter](https://en.wikipedia.org/wiki/Tristimulus_colorimeter), or a spectrophotometer when absolute color accuracy is required.

> **Tip:** This article begins quite technical. If clarification is needed, see an introductory article about [Color Management (On Linux)](https://web.archive.org/web/20221226110150/https://encrypted.pcode.nl/blog/index.html%3Fp=853.html).

## Utilities

- **ArgyllCMS** — ICC compatible color management system. It supports accurate ICC profile creation for scanners, cameras and film recorders, and calibration and profiling of displays and RGB & CMYK printers.
  <https://argyllcms.com/> || [argyllcms](https://archlinux.org/packages/?name=argyllcms)

- **ColorHug** — **Note: The ColorHug device has been discontinued and all related repositories have been archived.** The Hughski ColorHug Colorimeter is a low cost open-source hardware sensor used to calibrate screens. This package includes the client tools which allows the user to upgrade the firmware on the sensor or to query the sensor from command line scripts.
  <https://github.com/hughski/colorhug-client> || [colorhug-client](https://aur.archlinux.org/packages/colorhug-client/) (AUR)

- **dcamprof** — A digital camera profiling tool.
  <https://torger.se/anders/dcamprof.html> || [dcamprof](https://aur.archlinux.org/packages/dcamprof/) (AUR)

- **DisplayCAL** — Display calibration and profiling solution with a focus on accuracy and versatility. At its core it relies on ArgyllCMS color management system, to take measurements, create calibrations and profiles, and for a variety of other advanced color related tasks.
  <https://displaycal.net/> || [displaycal](https://archlinux.org/packages/?name=displaycal)

- **GNOME Color Manager** — Set of graphical utilities for color management to be used in the GNOME desktop.
  <https://gitlab.gnome.org/GNOME/gnome-color-manager> || [gnome-color-manager](https://archlinux.org/packages/?name=gnome-color-manager)

- **xcalib** — Lightweight monitor calibration loader which can load an ICC monitor profile to be shared across desktop applications.
  <https://github.com/OpenICC/xcalib> || [xcalib](https://archlinux.org/packages/?name=xcalib)

## Profile generation

Color management is a workflow of hardware calibration, software profiling and embedding the profile into the picture or video. It is all based on using an [ICC profile](https://en.wikipedia.org/wiki/ICC_profile).

### Colorimeter or spectrometer

It is highly recommended to use a colorimeter or spectrometer device for hardware-assisted display, printer and scanner calibration. For home use there are several affordable colorimeters available. Some are well- or even better-supported under Linux than on other operating systems. Frequently recommended devices are [X-Rite ColorMunki Display](https://www.xrite.com/colormunki-display) and [DataColor Spyder5 Express](https://spyder.datacolor.com/portfolio-view/spyder5express/). You can find more Linux-supported devices listed in the [AgyllCMS documentation](https://www.argyllcms.com/doc/instruments.html).

### Argyll CMS

The [Argyll Color Management System](https://www.argyllcms.com/) is a complete suite of command-line profile creation and loading tools listed under [argyllcms](https://archlinux.org/packages/?name=argyllcms).

Review the official [Argyll CMS documentation](https://www.argyllcms.com/doc/ArgyllDoc.html) for details on how to profile selected devices.

### Monitor calibration and profiling with additional calibration hardware

There is a GUI frontend for ArgyllCMS called [DisplayCal](https://displaycal.net), available as [displaycal](https://archlinux.org/packages/?name=displaycal). In most common cases you will want to use its default settings. It is a common way to calibrate to a daylight color of 6500K and gamma 2,2. Read the DispalGui documentation for more. Many tutorials are available on the net.

### Scanner calibration

Follow the scanner part of the [scanner calibration](https://blog.simon-dreher.de/color-management.html) tutorial. Sometimes the vendor drivers for Windows includes the ICC profiles: extract the vendor setup.exe and the maybe contained CAB files and search for .ICC files. The `file` util may help you to verify the content, e.g. "...Microsoft color profile 2.0, type Lino, RGB/Lab-scnr device...".

### Printer calibration

See [cups-calibrate(8)](https://man.archlinux.org/man/cups-calibrate.8).

### File transfer

Profile generation on a Windows or macOS system is one of the easiest and most widely recommended methods to obtain a ICC monitor profile. Since ICC color profiles are written to an open specification, they are compatible across operating systems. Transferring profiles from one OS to another can be used as a workaround for the lack of support for certain spectrophotometers or colorimeters under Linux: one can simply produce a profile on a different OS and then use it in a Linux workflow. Note that the system on which the profile is generated must host the exact same video card and monitor for which the profile is to be used. Once generation of an ICC profile, or a series of profiles is complete on a Windows system, copy the file(s) from the default path:

```
C:\WINDOWS\System32\spool\drivers\color
```

macOS generally stores ICC profiles in:

- `/Library/ColorSync/Profiles/Displays/`
- `/System/Library/ColorSync/Profiles/Displays/`
- `/Users/USER_NAME/Library/ColorSync/Profile`

Once the appropriate `.icc/.icm` files have been copied, install the device profiles to your desired system. Common installation device profiles directories on Linux include:

- `/usr/share/color/icc`
- `/usr/local/share/color/icc`
- `/home/USER_NAME/.color/icc`

> **Note:** Ensure that the calibrated contrast, brightness and RGB settings of the monitor do not change between the time of calibration and the loading of the ICC profile. Use this method only if you are absolutely certain that neither Linux nor the other OS does anything behind your back (in video drivers or vendor utilities) that alters the signal actually sent to the display, or the way the display interprets the signal. Watch out for "Broadcast RGB" or similar settings. One concrete example where profiling in Windows and Linux yields [significantly different results](https://bugzilla.kernel.org/show_bug.cgi?id=70721) is the Lenovo Ideapad Yoga 2 Pro laptop, because these OSes program the flat panel controller in very different ways.

### Gnome Color Manager

On Gnome, an ICC profile can easily be created by using [gnome-color-manager](https://archlinux.org/packages/?name=gnome-color-manager). Under Gnome, this is accessible via the Control Center and is pretty straightforward to use. You will need a colorimeter device to use this feature.

### ThinkPads

See [color profiles](https://www.thinkwiki.org/wiki/Colour_profile) for IBM/Lenovo [ThinkPad](https://en.wikipedia.org/wiki/ThinkPad) notebook [monitor profile](https://web.archive.org/web/20090130120007/http://www-307.ibm.com/pc/support/site.wss/migr-62923.html) ([generic](https://web.archive.org/web/20081219095340/http://www-307.ibm.com/pc/support/site.wss/migr-44320.html)) support.

The ThinkWiki instructions can be used to extract other ThinkPad driver executables from Lenovo, such as the [Monitor INF File for Windows 11 for X1 Carbon Gen 10, X1 Yoga Gen 7, Z13, Z16](https://support.lenovo.com/us/en/downloads/ds555243).

## Loading ICC profiles

> **This article or section is out of date.** **Reason:** *colord-kde* was dropped from the repositories as it seems to not be needed now that KDE is Wayland-only. We should probably add a section about KDE's support of ICC profiles since it does not seem to depend on *colord*. (Discuss in [Talk:ICC profiles](https://wiki.archlinux.org/title/Talk:ICC_profiles))

> **Note:** NVIDIA's proprietary driver is not compatible with [colord](https://archlinux.org/packages/?name=colord) profile management. You will get inconsistent results when working with color managed applications. Either use [Nouveau](Nouveau.md) or [mask](Help/Reading.md#control-of-systemd-units) `colord.service` and load ICC profiles manually with `dispwin`.

ICC profiles are loaded either by the session daemon or by a dedicated ICC loader. Both Gnome and KDE have daemons capable of loading ICC profiles from [colord](https://archlinux.org/packages/?name=colord). If you use colord in combination with either [gnome-settings-daemon](https://archlinux.org/packages/?name=gnome-settings-daemon) or [colord-kde](https://archlinux.org/packages/?name=colord-kde) \[[broken link](https://wiki.archlinux.org/title/Help:Procedures#Fix_broken_package_links): package not found\], the profile will be loaded automatically. If you are not using either Gnome or KDE, you may install an independent daemon, [xiccd](https://github.com/agalakhov/xiccd), which does the same but does not depend on your desktop environment. Do not start two ICC-capable daemons (e.g. gnome-settings-daemon and [xiccd](https://archlinux.org/packages/?name=xiccd)) at the same time.

If you are not using any ICC-capable session daemon, make sure you use only one ICC loader - either xcalib, dispwin, dispcalGUI-apply-profiles or others. Otherwise, you can easily end up with an uncontrolled environment. (The most recently run loader sets the calibration, and the earlier loaded calibration is overwritten.)

Before using a particular ICC loader, you should understand that some tools set only the calibration curves (e.g. xcalib), some tools set only the display profile to X.org \_ICC_PROFILE atom (e.g. xicc), and other tools do both tasks at once (e.g. dispwin, dispcalGUI-apply-profiles).

> **Note:** Running *nvidia-settings* or using the `-load-config-only` argument will override the ICC file when using the `.xinitrc` examples.

### xiccd

[xiccd](https://archlinux.org/packages/?name=xiccd) is a simple bridge between colord and X. It allows non-GNOME and non-KDE desktop environment to load and apply icc profiles.

Make sure [colord](https://archlinux.org/packages/?name=colord) is installed, then install [xiccd](https://archlinux.org/packages/?name=xiccd).

Copy your icc profiles to the profile directory.

```
# cp icc_profile /usr/share/color/icc/colord/
```

[Start](Help/Reading.md#control-of-systemd-units) `colord.service`.

If `colord` was already running, you need to [restart](Help/Reading.md#control-of-systemd-units) `colord.service`, otherwise new profiles will not show up.

Execute `xiccd` in a terminal as a backend and ignore any verbose messages. Keep `xiccd` running during the next steps.

```
$ xiccd
```

This will enumerate displays and register them for colormgr(colord).

Open another terminal and execute `colormgr`. Note the `Device ID` of your screen.

```
$ colormgr get-devices
```

Note the `Profile ID` which you added earlier and want to use.

```
$ colormgr get-profiles
```

Add your profile to the display device.

```
# colormgr device-add-profile device_id profile_id
```

Make the profile as the default to the display device.

```
# colormgr device-make-profile-default device_id profile_id
```

Double-check that [xiccd](https://archlinux.org/packages/?name=xiccd) installed `/etc/xdg/autostart/xiccd.desktop` so that it [autostarts](Autostarting.md) at system startup.

```
# cat /etc/xdg/autostart/xiccd.desktop
```

Close all terminals, and reboot the system to check whether the icc profile is being applied. If `colord` was already running, you need to [restart](Help/Reading.md#control-of-systemd-units) `colord.service`.

### xcalib

[xcalib](https://xcalib.sourceforge.net/) is a lightweight monitor calibration loader which can load an ICC monitor profile to be shared across desktop applications. [Install](Help/Reading.md#installation-of-packages) the package [xcalib](https://archlinux.org/packages/?name=xcalib).

To load profile `P221W-sRGB.icc` in `/usr/share/color/icc`:

```
$ xcalib -d :0 /usr/share/color/icc/P221W-sRGB.icc
```

This can be [autostarted](Autostarting.md) at the start of the Xorg server, the desktop environment or the window manager.

### dispwin

[dispwin](https://www.argyllcms.com/doc/dispwin.html) is a part of [argyllcms](https://archlinux.org/packages/?name=argyllcms).

To load the profile `906w-6500K.icc` in `/home/archie/.color/icc`:

```
$ dispwin -d0 /home/archie/.color/icc/906w-6500K.icc
```

This can be [autostarted](Autostarting.md) at the start of the Xorg server, the desktop environment or the window manager.

### Wayland

Wayland supports color management through color profiles, but the user interface for managing these profiles is currently not implemented properly. However, you can manually add a color profile through the following steps:

Firstly, copy your *.icc* color profile file to the `/usr/share/color/icc/colord/` directory.

Run `colormgr get-profiles` to obtain the available color profiles, and `colormgr get-devices` to obtain the IDs of the attached devices.

To assign a color profile to a device, use the command `colormgr device-add-profile Device_ID Profile_ID`. The device ID is obtained from the output of `colormgr get-devices` and the profile ID from `colormgr get-profiles`.

For example, if your device ID is "DP-3" and the profile ID is "icc-5fb87663ba378cadf463ba64d92dced3", the command would look like:

```
$ colormgr device-add-profile DP-3 icc-5fb87663ba378cadf463ba64d92dced3
```

With these steps, you can manually manage your color profiles in Wayland until the user interface is fully implemented. Once the ICC profile is added with this method, it will show up and work as expected in system settings like *Color Manager* in the KDE Plasma settings.

## Applications that support ICC profiles

- [Xsane](https://fossies.org/linux/xsane/doc/sane-xsane-color-management-doc.html) can use ICC profiles for color-corrected scanning.
- [CUPS](CUPS.md) can use ICC profiles for color-corrected printing using [Colord](https://www.freedesktop.org/software/colord/faq.html#cups), but the actual implementation and usability is [unclear](https://lists.cups.org/pipermail/cups/2016-December/056399.html) \[[dead link](https://en.wikipedia.org/wiki/Wikipedia:Link_rot) 2025-08-15—HTTP 403\].
- [GIMP](GIMP.md) can use ICC profiles for display of the image being edited. The use of the installed ICC profile has to be explicitly enabled in the settings dialog: *Image > Color Management > Assign Color Profile*. Do not forget to include the profile when saving/exporting the image.
- [mpv](Mpv.md) can take an ICC profile into account when playing a video. The command line argument is: `--icc-profile=/path/to/profile.icc` or `--icc-profile-auto`. Only `--vo=gpu` and `--vo=gpu-next` do color management; compatibility/fallback VO drivers will silently ignore the ICC profile options.
- [Firefox](Firefox.md), by default, uses the system-wide ICC profile only when displaying images that are already tagged with an ICC profile. To assume that untagged images use sRGB and apply color correction also to them, set the `gfx.color_management.mode` preference to 1. Firefox can also use an ICC profile using the configuration option `gfx.color_management.display_profile`.
- Both Eye of Gnome ([eog](https://archlinux.org/packages/?name=eog)) and Eye of MATE ([eom](https://archlinux.org/packages/?name=eom)) automatically use the system-installed ICC profile.
- scanimage from [sane](https://archlinux.org/packages/?name=sane) package can include an ICC profile into a TIFF file with the `--icc-profile=profile` option

## See also

- [Wikipedia:Linux color management](https://en.wikipedia.org/wiki/Linux_color_management)
- [Argyll Color Management System](https://www.argyllcms.com/) - Official Site
- [DisplayCal: Basic concept of display calibration and profiling](https://displaycal.net/#concept)
- [Display color profiling on Linux (XFCE)](https://web.archive.org/web/20221226110136/https://encrypted.pcode.nl/blog/2013/11/24/display-color-profiling-on-linux/)
- [Monitor Hardware Calibration](https://linuxtidbits.wordpress.com/2013/04/20/handling-display-calibration/)
