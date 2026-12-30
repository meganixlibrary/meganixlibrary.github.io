---
title: "Chromium"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Chromium"
license: "GFDL-1.3-or-later"
aliases: ["Chrome", "Google Chrome"]
categories: ["Web browser", "Google"]
revision: 888058
updated: "2026-10-16"
---

# Chromium

**Related articles**

- [Browser extensions](Browser_extensions.md)
- [Vivaldi](Vivaldi.md)

[Chromium](https://en.wikipedia.org/wiki/Chromium_%28web_browser%29) is an open-source graphical web browser based on the [Blink](https://en.wikipedia.org/wiki/Blink_%28web_engine%29) rendering engine. It is the basis for the proprietary Google Chrome browser.

See an explanation about the [differences between Chromium and Google Chrome](https://chromium.googlesource.com/chromium/src/+/master/docs/chromium_browser_vs_google_chrome.md).

> **Note:** The Arch Linux build of Chromium includes proprietary codecs and the Widevine digital rights management (DRM) plug-in; relevant [codec packages](Codecs_and_containers.md) need to be installed separately for playback.

> **Tip:** On [chromium](https://archlinux.org/packages/?name=chromium), Chrome Sync can be temporarily restored by [using Chrome's OAuth2 credentials](https://gist.github.com/foutrelis/14e339596b89813aa9c37fd1b4e5d9d5) or [getting your own](https://www.chromium.org/developers/how-tos/api-keys), but pay attention to the disclaimers and do not consider this to be a long-term solution.
>
> Consider switching to [xBrowserSync](https://www.xbrowsersync.org/) for bookmark synchronization as a long-term solution.

See [List of applications/Internet#Blink-based](List_of_applications/Internet/web-browsers.md#blink-based) for other browsers based on Chromium.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [chromium](https://archlinux.org/packages/?name=chromium) package, which tracks the [google-chrome](https://aur.archlinux.org/packages/google-chrome/) (AUR) releases.

> **Note:** From the [Chromium privacy page](https://www.chromium.org/Home/chromium-privacy): "Features that communicate with Google made available through the compilation of code in Chromium are subject to the [Google Privacy Policy](https://www.google.com/policies/privacy/)." For those who want to avoid all integration with Google services, there are some [privacy-focused spin-offs](List_of_applications/Internet/web-browsers.md#privacy-focused-chromium-spin-offs).

## Configuration

> **This article or section is a candidate for merging with [#Tips and tricks](Chromium.md#tips-and-tricks).** **Notes:** Most of the content in this section should be split between [#Tips and tricks](Chromium.md#tips-and-tricks) and maybe [#Troubleshooting](Chromium.md#troubleshooting) for the applicable sections. (Discuss in [Talk:Chromium](https://wiki.archlinux.org/title/Talk:Chromium))

### Default applications

To set Chromium as the default browser and to change which applications Chromium launches when opening downloaded files, see [default applications](Default_applications.md).

### Certificates

Chromium uses [Network Security Services](Network_Security_Services.md) for certificate management. Certificates can be managed in `chrome://certificate-manager`.

The "Local certificates" tab manages server certificates. Certificates added in the "Custom" section are per-profile, and stored in the `ServerCertificate` SQLite database in the profile directory. Certificates in the "Linux" section are read from the NSS Shared DB at `~/.pki/nssdb`, and cannot be modified in this UI. To add to NSS Shared DB, use another tool such as *certutil*. See [#SSL certificates](Chromium.md#ssl-certificates) for usage examples.

The "Your certificates" tab manages client certificates. Certificates added here are stored in the NSS Shared DB.

### Making flags persistent

> **Note:** The `chromium-flags.conf` file and the accompanying custom launcher script are specific to the various Chromium packages. For Google Chrome, use `chrome-flags.conf` (or `chrome-channel-flags.conf` for the Dev and Beta channels) instead.

You can put your flags in a `chromium-flags.conf` file under `$HOME/.config/` (or under `$XDG_CONFIG_HOME` if you have configured that environment variable) or `/etc/` for global.

No special syntax is used; flags are defined as if they were written in a terminal.

- The arguments are split on whitespace and shell quoting rules apply, but no further parsing is performed.
- In case of improper quoting anywhere in the file, a fatal error is raised.
- Flags can be placed in separate lines for readability, but this is not required.
- Lines starting with a hash symbol (#) are skipped. (This is only supported by the Chromium launcher script and will not work when using Google Chrome.)

Below is an example `chromium-flags.conf` file that defines the flags `--start-maximized --incognito`:

`~/.config/chromium-flags.conf`
```
# This line will be ignored.
--start-maximized
--incognito
```

### Force GPU acceleration

Since at least Chromium 110, GPU acceleration is enabled by default for most systems. You may have to [append](Help/Reading.md#append-add-create-edit) the following flags to [persistent configuration](Chromium.md#making-flags-persistent) if your system configuration is matched by the [block list](https://chromium.googlesource.com/chromium/src/gpu/+/master/config/software_rendering_list.json):

> **Warning:** Disabling the rendering blocklist may cause unstable behavior, including crashes of the host. See the bug reports in `chrome://gpu` for details.

`~/.config/chromium-flags.conf`
```
--ignore-gpu-blocklist
--enable-zero-copy
```

### Hardware video acceleration

> **Note:**
> - There is no official support from Chromium or Arch Linux for this feature [\[1\]](https://chromium.googlesource.com/chromium/src/+/master/docs/gpu/vaapi.md#vaapi-on-linux). However, [chromium](https://archlinux.org/packages/?name=chromium) from official repositories is compiled with VA-API support and you may ask for help in [the dedicated forum thread](https://bbs.archlinux.org/viewtopic.php?id=244031).
> - Since Chromium version 122, an extra [VA-API](Hardware_video_acceleration.md) package is no longer needed. VA-API works when using the native Wayland backend with the [chromium](https://archlinux.org/packages/?name=chromium) package from official repositories.
> - Chromium 116 dropped support for Intel iGPUs using [libva-intel-driver](https://archlinux.org/packages/?name=libva-intel-driver). To have working h264 acceleration, [libva-intel-driver-irql](https://aur.archlinux.org/packages/libva-intel-driver-irql/) (AUR) is required.
> - When trying to find the correct combination of flags in `chromium-flags.conf`, note that this file should contain at most one line starting with `--enable-features` and `--disable-features`. Multiple features must be concatenated with commas.

If you have confirmed working VA-API support by checking the output of `vainfo` (see [Hardware video acceleration#Verifying VA-API](Hardware_video_acceleration.md#verifying-va-api)), since Chromium 143 hardware acceleration via VA-API should work out of box. On older Chromium versions you might first try the following flag alone:

`~/.config/chromium-flags.conf`
```
--enable-features=AcceleratedVideoDecodeLinuxGL
```

> **Note:**
> - When using EGL/Wayland and Chromium versions prior to 143, using `--enable-features=AcceleratedVideoDecodeLinuxGL,AcceleratedVideoDecodeLinuxZeroCopyGL` instead of the above flag may improve performance.
> - Chromium versions prior to 131 should use `--enable-features=VaapiVideoDecodeLinuxGL` instead.

Otherwise, continue reading.

To enable accelerated **en**coding in Chromium:

- Append the `AcceleratedVideoEncoder` feature, e.g. `--enable-features=AcceleratedVideoDecodeLinuxGL,AcceleratedVideoEncoder`. See [\[2\]](https://github.com/chromium/chromium/blob/main/docs/gpu/vaapi.md#vaapi-on-linux) and [\[3\]](https://issues.chromium.org/issues/40225939#comment54) for details.

To enable VA-API support:

- Install the correct VA-API driver for your video card and verify VA-API has been enabled and working correctly, see [Hardware video acceleration](Hardware_video_acceleration.md). For proprietary NVIDIA support, you must install [libva-nvidia-driver](https://archlinux.org/packages/?name=libva-nvidia-driver) and append the `VaapiOnNvidiaGPUs` feature in addition to the features above.
- Set the option `--enable-features=VaapiVideoDecoder`. This is enough when using ANGLE GL renderer and [libva-intel-driver](https://archlinux.org/packages/?name=libva-intel-driver).
- When using ANGLE, Chromium forces the older i965 driver and fails when [intel-media-driver](https://archlinux.org/packages/?name=intel-media-driver) is used. As a workaround, [configure VA-API manually](Hardware_video_acceleration.md#configuring-va-api). See [\[4\]](https://github.com/intel/media-driver/issues/818) for details.
- To use the system GL renderer on Xorg or Wayland, use `--use-gl=egl`. Setting this option might no longer be needed when using Chrome 112 and may break GPU acceleration when using AMD GPUs.
- If VA-API still does not work, try the `--enable-features=VaapiIgnoreDriverChecks` or`--disable-features=UseChromeOSDirectVideoDecoder` flag
- If VA-API still does not work on X11 and old GPUs, set the `LIBVA_DRI3_DISABLE=1` [environment variable](Environment_variables.md) [\[5\]](https://www.phoronix.com/news/VA-API-libva-2.18).

#### Vulkan

When using Vulkan, the following flags are required and might also be sufficient on Chromium 126 and Mesa 24.1:

`~/.config/chromium-flags.conf`
```
--enable-features=VaapiVideoDecoder,VaapiIgnoreDriverChecks,Vulkan,DefaultANGLEVulkan,VulkanFromANGLE
```

without any of the additional flags mentioned above.

#### Tips and tricks

> **This article or section is out of date.**
>
> **Reason:**
> - Chromium uses VaapiVideoDecoder for AV1 on Wayland + RADV
> - Chromium uses VaapiVideoDecoder for videos of any size on Wayland + RADV
>
> (Discuss in [Talk:Chromium](https://wiki.archlinux.org/title/Talk:Chromium))

To check if it is working play a video which is using a codec supported by your VA-API driver (*vainfo* tells you which codecs are supported, but Chromium will only support VP9 and h264):

- Open the DevTools by pressing `Ctrl+Shift+I` or on the *Inspect* button of the context (right-click) menu
- Add the Media inspection tab: *Hamburger menu > More tools > Media*
- In the newly opened Media tab, look at the hardware decoder state of the video decoder

Test on a large enough video. Starting with version 86, Chromium on desktop [will only accelerate videos larger than 720p](https://issues.chromium.org/issues/40503293).

To reduce CPU usage while watching YouTube where VP8/VP9 hardware decoding is not available use the [h264ify](https://chrome.google.com/webstore/detail/h264ify/aleakchihdccplidncghkekgioiakgal), [enhanced-h264ify](https://chrome.google.com/webstore/detail/enhanced-h264ify/omkfmpieigblcllmkgbflkikinpkodlk) or [Not yet, AV1](https://chrome.google.com/webstore/detail/not-yet-av1/dcmllfkiihingappljlkffafnlhdpbai)[\[6\]](https://bbs.archlinux.org/viewtopic.php?pid=2039884#p2039884) extension.

On some systems (especially on Xwayland) you might need to [#Force GPU acceleration](Chromium.md#force-gpu-acceleration). Only `--ignore-gpu-blocklist` is enough for our purposes.

> **This article or section needs expansion.** **Reason:** Provide a link to some bug report. (Discuss in [Talk:Chromium](https://wiki.archlinux.org/title/Talk:Chromium))

You might need to disable the Skia renderer, as it is currently not compatible with video decode acceleration: `--disable-features=UseSkiaRenderer`

### KDE integration

For integration into [Plasma](KDE/installation.md#plasma), you can:

- install [plasma-browser-integration](https://archlinux.org/packages/?name=plasma-browser-integration) on your system, and [Plasma Integration](https://chromewebstore.google.com/detail/plasma-integration/cimiefiiaegbelhefglklhhakcgmhkai) in your browser (see [KDE Plasma Browser Integration](https://community.kde.org/Plasma/Browser_Integration) for more details)
- install [kdialog](https://archlinux.org/packages/?name=kdialog) to allow Chromium to use native KDE open/save dialogs
- [configure Chromium to use KWallet](KDE_Wallet.md#kde-wallet-for-chromium-and-vscode)

### PDF viewer plugin

Chromium and Google Chrome are bundled with the *Chromium PDF Viewer* plugin. If you do not want to use this plugin, check *Download PDFs* in `chrome://settings/content/pdfDocuments`.

### Running on Xwayland

If you are using NVIDIA's proprietary driver, running Chromium on Xwayland may cause the GPU process to occasionally crash. To prevent the GPU process from crashing, add the following flags:

```
--use-angle=vulkan --use-cmd-decoder=passthrough
```

> **Note:** This does not prevent all Xwayland-related crashes.

### Native Wayland support

Chromium 140 supports [Wayland](Wayland.md) by default. For old versions, you can use

```
--ozone-platform-hint=auto
```

or

```
--ozone-platform=wayland
```

See [#Making flags persistent](Chromium.md#making-flags-persistent) for a permanent configuration. The flag is also available via [browser flags menu](Chromium.md#chrome-urls).

This will select wayland Ozone backend when in wayland session, so you can use a single desktop entry if you switch between X11 and Wayland often.

> **Note:** When changing the "ozone-platform-hint" in browser flags menu, the browser will provide you a relaunch button. Do not use it, because the browser will still be relaunched in a platform it was before changing the flag. You need to close the browser, then open it.

Additionally, if you are having [trouble with input methods](https://issues.chromium.org/issues/40259478) you may also want to force newer GTK:

```
--gtk-version=4
```

If a `AltGr`/`Compose` key stops working, adding this workaround might fix it:

```
--disable-gtk-ime
```

If you are using Fcitx5 and not work properly when using the above flags, try using the `--enable-wayland-ime` flag instead of `--gtk-version=4`. [\[7\]](https://fcitx-im.org/wiki/Using_Fcitx_5_on_Wayland#Chromium_.2F_Electron)

```
--enable-wayland-ime --wayland-text-input-version=3
```

> **Note:** Enabling the `--enable-wayland-ime` flag works if the `text_input_v1` protocol is implemented by default. Known compositors that implement this protocol are: Weston, KWin, Hyprland.

#### Touchpad gestures for navigation

As of Chromium v148.0.7753.0, two-finger swiping to go through the history is enabled by default. For prior versions, use the following flags:

```
--ozone-platform-hint=auto --enable-features=TouchpadOverscrollHistoryNavigation
```

#### Force device scale factor

> **This article or section is a candidate for merging with [HiDPI#Chromium / Google Chrome](HiDPI.md#chromium--google-chrome).** **Notes:** Same topic. (Discuss in [Talk:Chromium](https://wiki.archlinux.org/title/Talk:Chromium))

To force a scale factor on native Wayland, use the following flags [\[8\]](https://chromium.googlesource.com/chromium/src/+/756e64489c84c22998470beddb1facab5e78e1fa):

```
--force-device-scale-factor=1.33 --gtk-version=4 --enable-features=WaylandPerSurfaceScale,WaylandUiScale
```

## Tips and tricks

The following tips and tricks should work for both Chromium and Chrome unless explicitly stated.

### Browsing experience

#### chrome:// URLs

A number of tweaks can be accessed via Chrome URLs. See **chrome://chrome-urls** for a complete list.

- **chrome://flags** - access experimental features such as WebGL and rendering webpages with GPU, etc.
- **chrome://extensions** - view, enable and disable the currently used Chromium extensions.
- **chrome://gpu** - status of different GPU options.
- **chrome://sandbox** - indicate sandbox status.
- **chrome://version** - display version and switches used to invoke the active `/usr/bin/chromium`.

An automatically updated, complete listing of Chromium switches (command line parameters) is available at <https://peter.sh/experiments/chromium-command-line-switches/>.

#### Chromium task manager

Shift+ESC can be used to bring up the browser task manager wherein memory, CPU, and network usage can be viewed.

#### Chromium overrides/overwrites Preferences file

If you enabled syncing with a Google Account, then Chromium will override any direct edits to the Preferences file found under `~/.config/chromium/Default/Preferences`. To work around this, start Chromium with the `--disable-sync-preferences` switch:

```
$ chromium --disable-sync-preferences
```

If Chromium is started in the background when you login in to your desktop environment, make sure the command your desktop environment uses is:

```
$ chromium --disable-sync-preferences --no-startup-window
```

#### Search engines

Make sites like [wiki.archlinux.org](https://wiki.archlinux.org) and [wikipedia.org](https://en.wikipedia.org) easily searchable by first executing a search on those pages, then going to *Settings > Search* and click the *Manage search engines..* button. From there, "Edit" the Wikipedia entry and change its keyword to **w** (or some other shortcut you prefer). Now searching Wikipedia for "Arch Linux" from the address bar is done simply by entering "**w arch linux**".

> **Note:** Google search is used automatically when typing something into the URL bar. A hard-coded keyword trigger is also available using the **?** prefix.

#### Tmpfs

##### Cache in tmpfs

> **Note:** Chromium stores its cache separate from its browser profile directory.

To limit Chromium from writing its cache to a physical disk, one can define an alternative location via the `--disk-cache-dir` flag:

```
$ chromium --disk-cache-dir="$XDG_RUNTIME_DIR/chromium-cache"
```

Cache should be considered temporary and will **not** be saved after a reboot or hard lock. Another option is to setup the space in `/etc/fstab`:

`/etc/fstab`
```
tmpfs	/home/username/.cache/chromium	tmpfs	noatime,nodev,nosuid,size=400M	0	0
```

Alternatively create a symbolic link to `/tmp`. Make sure to delete Chromium's cache folder before you run the command:

```
$ ln -s /tmp /home/username/.cache/chromium
```

##### Profile in tmpfs

Relocate the browser profile to a [tmpfs](Tmpfs.md) filesystem, including `/tmp`, or `/dev/shm` for improvements in application response as the entire profile is now stored in RAM.

Use an active profile management tool such as [profile-sync-daemon](https://archlinux.org/packages/?name=profile-sync-daemon) for maximal reliability and ease of use. It symlinks or bind mounts and syncs the browser profile directories to RAM. For more, see [Profile-sync-daemon](Profile-sync-daemon.md).

#### Launch a new browser instance

When you launch the browser, it first checks if another instance using the same data directory is already running. If there is one, the new window is associated with the old instance. If you want to launch an independent instance of the browser, you must specify separate directory using the `--user-data-dir` parameter:

```
$ chromium --user-data-dir=/path/to/some/directory
```

> **Note:** The default location of the user data is `~/.config/chromium/`.

#### Directly open \*.torrent files and magnet links with a torrent client

By default, Chromium downloads `*.torrent` files directly and you need to click the notification from the bottom-left corner of the screen in order for the file to be opened with your default torrent client. This can be avoided with the following method:

- Download a `*.torrent` file.
- Right-click the notification displayed at the bottom-left corner of the screen.
- Check the "*Always Open Files of This Type*" checkbox.

See [xdg-open](Xdg-utils.md#xdg-open) to change the default assocation.

#### Touch Scrolling on touchscreen devices

You may need to specify which touch device to use. Find your touchscreen device with `xinput list` then launch Chromium with the `--touch-devices=x` parameter, where "**x**" is the id of your device.

> **Note:** If the device is designated as a slave pointer, using this may not work, use the master pointer's ID instead.

#### Reduce memory usage

By default, Chromium uses a separate OS process for each *instance* of a visited web site. [\[9\]](https://www.chromium.org/developers/design-documents/process-models#Supported_Models) However, you can specify command-line switches when starting Chromium to modify this behaviour.

For example, to share one process for all instances of a website:

```
$ chromium --process-per-site
```

To use a single process model:

```
$ chromium --single-process
```

> **Warning:** The single-process model is discouraged because it is unsafe and may contain bugs not present in other models.[\[10\]](https://www.chromium.org/developers/design-documents/process-models#TOC-Single-process)

In addition, you can suspend or store inactive Tabs with extensions such as [Tab Suspender](https://chrome.google.com/webstore/detail/tab-suspender/fiabciakcmgepblmdkmemdbbkilneeeh?hl=en) and [OneTab](https://chrome.google.com/webstore/detail/onetab/chphlpgkkbolifaimnlloiipkdnihall?hl=en).

#### User Agent

The User Agent can be arbitrarily modified at the start of Chromium's base instance via its `--user-agent="[string]"` parameter.

#### Forcing specific GPU

In multi-GPU systems, Chromium automatically detects which GPU should be used for rendering (discrete or integrated). This works 99% of the time, except when it does not - if an unavailable GPU is picked (for example, discrete graphics on VFIO GPU passthrough-enabled systems), `chrome://gpu` will complain about not being able to initialize the GPU process.

On this page below **Driver Information** there will be multiple GPUs shown (GPU0, GPU1, ...). There is no user-friendly way to switch between them. However we can read their PCI addresses then compel Chromium to select the GPU at a specific PCI address via command-line argument:

`$ ls -l /dev/dri/by-path/`
```
pci-0000:01:00.0-render -> ../../renderD128
pci-0000:03:00.0-render -> ../../renderD129
```

Then we can identify which is which:

`lspci -k | grep "01:00.0\|03:00.0"`
```
01:00.0 VGA compatible controller: Advanced Micro Devices, Inc. [AMD/ATI] Ellesmere [Radeon RX 470/480/570/570X/580/580X/590]
03:00.0 VGA compatible controller: NVIDIA Corporation GA106 [GeForce RTX 3060 Lite Hash Rate] (rev a1)
```

Then to launch Chromium:

```
$ chromium --render-node-override=/dev/dri/by-path/pci-0000:01:00.0-render
```

or

```
$ chromium --render-node-override=/dev/dri/by-path/pci-0000:03:00.0-render
```

Unfortunately the simpler `/dev/dri/renderD128` or `/dev/dri/renderD129` specifiers are unstable and subject to change based on driver/kernel module load order.

#### Import bookmarks from Firefox

To ease the transition, you can import bookmarks from [Firefox](Firefox.md) into Chromium.

Navigate Chromium to `chrome://settings/importData`

If Firefox is already installed on your computer, you can directly import bookmarks as well as many other things from Firefox.

Make sure **Mozilla Firefox** is selected. Optionally, you can uncheck some unwanted items here. Click the **Import** and then **Done**. You are done with it.

> **Note:** If you have not created any bookmarks in Chromium yet, the bookmarks will show up in your bookmarks bar. If you already have bookmarks, the bookmarks will be in a new folder labeled "Imported From Firefox"

If you import bookmarks from another PC, you have to export bookmarks from Firefox first.

`Ctrl+Shift+o` *Import and Backup > Export Bookmarks To HTML* in Firefox.

The procedure is pretty much the same. You need to go to `chrome://settings/importData`. However, this time, in the **From** drop-down menu, select **Bookmarks HTML File** and click the **Choose File** button and upload the desired bookmark file.

#### Enabling autoscroll with middle mouse button

The autoscroll is still an experimental feature [\[11\]](https://niek.github.io/chrome-features/). It is intended to be disabled by default if Chromium or Chromium-based browsers are not a development build and is running on a Linux environment. [\[12\]](https://issues.chromium.org/issues/40811836)

To enable this feature, launch your browser with the `--enable-features=MiddleClickAutoscroll` flag. In case you want to make the option persistent, see [#Making flags persistent](Chromium.md#making-flags-persistent).

> **Note:**
> - While setting `--enable-blink-features` works in the same way as only typing `--enable-features`, the browser instead may display a warning to state this is an unsupported flag, which "stability and security will suffer".
> - As an alternative you can add an extension like [WHEELY](https://chromewebstore.google.com/detail/wheely-wheel-scroll-for-l/kkmfljfnlmppiaoijkfaejgkhccokpdn) with similar behavior from Chrome Web Store.

#### U2F authentication

Install [libfido2](https://archlinux.org/packages/?name=libfido2) library. This provides the udev rules required to enable access to the [U2F](Universal_2nd_Factor.md) key as a user. U2F keys are by default only accessible by root, and without these rules Chromium will give an error.

#### Theming

You can make Chromium use your current GTK theme for browser menus and controls. Simply press *Use GTK* in `chrome://settings/appearance`.

#### Dark mode

Since Chromium 114, [XDG Desktop Portal](XDG_Desktop_Portal.md) is used to automatically determine the user's preferred appearance ([issue](https://issues.chromium.org/issues/40642550)), thereby dissociating dark mode enablement from the user's GTK theme. This preference will be applied to *prefers-color-scheme* in CSS, JavaScript, Settings and Dev-Tools.

The way to change the preferred appearance depends on your XDG Desktop Portal backend. For instance, many desktop environments have a switch in their appearance settings. Or when using e.g. [xdg-desktop-portal-gtk](https://archlinux.org/packages/?name=xdg-desktop-portal-gtk), set the preferred mode to `prefer-light`, `prefer-dark` or `default` with:

```
$ dconf write /org/gnome/desktop/interface/color-scheme \'prefer-dark\'
```

You can query the current preferred appearance using `dbus-send` in [dbus](https://archlinux.org/packages/?name=dbus) ([documentation](https://flatpak.github.io/xdg-desktop-portal/#gdbus-org.freedesktop.portal.Settings)):

```
$ dbus-send --session --print-reply=literal --dest=org.freedesktop.portal.Desktop /org/freedesktop/portal/desktop org.freedesktop.portal.Settings.Read string:org.freedesktop.appearance string:color-scheme | tr -s ' ' | cut -d ' ' -f 5
```

- **0**: No preference
- **1**: Prefer dark appearance
- **2**: Prefer light appearance

##### Pre Chromium 114

To enable dark mode and enable the dark theme (normally used for incognito mode) [append](Help/Reading.md#append-add-create-edit) the following flag to [persistent configuration](Chromium.md#making-flags-persistent):

`~/.config/chromium-flags.conf`
```
--force-dark-mode
--enable-features=WebUIDarkMode
```

#### Enable Side Panel

The Side Panel can be enabled through `chrome://flags`. You can enable or disable **Side panel**, and change options such as **Side panel border** and **Side panel drag and drop**.

### Profile maintenance

Chromium uses [SQLite](SQLite.md) databases to manage history and the like. Sqlite databases become fragmented over time and empty spaces appear all around. But, since there are no managing processes checking and optimizing the database, these factors eventually result in a performance hit. A good way to improve startup and some other bookmarks- and history-related tasks is to defragment and trim unused space from these databases.

[profile-cleaner](https://archlinux.org/packages/?name=profile-cleaner) and [browser-vacuum](https://aur.archlinux.org/packages/browser-vacuum/) (AUR) do just this.

### Security

#### Disable JIT

At the cost of reduced performance, you can disable just-in-time compilation of JavaScript to native code, which is responsible for [roughly half of the security vulnerabilities in the JS engine](https://microsoftedge.github.io/edgevr/posts/Super-Duper-Secure-Mode/), using the flag `--js-flags=--jitless`.

#### WebRTC

WebRTC is a communication protocol that relies on JavaScript that can leak one's actual IP address and hardware hash from behind a VPN. While some software may prevent the leaking scripts from running, it is probably a good idea to block this protocol directly as well, just to be safe. As of October 2016, there is no way to disable WebRTC on Chromium on desktop, there are extensions available to disable local IP address leak, one is this [extension](https://chrome.google.com/webstore/detail/webrtc-network-limiter/npeicpdbkakmehahjeeohfdhnlpdklia).

One can test WebRTC via <https://browserleaks.com/webrtc>.

> **Warning:** Even though IP leak can be prevented, Chromium still sends your unique hash, and there is no way to prevent this. More information is available at <https://browserleaks.com/webrtc#howto-disable-webrtc>.

#### SSL certificates

See [#Certificates](Chromium.md#certificates) for general information.

##### Adding CAcert certificates for self-signed certificates

Grab the CAcerts and create an `nssdb`, if one does not already exist. To do this, first install the [nss](https://archlinux.org/packages/?name=nss) package, then complete these steps:

```
$ mkdir -p $HOME/.pki/nssdb
$ cd $HOME/.pki/nssdb
$ certutil -N -d sql:.
```

```
$ curl -k -o "cacert-root.crt" "http://www.cacert.org/certs/root.crt"
$ curl -k -o "cacert-class3.crt" "http://www.cacert.org/certs/class3.crt"
$ certutil -d sql:$HOME/.pki/nssdb -A -t TC -n "CAcert.org" -i cacert-root.crt 
$ certutil -d sql:$HOME/.pki/nssdb -A -t TC -n "CAcert.org Class 3" -i cacert-class3.crt
```

> **Note:** Users will need to create a password for the database, if it does not exist.

Now users may manually import a self-signed certificate.

##### Example 1: Using a shell script to isolate the certificate from TomatoUSB

Below is a simple script that will extract and add a certificate to the user's `nssdb`:

```
#!/bin/sh
#
# usage:  import-cert.sh remote.host.name [port]
#
REMHOST=$1
REMPORT=${2:-443}
exec 6>&1
exec > $REMHOST
echo | openssl s_client -connect ${REMHOST}:${REMPORT} 2>&1 |sed -ne '/-BEGIN CERTIFICATE-/,/-END CERTIFICATE-/p'
certutil -d sql:$HOME/.pki/nssdb -A -t "P,," -n "$REMHOST" -i $REMHOST 
exec 1>&6 6>&-
```

Syntax is advertised in the commented lines.

References:

- <https://web.archive.org/web/20180718193807/https://blog.avirtualhome.com/adding-ssl-certificates-to-google-chrome-linux-ubuntu>
- <https://chromium.googlesource.com/chromium/src/+/master/docs/linux/cert_management.md>

##### Example 2: Using Firefox to isolate the certificate from TomatoUSB

The [firefox](https://archlinux.org/packages/?name=firefox) browser can be used to save the certificate to a file for manual import into the database.

Using firefox:

1. Browse to the target URL.
2. Upon seeing the "This Connection is Untrusted" warning screen, click: *I understand the Risks > Add Exception...*
3. Click: *View > Details > Export* and save the certificate to a temporary location (`/tmp/easy.pem` in this example).

Now import the certificate for use in Chromium:

```
$ certutil -d sql:$HOME/.pki/nssdb -A -t TC -n "easy" -i /tmp/easy.pem
```

> **Note:** Adjust the name to match that of the certificate. In the example above, "easy" is the name of the certificate.

Reference:

- <https://sahissam.blogspot.com/2012/06/new-ssl-certificates-for-tomatousb-and.html>

#### Canvas Fingerprinting

Canvas fingerprinting is a technique that allows websites to identify users by detecting differences when rendering to an HTML5 canvas. This information can be made inaccessible by using the `--disable-reading-from-canvas` flag.

To confirm this is working run [this test](https://panopticlick.eff.org) and make sure "hash of canvas fingerprint" is reported as undetermined in the full results.

> **Note:**
> - Some extensions require reading from canvas and may be broken by setting `--disable-reading-from-canvas`.
> - The YouTube player or Google Maps do not work properly without canvas reading (see [Qutebrowser issue 5345](https://github.com/qutebrowser/qutebrowser/issues/5345), [BBS#255958](https://bbs.archlinux.org/viewtopic.php?id=255958), [BBS#276425](https://bbs.archlinux.org/viewtopic.php?id=276425)).

#### Privacy extensions

See [Browser extensions#Privacy](Browser_extensions.md#privacy).

> **Tip:** Installing too many extensions might take up much space in the toolbar. Those extensions which you would not interact with anyway can be hidden by right-clicking on the extension and choosing *Hide in Chromium menu*.

#### Do Not Track

To enable [Do Not Track](https://en.wikipedia.org/wiki/Do_Not_Track), visit `chrome://settings`, scroll down to *Advanced* and under *Privacy and security*, check *Send a "Do Not Track" request with your browsing traffic*.

#### Force a password store

Chromium uses a password store to store your passwords and the *Chromium Safe Storage* key, which is used to encrypt cookie values. [\[13\]](https://codereview.chromium.org/24734007)

By default Chromium auto-detects which password store to use, which can lead to you apparently losing your passwords and cookies when switching to another desktop environment or window manager.

You can force Chromium to use a specific password store by launching it with the `--password-store` flag with one of following the values [\[14\]](https://chromium.googlesource.com/chromium/src/+/master/docs/linux/password_storage.md):

- `gnome-libsecret`, uses [Gnome Keyring](GNOME/Keyring.md) via [libsecret](https://gitlab.gnome.org/GNOME/libsecret).
- `kwallet5`, uses [KDE Wallet](KDE_Wallet.md) 5
- `kwallet6`, uses [KDE Wallet](KDE_Wallet.md) 6
- `basic`, saves the passwords and the cookies' encryption key as plain text in the file `Login Data`
- `detect`, the default auto-detect behavior

For example, to force Chromium to use Gnome Keyring in another desktop or WM use `--password-store=gnome-libsecret`, see [#Making flags persistent](Chromium.md#making-flags-persistent) for making it permanent.

When using a password store of another desktop environment you probably also want to unlock it automatically. See [GNOME/Keyring#Using the keyring](GNOME/Keyring.md#using-the-keyring) and [KDE Wallet#Unlock KDE Wallet automatically on login](KDE_Wallet.md#unlock-kde-wallet-automatically-on-login).

### Open any website as a native application

You can open any website in a tabless window intended for [Progressive Web Apps](https://developer.chrome.com/blog/getting-started-pwa/):

```
$ chromium --app=https://archlinux.org/
```

You need to use a correct full URL. This could be combined with `--user-data-dir` to split configs. Local html file is also used at native application with `--allow-file-access-from-files --app=file://*`.

### Force offline

You can force offline state by `--proxy-server=dummy` for security when you use local html file from Chromium.

### Faster downloading

Chromium has `--enable-parallel-downloading` flag for parallel downloading without extensions.

## Troubleshooting

### Fonts

> **Note:** Chromium does not fully integrate with fontconfig/GTK/Pango/X/etc. due to its sandbox. For more information, see the [Linux Technical FAQ](https://dev.chromium.org/developers/linux-technical-faq).

#### Tab font size is too large

Chromium will use the GTK settings as described in [GTK#Configuration](GTK.md#configuration). When configured, Chromium will use the `gtk-font-name` setting for tabs (which may mismatch window font size). To override these settings, use `--force-device-scale-factor=1.0`.

Since Chrome Refresh 2023 became default, GNOME users with Cantarell font may notice some characters (like lowercase g) cut off in the tab title. See the [issue on chromium.org](https://issues.chromium.org/issues/40934082).

Until the issue resolved, a workaround is to replace Cantarell with another font using a configuration based on [Font configuration#Set default or fallback fonts](Font_configuration.md#set-default-or-fallback-fonts), e.g.

`~/.config/fontconfig/conf.d/10-chromium-font.conf`
```
<match target="pattern">
    <test name="prgname" compare="eq">
        <string>chromium</string>
    </test>
    <test qual="any" name="family">
         <string>Cantarell</string>
    </test>
    <edit name="family" mode="assign" binding="strong">
        <string>Ubuntu</string>
    </edit>
</match>
```

This configuration will apply only if process name `chromium` matches. You can use `chrome` for Google Chrome.

### WebGL

There is the possibility that your graphics card has been blacklisted by Chromium. See [#Force GPU acceleration](Chromium.md#force-gpu-acceleration).

If you are using Chromium with [Bumblebee](Bumblebee.md), WebGL might crash due to GPU sandboxing. In this case, you can disable GPU sandboxing with `optirun chromium --disable-gpu-sandbox`.

Visit `chrome://gpu/` for debugging information about WebGL support.

Chromium can save incorrect data about your GPU in your user profile (e.g. if you use switch between an Nvidia card using Optimus and Intel, it will show the Nvidia card in `chrome://gpu` even when you are not using it or primusrun/optirun). Running using a different user directory, e.g, `chromium --user-data-dir=$(mktemp -d)` may solve this issue. For a persistent solution you can reset the GPU information by deleting `~/.config/chromium/Local\ State`.

### Incorrect HiDPI rendering

Chromium will automatically scale for a [HiDPI](HiDPI.md) display, however, this may cause an incorrectly rendered GUI.

The flag `--force-device-scale-factor=1` may be used to overrule the automatic scaling factor.

### Incorrect window size and mouse position on Wayland fractional scaling

When [native Wayland support](Chromium.md#native-wayland-support) is enabled, Chromium will automatically scale based on the configured scale of each monitor.

There is a longstanding bug in chromium, which affects electron apps as well, with scaling under wayland when the desktop scale is less than 100% on some compositors (e.g. KDE). Windows will shrink themselves on every interaction and mouse positioning is scaled by the desktop scale percentage. The flag `--disable-features=WaylandPerSurfaceScale` can be used to disable this behavior.

The flag `--disable-features=WaylandPerSurfaceScale` was removed in Chromium v146, but the flag `--disable-features=WaylandFractionalScaleV1` disables the broken behavior.

### Password prompt on every start with GNOME Keyring

See [GNOME/Keyring#Passwords are not remembered](GNOME/Keyring.md#passwords-are-not-remembered).

The flag `--password-store=basic` disables the GNOME keyring.

### Everything is syncing except for password

If synchronization is not working for password only (you can check it on `chrome://sync-internals/`) delete profile login data:

```
$ rm ~/.config/chromium/Default/Login\ Data*
```

See [Google Chrome Help forum](https://support.google.com/chrome/thread/9947763?hl=en&msgid=23687608) for details.

### Losing cookies and passwords when switching between desktop environments

If you see the message `Failed to decrypt token for service AccountId-*` in the terminal when you start Chromium, it might try to use the wrong password storage backend. This might happen when you switch between Desktop Environments.

See [#Force a password store](Chromium.md#force-a-password-store).

### Hang on startup when Google Sync enabled

Try launching Chrome with `--password-store=basic` or another appropriate password store.

See [#Force a password store](Chromium.md#force-a-password-store).

### Chromium asks to be set as the default browser every time it starts

If you are using KDE and have once set Firefox as the default browser (by clicking the button inside Firefox), you might find Chromium asks to be set as the default browser every time it starts, even if you click the "set as default" button.

Chromium checks for this status by running `xdg-settings check default-web-browser chromium.desktop`. If the output is "no", it is not considering itself to be the default browser. The script `xdg-settings` checks for the following MIME associations and expect all of them to be `chromium.desktop`:

```
x-scheme-handler/http
x-scheme-handler/https
text/html
```

To fix it, go to *System settings > Applications > Default applications > Web browser* and choose Chromium. Then, set the MIME association for `text/html`:

```
$ xdg-mime default chromium.desktop text/html
```

Finally, [update the MIME database](XDG_MIME_Applications.md#new-mime-types):

```
$ update-mime-database ~/.local/share/mime
```

### "This browser or app may not be secure" error logging in to Google

As of 2020.04.20 if you run chromium with `--remote-debugging-port=9222` flag for web development, you cannot log in to your Google account. Temporarily disable this flag to login and then you can enable it back.

### Chromium rendering at 60 FPS despite using a display with a higher refresh rate

See [the general issue](https://issues.chromium.org/issues/40761642) which may contain some additional workarounds and [a sister issue about mixed refresh rates](https://issues.chromium.org/issues/40725152).

#### Mixed refresh rates

> **Tip:** This issue is possibly not present on the Wayland backend, needs testing.

When using displays with mixed refresh rates(for example 60Hz and 144Hz), Chromium might render for the lower Hz display.

There is a suitable workaround for this issue, [append](Help/Reading.md#append-add-create-edit) the following flags to [persistent configuration](Chromium.md#making-flags-persistent):

`~/.config/chromium-flags.conf`
```
--use-gl=egl
--ignore-gpu-blocklist
--enable-gpu-rasterization
```

This should make Chromium run at 144 FPS when used on a 144Hz display, assuming your compositor is also refreshing at 144 FPS. Keep in mind it might be a little choppy due to [FS#67035](https://bugs.archlinux.org/task/67035), but it is way better than being stuck at 60 FPS.

#### Running on the Wayland backend

There seem to be Wayland compositor-specific problems that trigger this issue. Notably, Plasma 5 seems to only ever render on 60Hz no matter the setup, but Plasma 6(rc1, at the time of writing) makes Chromium work flawlessly on high refresh rates.

A workaround may be to switch to the XWayland backend if all else fails.

### Chromium slow scroll speed

Mouse whell scrolling in chromium and electron based applications may be too slow for daily usage. Here are some solutions.

[Libinput#Mouse wheel scrolling speed scaling](Libinput.md#mouse-wheel-scrolling-speed-scaling) injects `libinput_event_pointer_get_axis_value` function in libinput and provides an interface to change scale factor. This is not an application level injection, so an addition script for application specific scale factor tuning is needed. Note that scroll on chromium's small height developer tools may be too fast when scale factor is big enough.

[IMWheel](IMWheel.md) increases scroll distance by replaying X wheel button event for multiple times. However, chromium assumes the real scroll and the replayed ones as two events. There is a small but noticeable delay between them, so one mouse wheel scroll leads to twice page jumps. Also, touchpad scroll needs additional care.

[Linux Scroll Speed Fix](https://chrome.google.com/webstore/detail/linux-scroll-speed-fix/mlboohjioameadaedfjcpemcaangkkbp) and [SmoothScroll](https://chrome.google.com/webstore/detail/smoothscroll/nbokbjkabcmbfdlbddjidfmibcpneigj) are two chromium extensions with support for scroll distance modification. Upon wheel scroll in a web page, the closest scrollable ancestor of current focused node will be found, then a scroll method with given pixel distance will be called on it, even if it has been scrolled to bottom. So once you scroll into a text editor or any scrollable element, you can never scroll out of it, except moving mouse. Also, extension based methods can not be used outside chromium.

### Videos load but do not play

> **This article or section is out of date.** **Reason:** The linked section states that Chromium is not affected. (Discuss in [Talk:Chromium](https://wiki.archlinux.org/title/Talk:Chromium))

This may be a PulseAudio issue. See the suggested fix in [PulseAudio/Troubleshooting#Browsers (firefox) load videos but do no play](PulseAudio/Troubleshooting.md#browsers-firefox-load-videos-but-do-no-play).

### Passwords are not saved due to a corrupted database

The stored password database can become corrupted and in need of getting rebuilt. Doing so will destroy all data therein/lose stored passwords.

Launch chromium from a terminal and look for output like:

```
[472531:472565:1207/055404.688559:ERROR:login_database.cc(1048)] Password decryption failed, encryption_result is 2
```

Exit chromium and then delete these three database files: `~/.config/chromium/Default/Login Data*`

Launching chromium again should re-create them.

### Cursor is not correct on KDE Wayland

See [KDE#Plasma cursor sometimes shown incorrectly](KDE/troubleshooting.md#plasma-cursor-sometimes-shown-incorrectly).

### Chromium window is transparent under Wayland

Due to a [bug](https://issues.chromium.org/issues/329678163), chromium 124 must be started with the explicit command line flag `--ozone-platform=wayland`.

### Wayland hardware acceleration buffer handle is null errors

Due to a [bug](https://issues.chromium.org/issues/331796411), you may see the below in your log when launching from terminal, especially with hardware acceleration enabled on Wayland:

```
[333310:333425:0919/121130.103852:ERROR:gpu_channel.cc(502)] Buffer Handle is null.
[333341:18:0919/121130.104000:ERROR:shared_image_interface_proxy.cc(134)] Buffer handle is null. Not creating a mailbox from it.
[333310:333425:0919/121130.137149:ERROR:gbm_pixmap_wayland.cc(82)] Cannot create bo with format= YUV_420_BIPLANAR and usage=SCANOUT_CPU_READ_WRITE
```

Workaround for now is adding this flag:

`~/.config/chromium-flags.conf`
```
--disable-gpu-memory-buffer-video-frames
```

### No audio available without sound server

Chromium does not support [Advanced Linux Sound Architecture#Addressing hardware directly](Advanced_Linux_Sound_Architecture.md#addressing-hardware-directly). Set output devices `pcm.dmixer` and `pcm.dsnooper` as seen in the page and use `-alsa-output-device=pcm.dmixer -alsa-input-device=pcm.dsnooper` flags.

### Gnome "Global Shortcuts" menu appears on startup

Due to extensions which define global shortcuts (such as obsidian web clipper), the gnome "Global Shortcuts" appears at startup. This is described in <https://github.com/brave/brave-browser/issues/44886> and can be fixed by adding this flag:

`~/.config/chromium-flags.conf`
```
--disable-features=GlobalShortcutsPortal
```

### Compose key does not work: Typing special characters with keyboard not possible

Due to a bug the "Compose" key does not work in recent versions of chromium. This becomes apparent when user tries to type in special characters such as \`@\` or umlauts anywhere in the browser. The special key combinations utilizing the compose key (for example \`ALT GR\`) work in all applications except chromium. This issue is most likely related to gtk and cannot be resolved by switching between Wayland and X11. It is described at <https://issues.chromium.org/issues/327158031> and can be fixed by adding this flag:

`~/.config/chromium-flags.conf`
```
--disable-gtk-ime
```

### Chromium does not fully maximize on Wayland

You have to enable *Use system title bar and borders* via the *chrome://settings/appearance* menu.

### Chromium has no sound but sound output device is present

For WirePlumber users, [resetting WirePlumber state](WirePlumber.md#delete-corrupt-settings) may help.

### File picker does not open when trying to save or download

This is a problem with [XDG Desktop Portal](XDG_Desktop_Portal.md), restarting the user unit may help.

### Forcing a specific GPU has no effect on Wayland

Sometimes, [#Forcing specific GPU](Chromium.md#forcing-specific-gpu) may not work on [Wayland](Wayland.md), with an error message like so:

`$ chromium --render-node-override="/dev/dri/by-path/pci-0000:01:00.0-render"`
```
[46318:46318:0310/131714.847139:ERROR:ui/events/platform/wayland/wayland_event_watcher.cc:47] libwayland: [destroyed object]: error 7: importing the supplied dmabufs failed

# The output below may or may not appear
[0310/133129.221806:ERROR:third_party/crashpad/crashpad/snapshot/elf/elf_dynamic_array_reader.h:64] tag not found
[0310/133129.222571:ERROR:third_party/crashpad/crashpad/util/process/process_memory_range.cc:75] read out of range
```

As of March 10th 2026, the only workaround that works is disabling the unwanted GPU in the firmware (which is not ideal, and even impossible on some systems). It might be possible to achieve the same result by [blacklisting the appropriate kernel modules](Kernel_module.md#blacklisting), but users might still find this approach undesirable.

Another possibility would be to go back to [Xorg](Xorg.md) or use [Xwayland](Wayland.md#xwayland) [\[15\]](https://issues.chromium.org/issues/40766635#comment19).

More information can be read in [\[16\]](https://forum.vivaldi.net/topic/99688/vivaldi-crashes-at-startup-when-using-wayland), [\[17\]](https://bbs.archlinux.org/viewtopic.php?pid=2269237#p2269237) and [\[18\]](https://issues.chromium.org/issues/40766635).

### Wrong colors on some Wayland compositors

Under [KWin](KDE.md) with [Wayland](Wayland.md) colors appears to be washed up compared to [Firefox](Firefox.md). The workaround is to run chromium with flag `--disable-features=WaylandWpColorManagerV1`.

## See also

- [Chromium homepage](https://www.chromium.org/Home/)
- [Google Chrome release notes](https://chromereleases.googleblog.com/)
- [Chrome web store](https://chrome.google.com/webstore/)
- [Tmpfs](Tmpfs.md) - Tmpfs Filesystem in `/etc/fstab`
- [Official tmpfs kernel Documentation](https://docs.kernel.org/filesystems/tmpfs.html)
- [RKNF404's chromium-hardening-guide on GitHub](https://github.com/RKNF404/chromium-hardening-guide)
