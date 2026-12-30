---
title: "KDE: Configuration"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/KDE#Configuration"
license: "GFDL-1.3-or-later"
aliases: ["KDE4", "KWin"]
categories: ["KDE"]
revision: 888518
updated: "2026-10-22"
part_of: "KDE.md"
---

# KDE: Configuration

Most settings for KDE applications are stored in `~/.config/`. However, configuring KDE is primarily done through the **System Settings** application. It can be started from a terminal by executing `systemsettings`.

## Plasma desktop

### Display configuration

For configuring multiple displays, use the KDE System settings display module or the [kscreen](https://archlinux.org/packages/?name=kscreen) tool.

> **Tip:** You can toggle display mirroring or extended mode using the `Super+p` shortcut. This opens the display mode menu even when the Display Settings UI does not show these options, useful if KDE gets stuck in mirror mode.

### Themes

There are different types of KDE themes, varying by the scope of what they modify:

- [Global themes](https://store.kde.org/browse?cat=121), comprehensive packages that can include Plasma themes, application styles, colors, fonts, icons, cursors, splash screens, SDDM themes, and Konsole color schemes. Global themes can be applied with the `lookandfeeltool` command line tool.
- [Plasma themes](https://store.kde.org/browse?cat=104), modifying the look of Plasma panels and widgets. These often have a recommended accompanying Kvantum or Aurorae theme to complete the look.
- [Application styles](https://store.kde.org/browse?cat=421), modifying the look of programs.
- Application styles that use [theme engines](../Uniform_look_for_Qt_and_GTK_applications.md#theme-engines) such as [Kvantum](../Uniform_look_for_Qt_and_GTK_applications.md#gtk-themes-ported-to-kvantum), [QtCurve](../Qt.md#styles-in-qt-5) [\[1\]](https://store.kde.org/browse?cat=119), [QSvgStyle](https://github.com/DexterMagnific/QSvgStyle) [\[2\]](https://store.kde.org/browse?cat=622), and [Aurorae](https://store.kde.org/p/1167275/).
- [Icon themes](configuration.md#icon-themes), providing icons for applications, files, and actions.

For easy system-wide installation and updating, some themes are available in both the [official repositories](https://archlinux.org/packages/?sort=&q=kde+theme&maintainer=&flagged=) and the [AUR](https://aur.archlinux.org/packages?O=0&K=kde+theme).

Global themes can also be installed through *System Settings > Colors & Themes > Global Theme > Get New...*.

> **Warning:** Global themes are commonly provided by end users and not monitored. You should use extreme caution when downloading and applying global themes. They can run arbitrary code, and loss of user data has [occurred](https://discuss.kde.org/t/warning-global-themes-and-widgets-created-by-3rd-party-developers-for-plasma-can-and-will-run-arbitrary-code-you-are-encouraged-to-exercise-extreme-caution-when-using-these-products/12714).

> **Tip:**
> - For Qt5 applications, [plasma5-integration](https://archlinux.org/packages/?name=plasma5-integration) and a compatible theme such as [breeze5](https://archlinux.org/packages/?name=breeze5) (default Plasma theme) need to be installed in order for Qt5 applications such as [VLC](../VLC_media_player.md) to be themed on Plasma.
> - Install [plasma-sdk](https://archlinux.org/packages/?name=plasma-sdk) to be able to easily edit Plasma Themes, explore Icons, and test Plasma widgets; check out also [kde-development-environment-meta](https://archlinux.org/packages/?name=kde-development-environment-meta).

#### GTK application appearance

> **Tip:** For Qt and GTK theme consistency, see [Uniform look for Qt and GTK applications](../Uniform_look_for_Qt_and_GTK_applications.md).

The recommended theme for a pleasant appearance in GTK applications is [breeze-gtk](https://archlinux.org/packages/?name=breeze-gtk), a GTK theme designed to mimic the appearance of Plasma's Breeze theme. To configure it:

1. [Install](../Help/Reading.md#installation-of-packages) the [kde-gtk-config](https://archlinux.org/packages/?name=kde-gtk-config) package (also part of the [plasma](https://archlinux.org/groups/x86_64/plasma/) group).
2. Re-login into the user account or reboot.
3. Go to *System Settings > Colors & Themes > Application Style > Configure GNOME/GTK Application Style...*.
4. Select `Breeze` as the GTK theme.

> **Note:** Plasma automatically overwrites manual changes made to GTK configuration files (such as `~/.gtkrc-2.0` or `~/.config/gtk-3.0/settings.ini`) on every startup. There are multiple ways to avoid it:
> - Uninstall the [kde-gtk-config](https://archlinux.org/packages/?name=kde-gtk-config) package when you are done configuring it.
> - Make the files read-only (e.g., `chmod -w ~/.config/gtk-3.0/settings.ini`).
> - (Not recommended) Disable the *GNOME/GTK Settings synchronization service*. Despite the *Background services* KCM being hidden from the settings UI since Plasma 6.1.0 [\[3\]](https://invent.kde.org/plasma/plasma-desktop/-/merge_requests/2196), you can still access it via `kcmshell6 kcm_kded`.

### Faces

> **This article or section is out of date.** **Reason:** Plasma Login Manager is now the default display manager. (Discuss in [Talk:KDE](https://wiki.archlinux.org/title/Talk:KDE))

Plasma and [SDDM](../SDDM.md) will both use images found at `/var/lib/AccountsService/icons/` as users' avatars. To configure with a graphical interface, you can use *System Settings > Users*. The file corresponding to your username can be removed to restore the default avatar.

### Widgets

[Plasmoids](https://store.kde.org/browse?cat=705) are widgets for the Plasma desktop shell designed to enhance the functionality of the desktop; they can be found on the [AUR](https://aur.archlinux.org/packages?K=plasma6-applet).

Plasmoid scripts can also be installed by right-clicking onto a panel or the desktop and choosing *Enter Edit Mode > Add Widgets... > Get New Widgets... > Download New Plasma Widgets*. This will present a front-end for <https://store.kde.org/> that allows you to install, uninstall, or update third-party Plasmoid scripts with just one click.

### Sound applet in the system tray

[Install](../Help/Reading.md#installation-of-packages) [plasma-pa](https://archlinux.org/packages/?name=plasma-pa) or [kmix](https://archlinux.org/packages/?name=kmix) (start Kmix from the Application Launcher). [plasma-pa](https://archlinux.org/packages/?name=plasma-pa) is now installed by default with [plasma](https://archlinux.org/groups/x86_64/plasma/), no further configuration needed.

> **Note:** To adjust the [step size of volume increments/decrements](https://bugs.kde.org/show_bug.cgi?id=313579#c28), add e.g. `VolumePercentageStep=1` in the `[Global]` section of `~/.config/kmixrc`.

### Disable panel shadow

> **This article or section is being considered for removal.** **Reason:** The Plasma X11 session is no longer. This section only works on X11. (Discuss in [Talk:KDE](https://wiki.archlinux.org/title/Talk:KDE))

As the Plasma panel is on top of other windows, its shadow is drawn over them. [\[4\]](https://bbs.archlinux.org/viewtopic.php?pid=1228394#p1228394) To disable this behaviour without impacting other shadows, [install](../Help/Reading.md#installation-of-packages) [xorg-xprop](https://archlinux.org/packages/?name=xorg-xprop) and run:

```
$ xprop -remove _KDE_NET_WM_SHADOW
```

Then select the panel with the plus-sized cursor. [\[5\]](https://forum.kde.org/viewtopic.php%3Ff=285&t=121592.html) For automation, install [xorg-xwininfo](https://archlinux.org/packages/?name=xorg-xwininfo) and create the following script:

`/usr/local/bin/kde-no-shadow`
```
#!/bin/bash
for WID in $(xwininfo -root -tree | sed '/"plasmashell": ("plasmashell" "plasmashell")/!d; s/^  *\([^ ]*\) .*/\1/g'); do
   xprop -id $WID -remove _KDE_NET_WM_SHADOW
done
```

Make the script [executable](../Help/Reading.md#make-executable).

> **The factual accuracy of this article or section is disputed.** **Reason:** Autostarting does not work because the script starts too early (something like `sleep 5` may help but is unreliable). (Discuss in [Talk:KDE](https://wiki.archlinux.org/title/Talk:KDE))

The script can be run on login with *Add Login Script* in *Autostart*:

```
$ kcmshell6 autostart
```

### Display scaling / High DPI displays

See [HiDPI#KDE Plasma](../HiDPI.md#kde-plasma).

## Plasma Mobile

The [plasma-phone-settings](https://invent.kde.org/plasma-mobile/plasma-phone-settings) repository contains several recommended settings that can be applied globally (`/etc/xdg`) and/or per user (`~/.config`).

### Lock screen

`/etc/xdg/kscreenlockerrc` (or `~/.config/kscreenlockerrc`) locks the screen immediately after login. [\[6\]](https://invent.kde.org/plasma-mobile/plasma-phone-settings/-/blob/master/etc/xdg/kscreenlockerrc) This is useful in combination with [SDDM#Autologin](../SDDM.md#autologin).

`/etc/xdg/kscreenlockerrc`
```
[Daemon]
LockOnStart=true
```

## Virtual keyboard

To use a virtual keyboard in the Wayland session, install [plasma-keyboard](https://archlinux.org/packages/?name=plasma-keyboard) and enable it in *System Settings > Keyboard > Virtual Keyboard*.

If your device has a hardware keyboard, but you want to use the virtual keyboard, add the `KWIN_IM_SHOW_ALWAYS=1` [environment variable](../Environment_variables.md) to your Wayland session.

## Window decorations

[Window decorations](https://store.kde.org/browse/cat/114/) can be found in the [AUR](https://aur.archlinux.org/packages?K=kde+window+decoration).

They can be changed in *System Settings > Colors & Themes > Window Decorations*. There you can also directly download and install more themes with one click.

### Icon themes

Icon themes can be installed and changed on *System Settings > Colors & Themes > Icons*.

> **Note:** Although all modern Linux desktops share the same icon theme format, desktops like [GNOME](../GNOME.md) use fewer icons (esp. in menus and toolbars). Themes developed for such desktops usually lack icons required by Plasma and KDE applications. It is recommended to install Plasma-compatible icon themes instead.

> **Tip:** Since some icon themes do not inherit from the default icon theme, some icons may be missing. To inherit from the Breeze, add `breeze` to the `Inherits=` array in `/usr/share/icon/theme-name/index.theme`, for example: `Inherits=breeze,hicolor`. You need to reapply this patch after every update to the icon theme; consider using [Pacman hooks](https://wiki.archlinux.org/title/Pacman#Hooks) to automate the process.

## Space efficiency

The Plasma Netbook shell has been dropped from Plasma 5; see the following [KDE forum post](https://forum.kde.org/viewtopic.php%3Ff=289&t=126631.html#p335947). However, you can achieve something similar by editing the file `~/.config/kwinrc` adding `BorderlessMaximizedWindows=true` in the `[Windows]` section.

## Thumbnail generation

To allow thumbnail generation for media or document files on the desktop and in Dolphin, install [kdegraphics-thumbnailers](https://archlinux.org/packages/?name=kdegraphics-thumbnailers) and [ffmpegthumbs](https://archlinux.org/packages/?name=ffmpegthumbs).

Then enable the thumbnail categories for the desktop via *right click* on the *desktop background* > *Configure Desktop and Wallpaper...* > *Icons* > *Configure Preview Plugins...*.

In *Dolphin*, navigate to *Configure > Configure Dolphin... > Interface > Previews*.

## Night Light

Plasma provides a [Redshift](../Redshift.md)-like feature (working on both [Xorg](../Xorg.md) and [Wayland](../Wayland.md)) called Night Light. It makes the colors on the screen warmer to reduce eye strain at the time of your choosing. It can be enabled in *System Settings > Colors & Themes > Night Light*.

## Printing

> **Tip:** Use the [CUPS](../CUPS.md) web interface for faster configuration. Printers configured in this way can be used in KDE applications.

You can also configure printers in *System Settings > Printers*. To use this method, you must first install the following packages: [print-manager](https://archlinux.org/packages/?name=print-manager), [cups](https://archlinux.org/packages/?name=cups), [system-config-printer](https://archlinux.org/packages/?name=system-config-printer). See [CUPS#Configuration](../CUPS.md#configuration).

## Samba/Windows support

> **This article or section is a candidate for moving to [Dolphin](../Dolphin.md).** **Notes:** This seems to be specific to dolphin and not about KDE in general. (Discuss in [Talk:KDE](https://wiki.archlinux.org/title/Talk:KDE))

The Dolphin share functionality requires the package [kdenetwork-filesharing](https://archlinux.org/packages/?name=kdenetwork-filesharing) and usershares, which the stock `smb.conf` does not have enabled. Instructions to add them are in [Samba#Enable Usershares](../Samba.md#enable-usershares), after which sharing in Dolphin should work out of the box after restarting Samba.

Accessing Windows shares from Dolphin works out of the box. Use the path `smb://servername/share` to browse the files.

> **Tip:** Use `*` (asterisk) for both username and password when accessing a Windows share without authentication in Dolphin's prompt.

Unlike GTK file browsers, which utilize GVfs also for the launched program, opening files from Samba shares in Dolphin via KIO makes Plasma copy the whole file to the local system first with most programs (VLC is an exception). To workaround this, you can use a GTK-based file browser like [thunar](https://archlinux.org/packages/?name=thunar) with [gvfs](https://archlinux.org/packages/?name=gvfs) and [gvfs-smb](https://archlinux.org/packages/?name=gvfs-smb) (and [gnome-keyring](https://archlinux.org/packages/?name=gnome-keyring) for saving login credentials) to access SMB shares in a more able way.

Another possibility is to [mount](../File_systems.md#mount-a-file-system) a Samba share via [cifs-utils](https://archlinux.org/packages/?name=cifs-utils) to make it look to Plasma like if the SMB share was just a normal local folder and thus can be accessed normally. See [Samba#Manual mounting](../Samba.md#manual-mounting) and [Samba#Automatic mounting](../Samba.md#automatic-mounting).

A GUI solution is available with [samba-mounter-git](https://aur.archlinux.org/packages/samba-mounter-git/) (AUR), which offers basically the same functionality via an easy to use option located at *System Settings* > *Network Drivers*. However, it might break with new KDE Plasma versions.

## KDE Desktop activities

[KDE Desktop Activities](https://userbase.kde.org/Plasma#Activities) are special workspaces where you can select specific settings for each activity that apply only when you are using said activity.

## Power management

[Install](../Help/Reading.md#installation-of-packages) [powerdevil](https://archlinux.org/packages/?name=powerdevil) for an integrated Plasma power managing service. This service offers additional power saving features, monitor brightness control (if supported) and battery reporting, including peripheral devices.

> **Tip:** Integration with [power profiles](https://pointieststick.com/2021/07/23/this-week-in-kde-power-profiles-and-a-more-polished-kickoff/) requires the [power-profiles-daemon](../CPU_frequency_scaling.md#power-profiles-daemon) optional dependency.

> **The factual accuracy of this article or section is disputed.** **Reason:** Regarding the note below, it might be that the problem is the logind setting *LidSwitchIgnoreInhibited* which defaults to *yes*. [\[7\]](https://bbs.archlinux.org/viewtopic.php?pid=1649022#p1649022) (Discuss in [Talk:KDE](https://wiki.archlinux.org/title/Talk:KDE))

> **Note:** Power Devil may not [inhibit](../Power_management.md#power-managers) all logind settings (such as the lid close action for laptops). In these cases, the logind setting itself will need to be changed - see [Power management#ACPI events](../Power_management.md#acpi-events).

## Autostart

Plasma can autostart applications and run scripts on startup and shutdown. To autostart an application, navigate to *System Settings > Autostart* and add the program or shell script of your choice. For applications, a *.desktop* file will be created; for login scripts, a *.desktop* file launching the script will be created.

> **Note:**
> - Programs can be autostarted on login only, whilst shell scripts can also be run on shutdown or even before Plasma itself starts.
> - Shell scripts will only be run if they are marked [executable](../Help/Reading.md#make-executable).
> - Shell scripts previously placed in `~/.config/autostart-scripts/` will get [automatically migrated to .desktop files](https://invent.kde.org/plasma/plasma-workspace/-/merge_requests/736).

- Place [desktop entries](../Desktop_entries.md) (i.e. *.desktop* files) in the appropriate [XDG Autostart](../XDG_Autostart.md) directory.
- Place or symlink shell scripts in one of the following directories:
  - `~/.config/plasma-workspace/env/`: for executing scripts at login before launching Plasma.
  - `~/.config/plasma-workspace/shutdown/`: for executing scripts when Plasma exits.

See [official documentation](https://docs.kde.org/stable_kf6/en/plasma-workspace/kcontrol/autostart/index.html).

## Phonon

From [Wikipedia](https://en.wikipedia.org/wiki/Phonon_%28software%29):

Phonon is the multimedia API provided by KDE and is the standard abstraction for handling multimedia streams within KDE software and also used by several Qt applications.

Phonon was originally created to allow KDE and Qt software to be independent of any single multimedia framework such as GStreamer or xine and to provide a stable API for a major version's lifetime.

Phonon is being widely used within KDE for both audio (e.g., the system notifications or KDE audio applications) and video (e.g., the [Dolphin](../Dolphin.md) video thumbnails). It can use the following backends:

- [VLC](../VLC_media_player.md): [phonon-qt6-vlc](https://archlinux.org/packages/?name=phonon-qt6-vlc)
- [GStreamer](../GStreamer.md): [phonon-qt6-gstreamer-git](https://aur.archlinux.org/packages/phonon-qt6-gstreamer-git/) (AUR), see [GStreamer#Installation](../GStreamer.md#installation) for additional codec support
- [mpv](../Mpv.md): [phonon-qt6-mpv](https://aur.archlinux.org/packages/phonon-qt6-mpv/) (AUR)

KDE [recommends only the VLC backend](https://community.kde.org/Distributions/Packaging_Recommendations#Non-Plasma_packages), as the GStreamer backend is [unmaintained](https://invent.kde.org/libraries/phonon-gstreamer/-/issues/1).

> **Note:**
> - Multiple backends can be installed at once and prioritized via the *phononsettings* application.
> - According to the [KDE forums](https://forum.kde.org/viewtopic.php%3Ff=250&t=126476.html#p335080), the VLC backend lacks support for [ReplayGain](https://en.wikipedia.org/wiki/ReplayGain).
> - If using the VLC backend, you may experience crashes every time Plasma wants to send you an audible warning and in quite a number of other cases as well [\[8\]](https://forum.kde.org/viewtopic.php%3Ff=289&t=135956.html). A possible fix is to rebuild the VLC plugins cache:
> ```
> # /usr/lib/vlc/vlc-cache-gen /usr/lib/vlc/plugins
> ```

## Backup and restore

Plasma stores personalized desktop settings as configuration files in the [XDG_CONFIG_HOME](../XDG_Base_Directory/specification.md) folder. Use the [detail of configuration files](https://github.com/shalva97/kde-configuration-files) to select and choose a [method of backup and restore](https://www.addictivetips.com/ubuntu-linux-tips/backup-kde-plasma-5-desktop-linux/).

## systemd startup

Plasma uses a [systemd user](../Systemd/User.md) instance to launch and manage all the Plasma services. This is the default startup method since Plasma 5.25, but can be [disabled to use boot scripts instead](https://invent.kde.org/plasma/plasma-workspace/-/wikis/Plasma-and-the-systemd-boot) with the following command (however this may stop working in a future release):

```
$ kwriteconfig6 --file startkderc --group General --key systemdBoot false
```

More details about the implementation can be read in [Edmundson's blog: Plasma and the systemd startup](https://blog.davidedmundson.co.uk/blog/plasma-and-the-systemd-startup/).

## Spell checking

KDE applications use [sonnet](https://archlinux.org/packages/?name=sonnet) for spell checking. See its optional dependencies for the supported [spell checkers](../Language_checking.md).

Configure it in *System Settings > Spell Check*.

## Running KWin Wayland on NVIDIA

See <https://community.kde.org/Plasma/Wayland/Nvidia>.
