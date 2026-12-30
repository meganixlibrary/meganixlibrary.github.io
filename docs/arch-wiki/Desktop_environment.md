---
title: "Desktop environment"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Desktop_environment"
license: "GFDL-1.3-or-later"
aliases: ["Desktop environments"]
categories: ["Desktop environments", "Lists of software"]
revision: 886061
updated: "2026-09-23"
---

# Desktop environment

**Related articles**

- [Comparison of desktop environments](Comparison_of_desktop_environments.md)
- [Category:Freedesktop.org](Category/Freedesktop.org.md)
- [Window manager](Window_manager.md)

A [desktop environment](https://en.wikipedia.org/wiki/Desktop_environment) (DE) is an implementation of the [desktop metaphor](https://en.wikipedia.org/wiki/Desktop_metaphor) made of a bundle of programs, which share a common [graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) (GUI).

A desktop environment bundles together a variety of components to provide common graphical user interface elements such as icons, toolbars, wallpapers, and desktop widgets. Additionally, most desktop environments include a set of integrated applications and utilities. Most importantly, desktop environments provide their own window manager, which can however usually be replaced with another compatible one.

The user is free to configure their GUI environment in any number of ways. Desktop environments simply provide a complete and convenient means of accomplishing this task. Note that users are free to mix-and-match applications from multiple desktop environments. For example, a [Plasma](https://en.wikipedia.org/wiki/KDE_Plasma) user may install and run [GNOME](GNOME.md) applications such as the [Epiphany](GNOME/Web.md) web browser, should they prefer it over [KDE](KDE.md) [Konqueror](https://en.wikipedia.org/wiki/Konqueror) web browser. One drawback of this approach is that many applications provided by desktop environment projects rely heavily upon the libraries underlying the respective desktop environment. As a result, installing applications from a range of desktop environments will require installation of a larger number of dependencies. Users seeking to conserve disk space often avoid such mixed environments, or choose alternatives which do depend on only few external libraries.

Furthermore, applications provided by desktop environments tend to integrate better with their native environments. Superficially, mixing environments with different widget toolkits will result in visual discrepancies (that is, interfaces will use different icons and widget styles). In terms of usability, mixed environments may not behave similarly (e.g. single-clicking versus double-clicking icons; drag-and-drop functionality) potentially causing confusion or unexpected behavior.

## List of desktop environments

### Officially supported

- **[Budgie](Budgie.md)** — Budgie is a desktop environment designed with the modern user in mind, it focuses on simplicity and elegance.
  <https://buddiesofbudgie.org/> || [budgie](https://archlinux.org/groups/x86_64/budgie/)

- **[Cinnamon](Cinnamon.md)** — Cinnamon strives to provide a traditional user experience. Cinnamon is a fork of GNOME 3.
  <https://github.com/linuxmint/Cinnamon> || [cinnamon](https://archlinux.org/packages/?name=cinnamon)

- **[COSMIC](COSMIC.md)** — COSMIC is a [Rust](Rust.md) based desktop environment created by System76 for Pop! OS, inspired by highly customized GNOME.
  <https://system76.com/cosmic> || [cosmic](https://archlinux.org/groups/x86_64/cosmic/)

- **[Deepin](Deepin_Desktop_Environment.md)** — Deepin desktop interface and applications feature an intuitive and elegant design. Moving around, sharing and searching etc. has become simply a joyful experience.
  <https://www.deepin.org/> || [deepin](https://archlinux.org/groups/x86_64/deepin/)

- **[Enlightenment](Enlightenment.md)** — The Enlightenment desktop shell provides an efficient window manager based on the Enlightenment Foundation Libraries along with other essential desktop components like a file manager, desktop icons and widgets. It supports themes, while still being capable of performing on older hardware or embedded devices.
  <https://www.enlightenment.org/> || [enlightenment](https://archlinux.org/packages/?name=enlightenment)

- **[GNOME](GNOME.md)** — The GNOME desktop environment is an attractive and intuitive desktop with both a modern (*GNOME*) and a classic (*GNOME Classic*) session.
  <https://www.gnome.org/> || [gnome](https://archlinux.org/groups/x86_64/gnome/)

- **[GNOME Flashback](GNOME/Flashback.md)** — GNOME Flashback is a shell for GNOME 3 which was initially called GNOME fallback mode. The desktop layout and the underlying technology is similar to GNOME 2.
  <https://wiki.gnome.org/Projects/GnomeFlashback> || [gnome-flashback](https://archlinux.org/packages/?name=gnome-flashback)

- **[KDE Plasma](KDE/installation.md#plasma)** — The KDE Plasma desktop environment is a familiar working environment. Plasma offers all the tools required for a modern desktop computing experience so you can be productive right from the start.
  <https://www.kde.org/plasma-desktop> || [plasma](https://archlinux.org/groups/x86_64/plasma/)

- **[KDE Plasma Mobile](KDE/installation.md#plasma-mobile)** — Plasma Mobile is a mobile focused desktop environment built on the KDE Plasma stack and [Wayland](Wayland.md).
  <https://plasma-mobile.org/> || [plasma-mobile](https://archlinux.org/packages/?name=plasma-mobile)

- **[LXDE](LXDE.md)** — The Lightweight X11 Desktop Environment is a fast and energy-saving desktop environment. It comes with a modern interface, multi-language support, standard keyboard short cuts and additional features like tabbed file browsing. Fundamentally designed to be lightweight, LXDE strives to be less CPU and RAM intensive than other environments.
  <http://www.lxde.org/> || [lxde](https://archlinux.org/groups/x86_64/lxde/)

- **[LXQt](LXQt.md)** — LXQt is the Qt port of LXDE, the Lightweight Desktop Environment. It is the product of the merge between the LXDE-Qt and the Razor-qt projects: A lightweight, modular, blazing-fast and user-friendly desktop environment.
  <https://lxqt-project.org/> || [lxqt](https://archlinux.org/groups/x86_64/lxqt/)

- **[MATE](MATE.md)** — Mate provides an intuitive and attractive desktop to Linux users using traditional metaphors. MATE started as a fork of GNOME 2, but now uses GTK 3.
  <https://mate-desktop.org/> || [mate](https://archlinux.org/groups/x86_64/mate/)

- **[Pantheon](Pantheon.md)** — Pantheon is the default desktop environment originally created for the elementary OS distribution. It is written from scratch using Vala and the GTK3 toolkit. With regards to usability and appearance, the desktop has some similarities with GNOME Shell and macOS.
  <https://elementary.io/> || [pantheon](https://archlinux.org/groups/x86_64/pantheon/)

- **Phosh** — Phosh is a [Wayland](Wayland.md) shell user interface based on GNOME, useful on mobile devices.
  <https://gitlab.gnome.org/World/Phosh/phosh> || [phosh](https://archlinux.org/packages/?name=phosh)

- **[Sugar](Sugar.md)** — The Sugar Learning Platform is a computer environment composed of Activities designed to help children from 5 to 12 years of age learn together through rich-media expression. Sugar is the core component of a worldwide effort to provide every child with the opportunity for a quality education — it is currently used by nearly one-million children worldwide speaking 25 languages in over 40 countries. Sugar provides the means to help people lead fulfilling lives through access to a quality education that is currently missed by so many.
  <https://sugarlabs.org/> || [sugar](https://archlinux.org/packages/?name=sugar) + [sugar-fructose](https://archlinux.org/groups/x86_64/sugar-fructose/)

- **[Xfce](Xfce.md)** — Xfce embodies the traditional [UNIX philosophy](https://en.wikipedia.org/wiki/UNIX_philosophy) of modularity and re-usability. It consists of a number of components that provide the full functionality one can expect of a modern desktop environment, while remaining relatively light. They are packaged separately and you can pick among the available packages to create the optimal personal working environment.
  <https://xfce.org/> || [xfce4](https://archlinux.org/groups/x86_64/xfce4/)

### Unofficially supported

- **[CDE](Common_Desktop_Environment.md)** — The Common Desktop Environment is a desktop environment for Unix and OpenVMS, based on the Motif widget toolkit. It was part of the UNIX98 Workstation Product Standard, and was long the "classic" Unix desktop associated with commercial Unix workstations. Despite being a legacy environment, it is still kept alive with support for Linux systems as well.
  <https://sourceforge.net/projects/cdesktopenv/> || [cdesktopenv](https://aur.archlinux.org/packages/cdesktopenv/) (AUR)

- **[Cutefish](Cutefish.md)** — Cutefish is a desktop environment that has a focus on simplicity, beauty, and practicality. It is written using the Qt 5 framework to provide a simple, universal look and feel.
  <https://cutefish-ubuntu.github.io> || [cutefish-meta](https://aur.archlinux.org/packages/cutefish-meta/) (AUR)

- **Lumina** — Lumina is a lightweight desktop environment written in Qt 5 for FreeBSD that uses Fluxbox for window management.
  <https://lumina-desktop.org/> || [lumina-desktop](https://aur.archlinux.org/packages/lumina-desktop/) (AUR)

- **Orbitiny** — Orbitiny Desktop is a desktop environment for X11-based Linux operating systems using Qt 5. It is intended to be portable, modular and functional.
  <https://orbitiny.com> || [orbitiny-desktop-bin](https://aur.archlinux.org/packages/orbitiny-desktop-bin/) (AUR)

- **PaperDE** — Desktop environment built on top of Qt 6 and Wayfire.
  <https://cubocore.gitlab.io/paperde.html> || [paperde](https://aur.archlinux.org/packages/paperde/) (AUR)

- **[SonicDE](SonicDE.md)** — SonicDE is an X11-focused desktop environment based on forked KDE Plasma components. It includes `sonic-win`, an X11 window manager and compositor derived from KWin/X11, and aims to preserve KDE/Plasma's X11 desktop path.
  <https://sonicde.org/> || [sonicde-meta](https://aur.archlinux.org/packages/sonicde-meta/) (AUR)

- **theDesk** — theDesk is a desktop environment that tries to be as transparent as possible. It uses Qt 6 as its widget toolkit and KWin as its window manager.
  <https://vicr123.com/projects/thedesk/> || [thedesk](https://aur.archlinux.org/packages/thedesk/) (AUR)

- **[Trinity](Trinity.md)** — The Trinity Desktop Environment (TDE) project is a computer desktop environment for Unix-like operating systems with a primary goal of retaining the overall KDE 3.5 computing style.
  <https://www.trinitydesktop.org/> || See [Trinity](Trinity.md)

## Custom window manager

Some desktop environments running in Xorg support using a non-default window manager, such as i3.

- [LXDE#Use a different window manager](LXDE.md#use-a-different-window-manager)
- [LXQt#Use a different window manager](LXQt.md#use-a-different-window-manager)
- [MATE#Use a different window manager](MATE.md#use-a-different-window-manager)
- [Plasma#Use a different window manager](KDE/tips-and-tricks.md#use-a-different-window-manager)
- [Xfce#Use a different window manager](Xfce.md#use-a-different-window-manager)

## Custom environments

Desktop environments represent the simplest means of installing a *complete* graphical environment. However, users are free to build and customize their graphical environment in any number of ways if none of the popular desktop environments meet their requirements. Generally, building a custom environment involves selection of a suitable [window manager](Window_manager.md) or [compositor](Wayland.md#compositors), a [taskbar](List_of_applications/Other/desktop-environments.md#taskbars) and a number of applications (a minimalist selection usually includes a [terminal emulator](List_of_applications/Utilities/terminal.md#terminal-emulators), [file manager](List_of_applications/Utilities/files.md#file-managers), and [text editor](List_of_applications/Documents/text-editors.md)).

Other components usually provided by desktop environments are:

- [Application launcher](List_of_applications/Other/desktop-environments.md#application-launchers)
- [Audio control](List_of_applications/Multimedia/audio/volume-control.md)
- [Backlight control](Backlight.md#backlight-utilities)
- [Compositor](Compositor.md)
- [Default applications](XDG_MIME_Applications.md#mimeappslist)
- [Display manager](Display_manager.md#list-of-display-managers)
- [Logout dialogue](List_of_applications/Other/desktop-environments.md#logout-ui)
- [Media control](MPRIS.md#control-utilities)
- [Notification daemon](Desktop_notifications.md#standalone)
- [Polkit authentication agent](Polkit.md#authentication-agents)
- [Power management](Power_management.md)
- [Screen capture](Screen_capture.md)
- [Screen locker](List_of_applications/Security.md#screen-lockers)
- [Screen temperature](Backlight.md#color-correction)
- [Wallpaper setter](List_of_applications/Other/desktop-environments.md#wallpaper-setters)
