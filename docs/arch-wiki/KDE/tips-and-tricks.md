---
title: "KDE: Tips and tricks"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/KDE#Tips_and_tricks"
license: "GFDL-1.3-or-later"
aliases: ["KDE4", "KWin"]
categories: ["KDE"]
revision: 888518
updated: "2026-10-22"
part_of: "KDE.md"
---

# KDE: Tips and tricks

## Use a different window manager

> **This article or section is being considered for removal.** **Reason:** Only relevant for the X11 session which no longer exists. (Discuss in [Talk:KDE](https://wiki.archlinux.org/title/Talk:KDE))

It is possible to use a window manager other than KWin with Plasma. This allows you to combine the functionality of the KDE desktop with the utility of a [tiling window manager](../Window_manager.md#tiling-window-managers), which may be more fleshed out than KWin tiling scripts.

The component chooser settings in Plasma [no longer allows changing the window manager](https://github.com/KDE/plasma-desktop/commit/2f83a4434a888cd17b03af1f9925cbb054256ade), but you are still able to swap KWin via other methods.

> **Note:** When replacing Kwin with a window manager that does not provide a compositor (such as Openbox), any desktop compositing effects, e.g., transparency, will be lost. In this case, install and run a separate Composite manager to provide the effects, such as [Xcompmgr](../Xcompmgr.md) or [picom](../Picom.md).

### Replacing KWin service

Since KDE 5.25, [Plasma's systemd-based startup](https://blog.davidedmundson.co.uk/blog/plasma-and-the-systemd-startup/) is enabled by default.

To replace KWin in this startup, you must first [mask](../Help/Reading.md#control-of-systemd-units) the `plasma-kwin_x11.service` for the current user to prevent it from starting.

Then, [create](../Help/Reading.md#append-add-create-edit) a new systemd [user unit](../Systemd/User.md) to start your preferred WM [\[10\]](https://bugs.kde.org/show_bug.cgi?id=439481#c2):

`~/.config/systemd/user/plasma-custom-wm.service`
```
[Install]
WantedBy=plasma-workspace.target

[Unit]
Description=Plasma Custom Window Manager
Before=plasma-workspace.target

[Service]
ExecStart=/path/to/other/wm
Slice=session.slice
Restart=on-failure
```

To use it, do (as [user units](../Systemd/User.md)) a [daemon-reload](../Help/Reading.md#control-of-systemd-units), make sure you have [masked](../Help/Reading.md#control-of-systemd-units) `plasma-kwin_x11.service` then [enable](../Help/Reading.md#control-of-systemd-units) the newly created `plasma-custom-wm.service`.

> **Note:** When using the i3 window manager with Plasma, it may be necessary to manually set dialogs to open in floating mode in order for them to correctly appear. For more information, see [i3#Correct handling of floating dialogs](../I3.md#correct-handling-of-floating-dialogs).

### Using script-based boot and KDEWM

Plasma's script-based boot is used by disabling [#systemd startup](configuration.md#systemd-startup). If you have done so, you can change the window manager by setting the `KDEWM` [environment variable](../Environment_variables.md) before Plasma is invoked.

#### System-wide

> **This article or section is a candidate for merging with [Environment variables#Globally](../Environment_variables.md#globally).** **Notes:** This technique should be moved into a new section there (2.1.3: Using Xsession), and then this section merged with the previous one. (Discuss in [Talk:KDE](https://wiki.archlinux.org/title/Talk:KDE))

If you have root access, you can also add an XSession that will be available to all users as an option on the login screen.

First, create a script with execution permissions as follows:

`/usr/local/bin/plasma-i3.sh`
```
#!/bin/sh
export KDEWM=/usr/bin/i3
/usr/bin/startplasma-x11
```

Replace `/usr/bin/i3` with the path to your preferred WM. Ensure the path is correctly set. If KDE is unable to start the window manager, the session will fail and the user will be returned to the login screen.

Then, to add an XSession, add a file in `/usr/share/xsessions/` with the following content:

`/usr/share/xsessions/plasma-i3.desktop`
```
[Desktop Entry]
Type=XSession
Exec=/usr/local/bin/plasma-i3.sh
DesktopNames=KDE
Name=Plasma (i3)
Comment=KDE Plasma with i3 as the WM
```

## KWin tiling window scripts

A list of KWin extensions that can be used to make KDE behave more like a [tiling window manager](../Window_manager.md#tiling-window-managers).

- **Kröhnkite** — A dynamic tiling extension inspired by dwm.
  <https://codeberg.org/anametologin/Krohnkite> || [kwin-scripts-krohnkite](https://aur.archlinux.org/packages/kwin-scripts-krohnkite/) (AUR)

- **KZones** — A script that mimics the behavior of Microsoft PowerToys and Windows 11 snap layouts.
  <https://github.com/gerritdevriese/kzones> || [kwin-scripts-kzones](https://aur.archlinux.org/packages/kwin-scripts-kzones/) (AUR)

- **PlasmaZones** — Zone-based window tiling for KDE Plasma built on the [Phosphor library suite](https://phosphor-works.github.io/libraries/)
  <https://github.com/fuddlesworth/PlasmaZones> || [plasmazones-bin](https://aur.archlinux.org/packages/plasmazones-bin/) (AUR)

- **Polonium** — Auto-tile manager inspired by [Bismuth](https://github.com/Bismuth-Forge/bismuth)
  <https://github.com/zeroxoneafour/polonium> || [kwin-polonium](https://aur.archlinux.org/packages/kwin-polonium/) (AUR)

## KWin debug console

KWin has a [built-in debug console](https://blog.broulik.de/2025/10/little-kwin-helpers/) for inspecting runtime properties such as surfaces, input events, and clipboard contents. It can be started from KRunner (*Open KWin debug console*) or from your terminal by running:

```
$ qdbus6 org.kde.KWin /KWin org.kde.KWin.showDebugConsole
```

## Configuring monitor resolution / multiple monitors

To enable display resolution management and multiple monitors in Plasma, install [kscreen](https://archlinux.org/packages/?name=kscreen). This provides additional options to *System Settings > Display & Monitor*.

## Configuring ICC profiles

Color management is handled by the compositor, i.e. KWin for Plasma. No additional package is required: the color profile can be configured per monitor in *System Settings > Display & Monitor > Color Profile*.

## HDR

HDR support only works in a Wayland session. *System Settings > Display & Monitor > High Dynamic Range > Enable HDR*.

For more information on displaying HDR content, see [HDR monitor support](https://wiki.archlinux.org/title/HDR_monitor_support). Development details about HDR in Plasma can be found on [Xaver Hugl's blog posts](https://zamundaaa.github.io/).

When enabling HDR mode in KDE Plasma, SDR content can appear extremely dark, sometimes making the screen nearly **unreadable**. To address this, KDE provides two key sliders in display settings: *Maximum SDR Brightness*, which adjusts the brightness mapping for SDR content in HDR mode, and *Brightness* which controls the overall display backlight or **luminance**.

## Disable opening application launcher with Super key (Windows key)

To disable this feature, you currently have to edit the `kwinrc` config file and set the `Meta` key under `ModifierOnlyShortcuts` to an empty string:

`$XDG_CONFIG_HOME/kwinrc`
```
[ModifierOnlyShortcuts]
Meta=
```

Alternatively, you can also run the following command:

```
$ kwriteconfig6 --file kwinrc --group ModifierOnlyShortcuts --key Meta ""
```

## Disable bookmarks showing in application menu

With the Plasma Browser integration installed, KDE will show bookmarks in the application launcher.

To disable this feature, go to *System Settings > Search > Plasma Search* and uncheck *Bookmarks*.

## IBus Integration

[IBus](../IBus.md) is an [input method framework](../Input_method.md#input-method-framework) and can be integrated into KDE. See [IBus#Integration](../IBus.md#integration) for details.

Using [IBus](../IBus.md) may be required when using KDE on [Wayland](../Wayland.md) to offer accented characters and dead keys support [\[11\]](https://bugs.kde.org/show_bug.cgi?id=411729).

## Enable hotspot in plasma-nm

See [NetworkManager#Sharing internet connection over Wi-Fi](../NetworkManager/tips-and-tricks.md#sharing-internet-connection-over-wi-fi).

## Restore previous saved session

If you have *System Settings > Session > Desktop Session > Session Restore > On login, launch apps that were open: On last logout* (default) selected, ksmserver (KDE's session manager) will automatically save/load all open applications to/from `~/.config/ksmserverrc` on logout/login.

> **Note:** Currently, native Wayland windows cannot be restored. See [Wayland Showstoppers](https://community.kde.org/Plasma/Wayland_Showstoppers) for the current state of development.

## Receive local mail in KMail

If you have set up local mail delivery with a [mail server](../Mail_server.md) that uses the [Maildir](https://en.wikipedia.org/wiki/Maildir) format, you may want to receive this mail in KMail. To do so, you can reuse KMail's default receiving account, "Local Folders" that stores mail in `~/.local/share/local-mail/`.

Symlink the `~/Maildir` directory (where Maildir format mail is commonly delivered) to the Local Folders' inbox:

```
$ ln -s .local/share/local-mail/inbox ~/Maildir
```

Alternatively, add a new receiving account with the type *Maildir* and set `~/Maildir` as its directory.

## Configure Plasma for all users

Edit `config/main.xml` files in the `/usr/share/plasma`. For example, to configure the Application Launcher for all users, edit `/usr/share/plasma/plasmoids/org.kde.plasma.kickoff/contents/config/main.xml`. To prevent the files from being overwritten with package updates, add the files to [Pacman's NoUpgrade](https://wiki.archlinux.org/title/Pacman#Skip_file_from_being_upgraded)

## Disable sleep completely

See [Power management/Suspend and hibernate#Disable sleep completely](../Power_management/Suspend_and_hibernate.md#disable-sleep-completely).

## Using window rules

Kwin has the ability to specify rules for specific windows/applications. For example, you can force enable the window titlebar even if the application developer decided that there should not be one. You can set such rules as specific starting positions, sizes, minimizing states, keeping above/below others and so on.

To create a rule, you can press `Alt+F3` when the window of interest is in focus. Then, in *More Actions > Configure special application/window settings*, you can set the desired property. A list of created rules is available from *System Settings > Window Management > Window Rules*.

## Mount network shares in fixed location

By default KDE mount manager ([kio-fuse](https://archlinux.org/packages/?name=kio-fuse)) will mount network shares to `${XDG_RUNTIME_DIR}/kio-fuse-6-char-random-string`.

Create a directory, e.g. `mnt_kio` in your home directory:

```
$ mkdir ~/mnt_kio
```

Override default `kio-fuse.service` using a [drop-in file](../Systemd.md#drop-in-files):

`~/.config/systemd/user/kio-fuse.service.d/mountpoint.conf`
```
[Service]
ExecStart=
ExecStart=/usr/lib/kio-fuse -f %h/mnt_kio
```

Now if you mount your network shares via dbus or by opening some file from a remote share in Dolphin:

```
$ dbus-send --session --print-reply --type=method_call \
          --dest=org.kde.KIOFuse \
                 /org/kde/KIOFuse \
                 org.kde.KIOFuse.VFS.mountUrl "smb://etcetc"
```

They will be mounted to `~/mnt_kio`.

## Locally Integrated Menu

To have the menu bar integrated with the title bar, install [material-kwin-decoration-git](https://aur.archlinux.org/packages/material-kwin-decoration-git/) (AUR) from the AUR, then in System Settings > Window Decorations, select 'Material' and add the Application Menu button to the title bar (preferably as second from the left).

## Pre-authorize remote control on Wayland

Xdg-desktop-portal-kde has support for remote input from a remote desktop session, a virtual KVM switch, kde-connect, emulated devices like a controller using Steam Input, etc. This authorization is lost after the application or the desktop portal is restarted, which causes the "Remote control requested" window to pop up every time and makes unattended access impossible.

As of plasma version 6.3, a permission system was [implemented](https://invent.kde.org/plasma/xdg-desktop-portal-kde/-/merge_requests/326), which allows to pre-authorize applications. Currently, the permission API is only available through the [flatpak](https://archlinux.org/packages/?name=flatpak) CLI, although applications do not need to run as a flatpak to be able to get pre-authorized.

As per [the upstream docs](https://develop.kde.org/docs/administration/portal-permissions/) and `flatpak-permission-set` man pages, you need to figure out if the application you want to authorize sets an application ID or not. If started through a runner like [KRunner](../KRunner.md), it gets set by plasma and is usually the filename of the `.desktop`-file under `/usr/share/applications`.

For example, to pre-authorize a virtual KVM switch like [lan-mouse](https://archlinux.org/packages/?name=lan-mouse), you would do:

```
$ flatpak permission-set kde-authorized remote-desktop de.feschbar.LanMouse yes
```

If you start it as a daemon in a [systemd user-unit](../Systemd/User.md), you should use the name of that unit instead:

```
$ flatpak permission-set kde-authorized remote-desktop lan-mouse yes
```

If you application does not set an ID, you can leave that field empty:

```
$ flatpak permission-set kde-authorized remote-desktop "" yes
```

## Ambient Light Sensor

[Starting with Plasma 6.6.0](https://blogs.kde.org/2025/12/20/this-week-in-plasma-ambient-light-sensor-support/), the screen brightness can be controlled automatically by an Ambient Light Sensor if your device is equipped with one.

To enable this feature, [iio-sensor-proxy](https://archlinux.org/packages/?name=iio-sensor-proxy) needs to be installed, which is an optional dependency of [qt6-sensors](https://archlinux.org/packages/?name=qt6-sensors) and hence not installed by default. This enables the `iio-sensor-proxy.service` and after restarting the Plasma session, the option "Automatically adapt to environment" will show up in Plasma Display Configuration.

Internally, this feature uses a brightness curve, which is adapted automatically according to brightness settings by the user.
