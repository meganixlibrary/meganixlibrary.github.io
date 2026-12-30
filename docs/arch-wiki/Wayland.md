---
title: "Wayland"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Wayland"
license: "GFDL-1.3-or-later"
categories: ["Wayland"]
revision: 889254
updated: "2026-10-31"
---

# Wayland

**Related articles**

- [Graphics processing unit](Graphics_processing_unit.md)
- [KMS](Kernel_mode_setting.md)
- [Xorg](Xorg.md)
- [Screen capture#Wayland](Screen_capture.md#wayland)

[Wayland](https://wayland.freedesktop.org/) is a [display server](https://en.wikipedia.org/wiki/Windowing_system#Display_server) protocol. It has been widely established as the successor of the [X Window System](Xorg.md) [\[1\]](https://blogs.kde.org/2025/11/26/going-all-in-on-a-wayland-future/) [\[2\]](https://blogs.gnome.org/alatiera/2025/06/08/the-x11-session-removal/) [\[3\]](https://discourse.ubuntu.com/t/ubuntu-25-10-drops-support-for-gnome-on-xorg/62538) [\[4\]](https://pagure.io/fesco/issue/3408). You can find a [comparison between Wayland and Xorg on Wikipedia](https://en.wikipedia.org/wiki/Wayland_%28display_server_protocol%29#Differences_between_Wayland_and_X).

Display servers using the Wayland protocol are called **compositors** because they also act as [compositing window managers](https://en.wikipedia.org/wiki/Compositing_window_manager). Below you can find a [list of Wayland compositors](Wayland.md#compositors).

For compatibility with native X11 applications to run them seamlessly, [Xwayland](Wayland.md#xwayland) can be used, which provides an X Server in Wayland.

## Requirements

Wayland is just the protocol, unlike [Xorg](Xorg.md) it does not have a common "display server" to install. To use it, you only need a compatible display driver and a compositor (which can be provided by a [desktop environment](Desktop_environment.md) like [GNOME](GNOME.md) or [Plasma](KDE/installation.md#plasma)) that implements the Wayland protocol. Most Wayland compositors only work on systems using [Kernel mode setting](Kernel_mode_setting.md).

For the [GPU driver](Graphics_processing_unit.md) to be compatible with Wayland compositors, it must support [GBM](https://en.wikipedia.org/wiki/Generic_Buffer_Management). This is the case for all open-source drivers and for the proprietary [NVIDIA](NVIDIA.md) driver starting from version 495.

> **Note:** NVIDIA GPUs that are only supported by legacy drivers older than 495 (e.g. users with a Kepler card using [nvidia-470xx-dkms](https://aur.archlinux.org/packages/nvidia-470xx-dkms/) (AUR)) do not support GBM and can no longer be used with the proprietary driver on Wayland, since EGLStreams support was dropped by the last compositors that had it ([GNOME 51](https://gitlab.gnome.org/GNOME/mutter/-/merge_requests/5079), [KWin](https://invent.kde.org/plasma/kwin/-/merge_requests/1638)). Users of such hardware must either:
> - use [Nouveau](Nouveau.md)
> - keep the proprietary driver and use an [Xorg](Xorg.md) session with a [window manager](Window_manager.md) or a desktop environment that still supports X11 (see [Comparison of desktop environments](Comparison_of_desktop_environments.md)).

## Compositors

See [Window manager#Types](Window_manager.md#types) for the difference between **Stacking**, **Tiling** and **Dynamic**.

### Stacking

- **[COSMIC](COSMIC.md) Compositor** — Compositor for the COSMIC desktop environment with optional tiling function.
  <https://github.com/pop-os/cosmic-comp> || [cosmic-comp](https://archlinux.org/packages/?name=cosmic-comp)

- **hikari** — wlroots-based compositor inspired by [cwm](Cwm.md) which is actively developed on FreeBSD but also supports Linux.
  <https://codeberg.org/thomasadam/hikari> || [hikari](https://aur.archlinux.org/packages/hikari/) (AUR)

- **KDE [KWin](https://en.wikipedia.org/wiki/KWin)** — See [KDE#Starting Plasma](KDE/starting-plasma.md).
  <https://userbase.kde.org/KWin> || [kwin](https://archlinux.org/packages/?name=kwin)

- **[labwc](Labwc.md)** — wlroots-based compositor inspired by Openbox.
  <https://github.com/labwc/labwc> || [labwc](https://archlinux.org/packages/?name=labwc)

- **[Mutter](https://en.wikipedia.org/wiki/Mutter_%28software%29)** — See [GNOME#Starting](GNOME.md#starting).
  <https://gitlab.gnome.org/GNOME/mutter> || [mutter](https://archlinux.org/packages/?name=mutter)

- **waybox** — a \*box-style (minimalist) Wayland compositor modeled largely on Openbox
  <https://github.com/wizbright/waybox> || [waybox](https://aur.archlinux.org/packages/waybox/) (AUR)

- **[wayfire](Wayfire.md)** — 3D compositor inspired by [Compiz](Compiz.md) and based on wlroots.
  <https://wayfire.org/> || [wayfire](https://archlinux.org/packages/?name=wayfire)

- **[Weston](Weston.md)** — Wayland compositor designed for correctness, reliability, predictability, and performance.
  <https://gitlab.freedesktop.org/wayland/weston> || [weston](https://archlinux.org/packages/?name=weston)

- **wio** — wlroots-based compositor that aims to replicate the look and feel of Plan 9's Rio desktop.
  <https://gitlab.com/Rubo/wio> || [wio-wl](https://aur.archlinux.org/packages/wio-wl/) (AUR)

- **wlmaker** — wlroots-based compositor that's inspired by [Window Maker](Window_Maker.md).
  <https://phkaeser.github.io/wlmaker/> || [wlmaker](https://aur.archlinux.org/packages/wlmaker/) (AUR)

- **woodland** — a minimal lightweight wlroots-based window-stacking compositor for Wayland, inspired by Wayfire and TinyWl.
  <https://github.com/DiogenesN/woodland> || [woodland](https://aur.archlinux.org/packages/woodland/) (AUR)

### Tiling

- **[Cagebreak](Cagebreak.md)** — Based on cage, inspired by [ratpoison](Ratpoison.md).
  <https://github.com/project-repo/cagebreak> || [cagebreak](https://aur.archlinux.org/packages/cagebreak/) (AUR)

- **jay** — A Wayland compositor, written in Rust. Appearance is based on the default i3 look and feel. Jay can be configured via a declarative TOML file or a shared library that gets injected into the compositor.
  <https://github.com/mahkoh/jay> || [jay](https://aur.archlinux.org/packages/jay/) (AUR)

- **IonWL** — Manual tiling compositor. Follows Ion3's design with a comprehensive Python API.
  <https://codeberg.org/ideasman42/IonWL> || [ionwl-git](https://aur.archlinux.org/packages/ionwl-git/) (AUR)

- **miracle-wm** — A Wayland compositor based on Mir in the style of i3 and sway with the intention to be flashier and more feature-rich than either, like swayfx.
  <https://github.com/miracle-wm-org/miracle-wm> || [miracle-wm](https://aur.archlinux.org/packages/miracle-wm/) (AUR)

- **[niri](Niri.md)** — A scrollable-tiling Wayland compositor.
  <https://github.com/niri-wm/niri> || [niri](https://archlinux.org/packages/?name=niri)

- **[Qtile](Qtile.md)** — A full-featured, hackable tiling window manager and Wayland compositor written and configured in Python.
  <https://github.com/qtile/qtile> || [qtile](https://archlinux.org/packages/?name=qtile)

- **[Sway](Sway.md)** — [i3](I3.md)-compatible Wayland compositor based on wlroots.
  <https://github.com/swaywm/sway> || [sway](https://archlinux.org/packages/?name=sway)

- **SwayFx** — [Sway](Sway.md), but with eye candy!
  <https://github.com/WillPower3309/swayfx> || [swayfx](https://aur.archlinux.org/packages/swayfx/) (AUR)

- **Velox** — Simple window manager based on swc, inspired by dwm and [xmonad](Xmonad.md).
  <https://github.com/michaelforney/velox> || [velox-git](https://aur.archlinux.org/packages/velox-git/) (AUR)

### Dynamic

- **[cwc](Cwc.md)** — [awesome](Awesome.md)-like Wayland compositor based on wlroots.
  <https://cudiph.github.io/cwc/apidoc/> || [cwc](https://aur.archlinux.org/packages/cwc/) (AUR)

- **[dwl](Dwl.md)** — [dwm](Dwm.md)-like Wayland compositor based on wlroots.
  <https://codeberg.org/dwl/dwl> || [dwl](https://aur.archlinux.org/packages/dwl/) (AUR)

- **[Hyprland](Hyprland.md)** — A dynamic tiling Wayland compositor that does not sacrifice on its looks.
  <https://hypr.land> || [hyprland](https://archlinux.org/packages/?name=hyprland)

- **japokwm** — Dynamic Wayland tiling compositor based around creating layouts, based on wlroots.
  <https://github.com/werererer/japokwm> || [japokwm-git](https://aur.archlinux.org/packages/japokwm-git/) (AUR)

- **[MangoWM](MangoWM.md)** — A [dwl](Dwl.md)-based compositor with a standard configuration file, an optional scrolling layout and support for eye candy.
  <https://github.com/mangowm/mango> || [mangowm](https://archlinux.org/packages/?name=mangowm)

- **pinnacle-comp** — A Smithay-based Wayland compositor, inspired by AwesomeWM and configured in Lua or Rust
  <https://github.com/pinnacle-comp/pinnacle> || [pinnacle-comp](https://aur.archlinux.org/packages/pinnacle-comp/) (AUR)

- **[river-classic](River-classic.md)** — Dynamic tiling Wayland compositor inspired by dwm and [bspwm](Bspwm.md).
  <https://codeberg.org/river/river-classic> || [river-classic](https://archlinux.org/packages/?name=river-classic)

### Other

- **Cage** — Displays a single fullscreen application like a kiosk.
  <https://www.hjdskes.nl/projects/cage/> || [cage](https://archlinux.org/packages/?name=cage)

- **GNOME Kiosk** — Mutter based compositor that provides an environment suitable for fixed purpose, or single application deployments like wall displays and point-of-sale systems.
  <https://gitlab.gnome.org/GNOME/gnome-kiosk> || [gnome-kiosk](https://aur.archlinux.org/packages/gnome-kiosk/) (AUR)

- **phoc** — A tiny wlroots-based compositor for mobile devices.
  <https://gitlab.gnome.org/World/Phosh/phoc> || [phoc](https://archlinux.org/packages/?name=phoc)

- **Wayback** — X11 compatibility layer which allows for running full X11 desktop environments using Wayland components. It is experimental, in the early stage of development.
  <https://wayback.freedesktop.org/> || [wayback-x11](https://aur.archlinux.org/packages/wayback-x11/) (AUR)

- **[River](River.md)** — A non-monolithic Wayland compositor. Unlike other Wayland compositors, it does not combine the compositor and window manager into one program. Instead, users can choose any window manager implementing the river-window-management-v1 protocol.
  <https://isaacfreund.com/software/river/> || [river](https://archlinux.org/packages/?name=river)

Some of the above may support [display managers](Display_manager.md). Check `/usr/share/wayland-sessions/compositor.desktop` to see how they are started.

## Display managers

Display managers listed below support launching Wayland compositors.

| Name | Runs on | Description |
|---|---|---|
| [atrium](https://aur.archlinux.org/packages/atrium/) (AUR) | Wayland | Display manager with first-class multiseat support. |
| [emptty](https://archlinux.org/packages/?name=emptty) | tty | Simple CLI Display Manager on TTY. |
| [GDM](GDM.md) | Wayland | [GNOME](GNOME.md) display manager. |
| [greetd](Greetd.md) | Wayland/Xorg/tty<br>See [Greetd#Greeters](Greetd.md#greeters). | Minimal and flexible login daemon. |
| [lemurs](https://archlinux.org/packages/?name=lemurs) | tty | TUI display manager written in Rust. |
| [lidm](https://aur.archlinux.org/packages/lidm/) (AUR) | tty | A fully colorful customizable TUI display manager made in C. |
| [LightDM](LightDM.md) | Xorg[\[5\]](https://github.com/canonical/lightdm/issues/267) | Cross-desktop display manager. |
| [ly](Ly.md) | tty | TUI display manager written in Zig |
| [Plasma Login Manager](Plasma_Login_Manager.md) | Wayland | [KDE](KDE.md) display manager. |
| [SDDM](SDDM.md) | Wayland/Xorg | QML-based display manager. |
| [tbsm](https://aur.archlinux.org/packages/tbsm/) (AUR) | tty | Simple CLI session launcher written in pure bash. |
| [uwsm](Universal_Wayland_Session_Manager.md) | tty | Session and XDG autostart manager for standalone compositors.<br>Provides a TUI menu, but can also be used with other display managers. |

## Xwayland

[Xwayland(1)](https://man.archlinux.org/man/Xwayland.1) is an X server that runs under Wayland and provides compatibility for native [X11](Xorg.md) applications that are yet to provide Wayland support. To use it, [install](Help/Reading.md#installation-of-packages) the [xorg-xwayland](https://archlinux.org/packages/?name=xorg-xwayland) package.

Xwayland is started via a compositor, so you should check the documentation for your chosen compositor for Xwayland compatibility and instructions on how to start Xwayland.

By default, Xwayland runs its X server in [rootless](Xorg.md#rootless-xorg) mode.

> **Note:**
> - Security: Xwayland is an X server, so it does not have the security features of Wayland.
> - Performance: Xwayland has a [nearly identical performance](https://openbenchmarking.org/result/2202053-NE-NVIDIARTX35) to that of X11, in most cases.
> - Compatibility: Xwayland is not fully backward compatible with X11. Some applications may not work properly under Xwayland.

### Wayback

[Wayback](https://wayback.freedesktop.org/) ([wayback-x11](https://aur.archlinux.org/packages/wayback-x11/) (AUR), [wayback-x11-git](https://aur.archlinux.org/packages/wayback-x11-git/) (AUR)), is an X11 compatibility layer which allows for running full X11 desktop environments using Wayland components. It is intended to eventually replace the classic X.Org server, thus reducing maintenance burden of X11 applications.

### NVIDIA driver

> **Note:** NVIDIA drivers prior to version 470 (e.g. [nvidia-390xx-dkms](https://aur.archlinux.org/packages/nvidia-390xx-dkms/) (AUR)) do not support hardware accelerated Xwayland, causing non-Wayland-native applications to suffer from poor performance in Wayland sessions.

Enabling [DRM KMS](NVIDIA.md#drm-kernel-mode-setting) is required. There may be additional information in the [official documentation](https://download.nvidia.com/XFree86/Linux-x86_64/515.48.07/README/xwayland.html) regarding your display manager (e.g. [GDM](GDM.md#wayland-and-the-proprietary-nvidia-driver)).

### Detect Xwayland applications

To determine whether an application is running via Xwayland, you can use *xeyes* from [xorg-xeyes](https://archlinux.org/packages/?name=xorg-xeyes): the eyes are moving, when moving the mouse pointer over an application window.

Another option is to run *xwininfo* (from [xorg-xwininfo](https://archlinux.org/packages/?name=xorg-xwininfo)) in a terminal window: when hovering over an Xwayland window the mouse pointer will turn into a + sign. If you click the window it will display some information and end, but it will not do anything with native Wayland windows.You can use `Ctrl+C` to end it.

You can also use *xlsclients* (from the [xorg-xlsclients](https://archlinux.org/packages/?name=xorg-xlsclients) package). To list all applications running via Xwayland, run `xlsclients -l`.

Alternatively, you can start [extramaus](https://aur.archlinux.org/packages/extramaus/) (AUR) and move your mouse pointer over the window of an application. If the red mouse moves, the application is running via Xwayland.

> **Tip:** For KDE Plasma, you can also inspect windows with [KDE#KWin debug console](KDE/tips-and-tricks.md#kwin-debug-console).

## GUI libraries

### EFL

Enlightenment has [Wayland support](https://www.enlightenment.org/about-wayland). To run an EFL-based application on Wayland, set the environment variable `ELM_DISPLAY=wl`.

### Electron

Since [Electron](Electron.md) 38.2, Wayland is used by default. [\[6\]](https://www.electronjs.org/blog/tech-talk-wayland)

For earlier versions before 38.2, Wayland support can be activated using the `--ozone-platform=auto` or `--ozone-platform=wayland` command line flags, or by setting the [environment variable](Environment_variables.md) `ELECTRON_OZONE_PLATFORM_HINT` to `auto` or `wayland`.

> **Note:** `ELECTRON_OZONE_PLATFORM_HINT` [environment variable](Environment_variables.md) is deprecated.[\[7\]](https://github.com/electron/electron/issues/48001) Apps with Electron 38 and below will continue to accept the `ELECTRON_OZONE_PLATFORM_HINT` and Electron 39 and above will safely ignore it.

### FLTK

Wayland is supported since [fltk](https://archlinux.org/packages/?name=fltk) 1.4, and it uses the Wayland backend by default. It is possible to override it to use Xwayland in a Wayland session by modifying an environment variable: `FLTK_BACKEND=x11`. [\[8\]](https://github.com/fltk/fltk/blob/master/README.Wayland.txt).

### GLFW

The [glfw](https://archlinux.org/packages/?name=glfw) package has support for Wayland, and uses the Wayland backend if the [environment variable](Environment_variables.md) `XDG_SESSION_TYPE` is set to `wayland` and the application developer has not set a specific desired backend.

See the [source code](https://github.com/glfw/glfw/blob/3.4/src/platform.c#L87-L99) for more information.

### GTK

The [gtk3](https://archlinux.org/packages/?name=gtk3) and [gtk4](https://archlinux.org/packages/?name=gtk4) packages have the Wayland backend enabled. GTK will default to the Wayland backend, but it is possible to override it to use Xwayland in a Wayland session by modifying an environment variable: `GDK_BACKEND=x11`.

For theming issues, see [GTK#Wayland backend](GTK.md#wayland-backend).

### Java

The open source implementation of the [Java](Java.md) platform OpenJDK does not yet have native support for Wayland. The [Wakefield](https://openjdk.java.net/projects/wakefield/) project is working on a component named [WLToolkit](https://wiki.openjdk.org/display/wakefield/Pure+Wayland+toolkit+prototype) to add Wayland support to OpenJDK.

It is possible to use Wakefield’s `jdk25-wayland` [\[9\]](https://github.com/openjdk/wakefield/tree/jdk25-wayland) work-in-progress branch. Some programs such as the [JetBrains IDEs](https://blog.jetbrains.com/platform/2024/07/wayland-support-preview-in-2024-2/) do just that so they support Wayland out of the box. For other Java programs, you need you bring your own Wakefield build, e.g. [jdk-openjdk-wakefield](https://aur.archlinux.org/packages/jdk-openjdk-wakefield/) (AUR). To use it, point `JAVA_HOME` to `/usr/lib/jvm/java-25-openjdk-wakefield` and run your program with the `-Dawt.toolkit.name=WLToolkit` option.

### Qt

[Qt](Qt.md) 6 supports Wayland and uses it by default in a Wayland session.

To enable Wayland support in [Qt](Qt.md) 5, install the [qt5-wayland](https://archlinux.org/packages/?name=qt5-wayland) package, and use `-platform wayland` command line parameter or `QT_QPA_PLATFORM=wayland` [environment variable](Environment_variables.md). [\[10\]](https://wiki.qt.io/QtWayland#How_do_I_use_QtWayland.3F). `QT_QPA_PLATFORM="wayland;xcb"` allows Qt to use the xcb (X11) plugin instead if Wayland is not available.

To force the usage of Xwayland in a Wayland session, use `-platform xcb` command line parameter or `QT_QPA_PLATFORM=xcb`.

### SDL

In [SDL3](SDL.md), Wayland is used by default if the compositor supports the [fifo-v1 protocol](https://wayland.app/protocols/fifo-v1). [\[11\]](https://github.com/libsdl-org/SDL/blob/8c54961de02d8f62ed155925cb334efcaa2d1f95/src/video/wayland/SDL_waylandvideo.c#L536C9-L536C20) Otherwise, X11 and Wayland are tried in order. Either can be forced either using the `SDL_VIDEO_DRIVER=x11` or `SDL_VIDEO_DRIVER=wayland` environment variables respectively (or, with a lower precedence, the SDL2 environment variable below). [\[12\]](https://github.com/libsdl-org/SDL/blob/8c54961de02d8f62ed155925cb334efcaa2d1f95/docs/README-migration.md?plain=1#L802)

[sdl2-compat](https://archlinux.org/packages/?name=sdl2-compat) follows the SDL3 rules above, barring [application-specific exceptions](https://github.com/libsdl-org/sdl2-compat/blob/8b85f95bbcc3411c78c1f2cbd62b23b7f96093c2/src/sdl2_compat.c#L504-L538). As for SDL2 proper (e.g. [sdl2](https://aur.archlinux.org/packages/sdl2/) (AUR)), set `SDL_VIDEODRIVER=wayland`. `SDL_VIDEODRIVER="wayland,x11"` allows SDL2 to use the x11 video driver instead if Wayland is not available. [\[13\]](https://wiki.libsdl.org/SDL2/FAQUsingSDL)

You may also want to install [libdecor](https://archlinux.org/packages/?name=libdecor) to enable client-side window decorations (for example, on GNOME).

Refer to the [official documentation](https://wiki.libsdl.org/SDL3/README-wayland) for more details.

### winit

Winit is a window handling library in Rust. It will default to the Wayland backend, but it is possible to override it to use Xwayland by modifying environment variables:

- Prior to version 0.29.2, set `WINIT_UNIX_BACKEND=x11`
- For version 0.29.2 and higher, unset `WAYLAND_DISPLAY`, which forces a fallback to X using the `DISPLAY` variable. [\[14\]](https://github.com/rust-windowing/winit/blob/baf10de95843f156b0fbad6b10c3137f1ebd4f1e/src/changelog/v0.29.md?plain=1#L134)

## Tips and tricks

### Automation

- **[ydotool(1)](https://man.archlinux.org/man/ydotool.1)** — Generic command-line automation tool (not limited to Wayland). [Enable/start](Help/Reading.md#control-of-systemd-units) the `ydotool.service` [user unit](Systemd/User.md).
  <https://github.com/ReimuNotMoe/ydotool> || [ydotool](https://archlinux.org/packages/?name=ydotool)

- **[wtype(1)](https://man.archlinux.org/man/wtype.1)** — xdotool type for Wayland.
  <https://github.com/atx/wtype> || [wtype](https://archlinux.org/packages/?name=wtype)

- **keyboard** — Python library to hook and simulate keyboard events.
  <https://github.com/boppreh/keyboard> || [python-keyboard](https://aur.archlinux.org/packages/python-keyboard/) (AUR)

- **mouse** — Python library to hook and simulate mouse events.
  <https://github.com/boppreh/mouse> || [python-mouse](https://aur.archlinux.org/packages/python-mouse/) (AUR)

- **wlrctl** — A command line utility for miscellaneous wlroots extensions (supports the foreign-toplevel-management, virtual-keyboard, virtual-pointer).
  <https://git.sr.ht/~brocellous/wlrctl> || [wlrctl](https://aur.archlinux.org/packages/wlrctl/) (AUR)

- **CrossMacro** — Cross-platform desktop automation app with macro recording, playback, scheduling, text expansion, CLI tools, and Wayland/X11-aware Linux support.
  <https://github.com/alper-han/CrossMacro> || [crossmacro](https://aur.archlinux.org/packages/crossmacro/) (AUR)

### Remap keyboard or mouse keys

See [Input remap utilities](Input_remap_utilities.md).

### Screencast

See [Screen capture#Screencasting](Screen_capture.md#screencasting) and [Screen capture#Screencast Wayland windows with X11 applications](Screen_capture.md#screencast-wayland-windows-with-x11-applications).

### Persist clipboard after app close

> **This article or section is a candidate for merging with [Clipboard](Clipboard.md).** **Notes:** This is a standard behavior even on Xorg. There are many other clipboard managers. (Discuss in [Talk:Wayland](https://wiki.archlinux.org/title/Talk:Wayland))

Due to Wayland's design philosophy, clipboard data is stored in the memory of the source client. When the client closes, the clipboard data is lost. You can solve this using [wl-clip-persist](https://archlinux.org/packages/?name=wl-clip-persist), which runs in the background to reads the clipboard data and stores it in its own memory, separate from the source client.

### Autostart wayland compositor as systemd service

> **Note:** [Universal Wayland Session Manager](Universal_Wayland_Session_Manager.md) automatically generates systemd units for your compositors, moreover it helps you to [integrate graphical applications with systemd](Universal_Wayland_Session_Manager.md#applications-and-autostart).

If you do not want to use a display manager or a shell, you can autostart your Wayland compositor with a [systemd](Systemd.md) service. Adjust the `ExecStart` line with the compositor you want to use. Here is an example for [KDE Plasma](KDE/installation.md#plasma):

`/etc/systemd/system/wayland-compositor.service`
```
[Unit]
After=graphical.target systemd-user-sessions.service modprobe@drm.service
Conflicts=getty@tty1.service

[Service]
User=username
WorkingDirectory=~

PAMName=login
TTYPath=/dev/tty1
UnsetEnvironment=TERM

StandardOutput=journal
ExecStart=/usr/lib/plasma-dbus-run-session-if-needed /usr/bin/startplasma-wayland

[Install]
WantedBy=graphical.target
```

### Use another renderer for wlroots based compositor

You can use another [wlroots renderer](https://gitlab.freedesktop.org/wlroots/wlroots/-/tree/master/render) such as [Vulkan](Vulkan.md) by specifying the `WLR_RENDERER` environment variable for wlroots based compositor. The list of available ones is on the [wlroots documentation](https://gitlab.freedesktop.org/wlroots/wlroots/-/blob/master/docs/env_vars.md).

### Specifying the primary graphics cards on wlroot based compositor

If your device has [Hybrid graphics](Hybrid_graphics.md) , then you can use `WLR_DRM_DEVICES` environment variable to specifies primary graphics cards according to the [wlroots documentation](https://gitlab.freedesktop.org/wlroots/wlroots/-/blob/master/docs/env_vars.md)

Example:

```
WLR_DRM_DEVICES='/dev/dri/card1:/dev/dri/card2:/dev/dri/card0'
```

### Remote display

- [wlroots0.18](https://aur.archlinux.org/packages/wlroots0.18/) (AUR) and [wlroots0.19](https://aur.archlinux.org/packages/wlroots0.19/) (AUR) (used by [sway](Sway.md)) offers a VNC backend via [wayvnc](https://archlinux.org/packages/?name=wayvnc) since version 0.10. RDP backend has been removed [\[15\]](https://github.com/swaywm/wlroots/releases/tag/0.10.0).
- [mutter](https://archlinux.org/packages/?name=mutter) has now remote desktop enabled at compile time, see [\[16\]](https://wiki.gnome.org/Projects/Mutter/RemoteDesktop) and [gnome-remote-desktop](https://archlinux.org/packages/?name=gnome-remote-desktop) for details.
- [krfb](https://archlinux.org/packages/?name=krfb) offers a VNC server for [kwin](https://archlinux.org/packages/?name=kwin). `krfb-virtualmonitor` can be used to set up another device as an extra monitor.
- There was a merge of FreeRDP into Weston in 2013, enabled via a compile flag. The [weston](https://archlinux.org/packages/?name=weston) package has it enabled since version 6.0.0.
- [waypipe](https://archlinux.org/packages/?name=waypipe) is a transparent proxy for Wayland applications, with a wrapper command to run over [SSH](Secure_Shell.md)
  - Here is an example for launching a remote KDE kcalc under Plasma:
  ```
  $ waypipe ssh example.local env QT_QPA_PLATFORM=wayland QT_QPA_PLATFORMTHEME=KDE dbus-launch kcalc
  ```

## Troubleshooting

First, make sure that your current session is running under Wayland instead of [X11](Xorg.md) (many compositors support both). This can be done by examining the `WAYLAND_DISPLAY` [environment variable](Environment_variables.md) (it should begin with `wayland-`), and/or checking that `XDG_SESSION_TYPE` is `wayland`.

For (possibly) application-related issues, consider also checking whether the application [is running under XWayland](Wayland.md#detect-xwayland-applications).

### Useful tools

- `wayland-info` from [wayland-utils](https://archlinux.org/packages/?name=wayland-utils): displays information about the current compositor.
- [wev](https://archlinux.org/packages/?name=wev): for debugging Wayland events on a Wayland window, analagous to the X11 tool [xev](Keyboard_input.md#identifying-keycodes-in-xorg).
- [wlopm](https://archlinux.org/packages/?name=wlopm): Wayland output power management for compositors that support the [wlr output power management protocol](https://wayland.app/protocols/wlr-output-power-management-unstable-v1).
- [wlr-randr](https://archlinux.org/packages/?name=wlr-randr): Manages outputs of Wayland compositors that support the [wlr output management protocol](https://wayland.app/protocols/wlr-output-management-unstable-v1).

### Color correction

See [Backlight#Color correction](Backlight.md#color-correction).

### GNOME: Slow motion, graphical glitches, and crashes

Gnome-shell users may experience display issues when they switch to Wayland from X. One of the root cause might be the `CLUTTER_PAINT=disable-clipped-redraws:disable-culling` set by yourself for Xorg-based gnome-shell. Just try to remove it from `/etc/environment` or other rc files to see if everything goes back to normal.

### Input grabbing in games, remote desktop and virtual machine windows

In contrast to Xorg, Wayland does not allow exclusive input device grabbing, also known as active or explicit grab (e.g. [keyboard](https://tronche.com/gui/x/xlib/input/XGrabKeyboard.html), [mouse](https://tronche.com/gui/x/xlib/input/XGrabPointer.html)), instead, it depends on the Wayland compositor to pass keyboard shortcuts and confine the pointer device to the application window.

This change in input grabbing breaks current applications' behavior, meaning:

- Hotkey combinations and modifiers will be caught by the compositor and will not be sent to remote desktop and virtual machine windows.
- The mouse pointer will not be restricted to the application's window which might cause a parallax effect where the location of the mouse pointer inside the window of the virtual machine or remote desktop is displaced from the host's mouse pointer.

Wayland solves this by adding protocol extensions for Wayland and Xwayland. Support for these extensions is needed to be added to the Wayland compositors. In the case of native Wayland clients, the used widget toolkits (e.g GTK, Qt) needs to support these extensions or the applications themselves if no widget toolkit is being used. In the case of Xorg applications, no changes in the applications or widget toolkits are needed as the Xwayland support is enough.

These extensions are already included in [wayland-protocols](https://archlinux.org/packages/?name=wayland-protocols), and supported by [xorg-xwayland](https://archlinux.org/packages/?name=xorg-xwayland).

The related extensions are:

- [Xwayland keyboard grabbing protocol](https://gitlab.freedesktop.org/wayland/wayland-protocols/-/blob/main/unstable/xwayland-keyboard-grab/xwayland-keyboard-grab-unstable-v1.xml)
- [Compositor shortcuts inhibit protocol](https://gitlab.freedesktop.org/wayland/wayland-protocols/-/blob/main/unstable/keyboard-shortcuts-inhibit/keyboard-shortcuts-inhibit-unstable-v1.xml)
- [Relative pointer protocol](https://gitlab.freedesktop.org/wayland/wayland-protocols/-/blob/main/unstable/relative-pointer/relative-pointer-unstable-v1.xml)
- [Pointer constraints protocol](https://gitlab.freedesktop.org/wayland/wayland-protocols/-/blob/main/unstable/pointer-constraints/pointer-constraints-unstable-v1.xml)

Supporting Wayland compositors:

- Mutter, [GNOME](GNOME.md)'s compositor [since release 3.28](https://bugzilla.gnome.org/show_bug.cgi?id=783342)
- wlroots supports relative-pointer and pointer-constraints
- Kwin
  - [KDE#X11 shortcuts conflict on Wayland](KDE/troubleshooting.md#x11-shortcuts-conflict-on-wayland)
  - [Keyboard shortcuts inhibit](https://invent.kde.org/plasma/kwin/-/blob/master/src/wayland/keyboard_shortcuts_inhibit_v1_interface.cpp)

Supporting widget toolkits:

- GTK since release 3.22.18.

### GTK themes not working

See <https://github.com/swaywm/sway/wiki/GTK-3-settings-on-Wayland>.

### Avoid loading NVIDIA modules

Add `__EGL_VENDOR_LIBRARY_FILENAMES=/usr/share/glvnd/egl_vendor.d/50_mesa.json` as [environment variable](Environment_variables.md) before launching a Wayland compositor like [sway](Sway.md).

### Magnifying/surface scaling

Screen magnifying is not solved yet, a pull request was merged mid-2022 [providing the protocol wp-surface-scale](https://gitlab.freedesktop.org/wayland/wayland-protocols/-/merge_requests/145).

### Wayland lag/stuttering since kernel 6.11.2 (AMD)

Until this issue is patched in future kernel releases, a workaround is to add `amdgpu.dcdebugmask=0x400` to the cmdline.

See: <https://community.frame.work/t/wayland-lag-stuttering-since-kernel-6-11-2/59422>

### Games / applications suspended when changing a virtual desktop

> **This article or section needs expansion.** **Reason:** Add more information and reference to upstream documentation here if found: the feature is elusive and seems poorly documented. (Discuss in [Talk:Wayland](https://wiki.archlinux.org/title/Talk:Wayland))

When changing workspace or using `Alt+Tab`, games (and possibly other graphical applications) are suspended, put in some weird state, and they (partially) stop. This includes VRR applications and applications with VSync turned on but is not limited to them only. Symptoms include things like audio dropping (partially) out, game not progressing, ping times rising high or network dropping out, but only if the game window is not in focus. This may only affect applications with VSync on.

It is possible some games can work around this issue by changing to a window, but some do not. This is extremely annoying in more complex games which require heavy usage of web browsing, documentation and 3rd party tools or if the gameplay is interrupted for some reason.

Possible workaround include setting environment variables `MESA_VK_WSI_PRESENT_MODE=immediate` and/or `vk_xwayland_wait_ready=false`, but setting these will break any VSync or VRR implementations.

## See also

- [Wayland documentation online](https://wayland.freedesktop.org/docs/html/)
- [Official repository](https://gitlab.freedesktop.org/wayland)
- [Fedora:How to debug Wayland problems](https://fedoraproject.org/wiki/How_to_debug_Wayland_problems)
- [We are Wayland now!](https://wearewaylandnow.com/) - An updated version of "Are we Wayland yet?"
- [Awesome Wayland projects](https://awesomeopensource.com/projects/wayland)
- [Cursor themes](Cursor_themes.md)
- [Arch Linux forum discussion](https://bbs.archlinux.org/viewtopic.php?id=107499)
- [i3 Migration Guide - Common X11 apps used on i3 with Wayland alternatives](https://github.com/swaywm/sway/wiki/i3-Migration-Guide#common-x11-apps-used-on-i3-with-wayland-alternatives)
- [Wayland Explorer - A better way to read Wayland documentation](https://wayland.app/protocols/)
- [How can I tell if an application is using XWayland](https://askubuntu.com/questions/1393618/how-can-i-tell-if-an-application-is-using-xwayland)
