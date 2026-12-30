---
title: "KDE: Troubleshooting"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/KDE#Troubleshooting"
license: "GFDL-1.3-or-later"
aliases: ["KDE4", "KWin"]
categories: ["KDE"]
revision: 888518
updated: "2026-10-22"
part_of: "KDE.md"
---

# KDE: Troubleshooting

## KDE applications fail to start in GNOME after upgrade to KDE 6

Wayland is used by default for KDE 6 applications, and the KDE applications fail to work under GNOME Wayland (and potentially other DEs/WMs) in this scenario. This can be fixed by setting the `QT_QPA_PLATFORM=xcb` [environment variable](../Environment_variables.md).

This is a workaround for KDE bugs and not a problem with Wayland itself.

## KDE icons missing after upgrade to KDE 6

After the last upgrade to KDE 6, you may notice issues with all of the KDE icons not displaying. Newly created accounts showed them just fine.

The issue for this is that the theme got lost while upgrading and had to be reassigned manually. For this, go to *System Settings > Colors & Themes > Icons* and select the theme you would like to use for the icons again.

## qt5ct and kvantum bugs after upgrade

> **This article or section is out of date.** **Reason:** This was added 2021-02-15: the "latest update" is one year old. Is this fixed? (Discuss in [Talk:KDE](https://wiki.archlinux.org/title/Talk:KDE))

The latest update might cause incompatibility. HiDPI scaling that made some interfaces too big for your screen, some icons missing or not able to be displayed, and missing panels or widgets.

Try to remove [qt5ct](https://archlinux.org/packages/?name=qt5ct) and [kvantum](https://archlinux.org/packages/?name=kvantum) related packages, then apply the default global Plasma theme. If the problem persists, try clearing all your KDE configuration and reinstalling [plasma](https://archlinux.org/groups/x86_64/plasma/) to overwrite the configuration. Be sure to check HiDPI scaling in KDE system settings as well.

## Fonts are huge or seem disproportionate

Try to force font DPI to `96` in *System Settings > Text & Fonts > Fonts*.

If that does not work, try setting the DPI directly in your Xorg configuration as documented in [Xorg#Setting DPI manually](../Xorg.md#setting-dpi-manually).

## Configuration related

Many problems in KDE are related to its configuration.

### Plasma desktop behaves strangely

Plasma problems are usually caused by unstable *Plasma widgets* (colloquially called *plasmoids*) or *Plasma themes*. First, find which was the last widget or theme you had installed and disable or uninstall it.

So, if your desktop suddenly exhibits "locking up", this is likely caused by a faulty installed widget. If you cannot remember which widget you installed before the problem began (sometimes it can be an irregular problem), try to track it down by removing each widget until the problem ceases. Then you can uninstall the widget and file a bug report on the [KDE bug tracker](https://bugs.kde.org/) **only if it is an official widget**. If it is not, it is recommended to find the entry on the [KDE Store](https://store.kde.org/) and inform the developer of that widget about the problem (detailing steps to reproduce, etc.).

If you cannot find the problem, but you do not want *all* the settings to be lost, navigate to `~/.config/` and run the following command:

```
$ for j in plasma*; do mv -- "$j" "${j%}.bak"; done
```

This command will rename **all** Plasma-related configuration files to *\*.bak* (e.g. `plasmarc.bak`) of your user and when you log in again to Plasma, you will have the default settings back. To undo that action, remove the *.bak* file extension. If you already have *\*.bak* files, rename, move, or delete them first. It is highly recommended that you create regular backups anyway. See [Synchronization and backup programs](../Synchronization_and_backup_programs.md) for a list of possible solutions.

### Clean cache to resolve upgrade problems

The [problem](https://bbs.archlinux.org/viewtopic.php?id=135301) may be caused by an old cache. Sometimes, after an upgrade, the old cache might introduce strange, hard-to-debug behaviour such as unkillable shells, hangs when changing various settings, Ark being unable to extract archives, or Amarok not recognizing any of your music. This solution can also resolve problems with KDE and Qt applications looking bad after an update.

Rebuild the cache using the following commands:

```
$ rm ~/.config/Trolltech.conf
$ kbuildsycoca6 --noincremental
```

Optionally, empty the `~/.cache/` folder contents; however, this will also clear the cache of other applications:

```
$ rm -rf ~/.cache/*
```

Sometimes, empty the `~/.cache/` folder does not work; for example, if you encountered the following error:

```
kf.service.sycoca: The menu spec file ( "" ) contains a Layout or DefaultLayout tag without the mandatory Merge tag inside. Please fix it. 
```

It might be something related to outdated configuration files. In the above case, moving `~/.config/menus/` folder away may fix the issue. In other cases, trying to move each file out of `~/.config/menus/` folder could be a good way to check what triggers the error.

### Plasma desktop does not respect locale/language settings

Plasma desktop may use different settings than you set at KDE System Settings panel, or in `locale.conf` (per [Locale#Variables](../Locale.md#variables)). The first thing to do is log out and log in after removing `~/.config/plasma-localerc`, if this does not fix the issue, try to edit the file manually. For example, to set `LANG` variable to `es_ES.UTF-8` and the `LC_MESSAGES` variable to `en_US.UTF-8`:

`~/.config/plasma-localerc`
```
[Formats]
LANG=es_ES.UTF-8

[Translations]
LANGUAGE=en_US
```

### Cannot change theme, icons, fonts, or colors in system settings; most icons are not displayed

Make sure that `QT_QPA_PLATFORMTHEME` [environment variable](../Environment_variables.md) is unset; the command `printenv QT_QPA_PLATFORMTHEME` should show empty output. Otherwise, if you had an environment set (most likely qt5ct or qt6ct) the variable will force qt5ct/qt6ct settings upon Qt applications; the command `export QT_QPA_PLATFORMTHEME=` should unset the environment.

An easier (and more reliable) solution can be to uninstall completely qt5ct and qt6ct.

### Volume control, notifications, or multimedia keys do not work

Hiding certain items in the System Tray settings (e.g. Audio Volume, Media Player or Notifications) also disables related features. Hiding the *Audio Volume* disables volume control keys, *Media Player* disables multimedia keys (rewind, stop, pause) and hiding *Notifications* disables showing notifications.

### Login Screen KCM does not sync cursor settings to SDDM

The Login Screen KCM reads your cursor settings from `~/.config/kcminputrc`, without this file, no settings are synced. The easiest way to generate this file is to change your cursor theme in *System Settings > Colors & Themes > Cursors*, then change it back to your preferred cursor theme.

### Missing panels/widgets

A crash or hardware change can modify the screen numbers, even on a single monitor setup. The panels/widgets can be missing after such an event; this can be fixed in the `~/.config/plasma-org.kde.plasma.desktop-appletsrc` file by changing the `lastScreen` values.

## Graphical problems

Make sure you have the proper driver for your GPU installed. See [Graphics processing unit#Installation](../Graphics_processing_unit.md#installation) to identify your hardware and choose the driver for it. If you have an older card, it might help to [disable some effects](troubleshooting.md#disable-desktop-effects-manually-or-automatically-for-defined-applications).

### Forcing dGPU usage on hybrid graphics systems

[Hybrid graphics](../Hybrid_graphics.md) is a power management strategy commonly used in laptops that keeps the dedicated graphics processor (dGPU) inactive when not needed, defaulting to the integrated graphics processor (iGPU) for basic desktop rendering to conserve battery life.

While this approach saves power, it can result in suboptimal desktop performance, including low frame rates in animations and potential graphical artifacts, even on systems with capable dGPUs.

Forcing KDE Plasma to utilize the discrete GPU can significantly improve desktop responsiveness and visual quality.

#### Method 1: DRI_PRIME (Open-source drivers)

For systems using open-source graphics drivers (Intel + AMDGPU, Intel + Nouveau), you can [globally set](../Environment_variables.md#globally) the `DRI_PRIME` environment variable to specify the dGPU:

```
DRI_PRIME=1
```

The index value (0 or 1) depends on your system configuration. Verify which index corresponds to your dGPU by running:

```
DRI_PRIME=1 glxinfo 
```

> **Note:** This method does not work with NVIDIA proprietary drivers. For NVIDIA systems, use [PRIME render offload](../PRIME.md#prime-render-offload) or the KWin method below.

#### Method 2: KWIN_DRM_DEVICES (KWin-specific)

For direct control over KWin's GPU selection, create a startup script that sets the DRM device priority:

`~/.config/plasma-workspace/env/gpu.sh`
```
#!/bin/bash
export KWIN_DRM_DEVICES=/dev/dri/card1:/dev/dri/card0
```

To identify your DRM cards and their corresponding GPUs:

```
for i in /sys/class/drm/card*/device; do
    echo "Card: $(basename $(dirname $i))"
    if [ -f "$i/vendor" ] && [ -f "$i/device" ]; then
        echo "GPU: $(cat $i/vendor) $(cat $i/device)"
    fi
    echo "---"
done
```

List the dGPU first in the `KWIN_DRM_DEVICES` variable to prioritize it for rendering.

### Getting the current state of KWin for support and debug purposes

This command prints out a summary of the current state of KWin, including used options, used compositing backend, and relevant OpenGL driver capabilities. See more on [Martin's blog](https://blog.martin-graesslin.com/blog/2012/03/on-getting-help-for-kwin-and-helping-kwin/).

```
$ qdbus6 org.kde.KWin /KWin org.kde.KWin.supportInformation
```

### Disable desktop effects manually or automatically for defined applications

Plasma has desktop effects enabled by default and e.g., not every game will disable them automatically. You can disable desktop effects in *System Settings > Window Management > Desktop Effects* and you can toggle desktop effects with `Alt+Shift+F12`.

Additionally, you can create custom KWin rules to automatically disable/enable compositing when a certain application/window starts under *System Settings > Window Management > Window Rules*.

### Enable transparency

> **This article or section is being considered for removal.** **Reason:** No longer an option with Wayland. (Discuss in [Talk:KDE](https://wiki.archlinux.org/title/Talk:KDE))

If you use a transparent background without enabling the compositor, you will get the message:

```
This color scheme uses a transparent background which does not appear to be supported on your desktop
```

In *System Settings > Display & Monitor > Compositor*, check *Compositing: Enable on startup* and restart Plasma.

### Disable compositing

> **This article or section is being considered for removal.** **Reason:** this setting doesn't exist anymore. At least on a Wayland session. This can be removed after plasma 6.8 released which will be planned as Wayland only. **Note that we should also edit and remove the "compositing" mentioned parts on the whole page.** (Discuss in [Talk:KDE](https://wiki.archlinux.org/title/Talk:KDE))

In *System Settings > Display & Monitor > Compositor*, uncheck *Compositing: Enable on startup* and restart Plasma.

### Flickering in fullscreen when compositing is enabled

> **This article or section is being considered for removal.** **Reason:** No longer an option with Wayland. (Discuss in [Talk:KDE](https://wiki.archlinux.org/title/Talk:KDE))

In *System Settings > Display & Monitor > Compositor*, uncheck *Compositing: Allow applications to block compositing*. This may harm performance.

### Effects such as Expose, Overview and Desktop Grid are jerky

Setting the environment variable `QSG_USE_SIMPLE_ANIMATION_DRIVER` for KWIN reduces jerking in some Quick Scene Graphics-based effects. For this purpose, it is sufficient to create a drop-in for the service running KWIN:

`/etc/systemd/user/plasma-kwin_x11.service.d/10-kwin_QSG_SAD.conf`
```
[Service]
Environment="QSG_USE_SIMPLE_ANIMATION_DRIVER=1"
```

(in the case of Wayland session, use `plasma-kwin_wayland.service.d` as directory name)

Then restart the session.

Another try is to set `QSG_NO_VSYNC` instead of `QSG_USE_SIMPLE_ANIMATION_DRIVER`.

### Plasma cursor sometimes shown incorrectly

Create the directory `~/.local/share/icons/default/` (alternatively, `~/.icons/default`), then, inside it, create a file named `index.theme`, then add to it the following contents:

`~/.local/share/icons/default/index.theme`
```
[Icon Theme]
Inherits=breeze_cursors
```

If applicable, replace `breeze_cursors` with the cursor theme you use (cursor themes can be found in `/usr/share/icons/`, e.g., `Breeze_Light`).

> **Note:** You must relog in for these changes to take effect.

On Wayland, it is necessary for [xdg-desktop-portal-gtk](https://archlinux.org/packages/?name=xdg-desktop-portal-gtk) to be installed for GTK/GNOME applications to correctly apply cursor themes.

#### Firefox and Thunderbird ignore cursor theme

Firefox and Thunderbird running under [Wayland](../Wayland.md) will refer to GSettings to determine which cursor to display.

To sync KDE settings to GTK applications, install [kde-gtk-config](https://archlinux.org/packages/?name=kde-gtk-config).

If you do not want to install an extra package, you can set the cursor theme manually:

```
$ gsettings set org.gnome.desktop.interface cursor-theme cursor-theme-name
```

### Cursor jerking/flicking when changing roles (e.g., when mousing over hyperlinks)

Try installing the appropriate 2D acceleration driver for your system and window manager.

### Unusable screen resolution set

Your local configuration settings for kscreen can override those set in `xorg.conf`. Look for kscreen configuration files in `~/.local/share/kscreen/` and check if mode is being set to a resolution that is not supported by your monitor.

### Blurry icons in system tray

In order to add icons to tray, applications often make use of the library appindicator. If your icons are blurry, check which version of libappindicator you have installed. If you only have [libappindicator-gtk2](https://aur.archlinux.org/packages/libappindicator-gtk2/) (AUR) installed, you can install [libappindicator](https://archlinux.org/packages/?name=libappindicator) as an attempt to get clear icons.

### Cannot change screen resolution when running in a virtual machine

When running Plasma in a [VMware](../VMware.md), [VirtualBox](../VirtualBox.md) or [QEMU](../QEMU.md) virtual machine, kscreen may not allow changing the guest's screen resolution to a resolution higher than 800×600.

The workaround is to set the `PreferredMode` option in [xorg.conf.d(5)](https://man.archlinux.org/man/xorg.conf.d.5). Alternatively, try using a different graphics adapter in the virtual machine, e.g., VBoxSVGA instead of VMSVGA for VirtualBox and Virtio instead of QXL for QEMU. See [KDE Bug 407058](https://bugs.kde.org/show_bug.cgi?id=407058) for details.

### Dolphin, Kate, etc. stuck long time when opening

Check whether your user directories (`Documents`, `Downloads`, etc.) are read-only.

### Spectacle screenshot uses old screen state

> **This article or section is being considered for removal.** **Reason:** No longer an option with Wayland. (Discuss in [Talk:KDE](https://wiki.archlinux.org/title/Talk:KDE))

In *System Settings > Display & Monitor > Compositor*, change *Keep window thumbnails* from *Only from Shown windows* to *Never*. If you are using Intel graphics, ensure that [xf86-video-intel](https://archlinux.org/packages/?name=xf86-video-intel) is [not installed](../Intel_graphics.md#installation).

### Poor font rendering in GTK applications

See [XDG Desktop Portal#Poor font rendering in GTK applications on KDE Plasma](../XDG_Desktop_Portal.md#poor-font-rendering-in-gtk-applications-on-kde-plasma).

### Improper window resizing

You may observe that windows of some applications do not resize properly, but rather, the resized portion is transparent and mouse clicks are sent to the underlying window. To correct this behavior, change KDE's GTK3 theme to something other than oxygen-gtk.

### Random lockups while using modesetting or the Nouveau driver for old Nvidia cards

See [Nouveau#Random lockups with kernel error messages](../Nouveau.md#random-lockups-with-kernel-error-messages).

### Required monitor resolution/frequency is not available

Adding a custom resolution, for example a 1920x1080 output at 60 Hz (optimized for modern non-CRT displays with [reduced blanking](https://en.wikipedia.org/wiki/Coordinated_Video_Timings#Reduced_blanking)) for current active output, can be done with:

```
$ kscreenctl active-output add-custom-mode --reduced-blanking 1920x1080@60.0Hz
```

Afterwards the new resolution is available via the screen settings GUI. For more details (listing output devices or removing custom modes) see `kscreenctl`.

## Sound problems

> **Note:** First make sure you have [alsa-utils](https://archlinux.org/packages/?name=alsa-utils) installed.

### No sound after suspend

If there is no sound after suspending and KMix does not show audio devices that should be there, restarting plasmashell and pulseaudio may help:

```
$ killall plasmashell
$ systemctl --user restart pulseaudio.service
$ plasmashell
```

Some applications may also need to be restarted in order for sound to play from them again.

### MP3 files cannot be played when using the GStreamer Phonon backend

This can be solved by installing the GStreamer libav plugin (package [gst-libav](https://archlinux.org/packages/?name=gst-libav)). If you still encounter problems, you can try changing the Phonon backend used by installing another, such as [phonon-qt6-vlc](https://archlinux.org/packages/?name=phonon-qt6-vlc).

Then, make sure the backend is preferred via *phononsettings*.

### No volume control icon in tray and cannot adjust sound by function key

Check if you have [plasma-pa](https://archlinux.org/packages/?name=plasma-pa) installed.

### No sound after a short time

If `journalctl -p4 -t pulseaudio` contains entries saying `Failed to create sink input: sink is suspended`, try commenting the following line in `/etc/pulse/default.pa`:

```
#load-module module-suspend-on-idle
```

If the issue persists, [plasma-meta](https://archlinux.org/packages/?name=plasma-meta) or [plasma](https://archlinux.org/groups/x86_64/plasma/) may have installed [pulseaudio](https://archlinux.org/packages/?name=pulseaudio) alongside [wireplumber](https://archlinux.org/packages/?name=wireplumber). To fix the issue, replace [pulseaudio](https://archlinux.org/packages/?name=pulseaudio) with [pipewire-pulse](https://archlinux.org/packages/?name=pipewire-pulse). If [pulseaudio](https://archlinux.org/packages/?name=pulseaudio) is preferred, replace [wireplumber](https://archlinux.org/packages/?name=wireplumber) with [pipewire-media-session](https://archlinux.org/packages/?name=pipewire-media-session). See [PipeWire#PulseAudio clients](../PipeWire.md#pulseaudio-clients) and [this forum thread](https://bbs.archlinux.org/viewtopic.php?id=276308) for more details.

## Power management

### No Suspend/Hibernate Options

If your system is able to suspend or hibernate using [systemd](../Systemd.md) but do not have these options shown in KDE, make sure [powerdevil](https://archlinux.org/packages/?name=powerdevil) is installed.

### No power profile options

Make sure you [installed](../Help/Reading.md#installation-of-packages) [powerdevil](https://archlinux.org/packages/?name=powerdevil) and [power-profiles-daemon](https://archlinux.org/packages/?name=power-profiles-daemon). Run *powerprofilesctl* and check the driver. If it is `intel_pstate` or `amd_pstate`, you are done, otherwise see [CPU frequency scaling#Scaling drivers](../CPU_frequency_scaling.md#scaling-drivers) for more information on enabling them.

## KMail

### Clean Akonadi configuration to fix KMail

See [\[12\]](https://userbase.kde.org/KMail/FAQs_Hints_and_Tips#Clean_start_after_a_failed_migration) for details.

If you want a backup, copy the following configuration directories:

```
$ cp -a ~/.local/share/akonadi ~/.local/share/akonadi-old
$ cp -a ~/.config/akonadi ~/.config/akonadi-old
```

### Empty IMAP inbox in KMail

For some IMAP accounts KMail will show the inbox as a top-level container (so it will not be possible to read messages there) with all other folders of this account inside. [\[13\]](https://bugs.kde.org/show_bug.cgi?id=284172). To solve this problem, simply disable the server-side subscriptions in the KMail account settings.

### Authorization error for EWS account in KMail

While setting up an EWS account in KMail, you may keep getting errors about failed authorization even for valid and fully working credentials. This is likely caused by broken communication between [KWallet](../KDE_Wallet.md) and KMail. To workaround the issue, set a password via qdbus:

```
$ qdbus6 org.freedesktop.Akonadi.Resource.akonadi_ews_resource_0 /Settings org.kde.Akonadi.Ews.Wallet.setPassword "XXX"
```

## Aggressive QXcbConnection / kscreen.xcb.helper journal logging

See [Qt#Disable/Change Qt journal logging behaviour](../Qt.md#disablechange-qt-journal-logging-behaviour).

## KF5/Qt 5 applications do not display icons in i3/FVWM/awesome

See [Qt#Configuration of Qt 5/6 applications under environments other than KDE Plasma](../Qt.md#configuration-of-qt-56-applications-under-environments-other-than-kde-plasma).

## Problems with saving credentials and persistently occurring KWallet dialogs

It is not recommended to turn off the [KWallet](../KDE_Wallet.md) password saving system in the user settings, as it is required to save encrypted credentials like Wi-Fi passphrases for each user. Persistently occurring KWallet dialogs can be the consequence of turning it off.

In case you find the dialogs to unlock the wallet annoying when applications want to access it, you can let the [display managers](../Display_manager.md) [Plasma Login Manager](../Plasma_Login_Manager.md), [SDDM](../SDDM.md) and [LightDM](../LightDM.md) unlock the wallet at login automatically and see [KDE Wallet#Unlock KDE Wallet automatically on login](../KDE_Wallet.md#unlock-kde-wallet-automatically-on-login). The first wallet needs to be generated by KWallet (and not user-generated) in order to be usable for system program credentials.

In case you want the wallet credentials not to be opened in memory for every application, you can restrict applications from accessing it with [kwalletmanager](https://archlinux.org/packages/?name=kwalletmanager) in the KWallet settings.

If you do not care for credential encryption at all, you can simply leave the password forms blank when KWallet asks for the password while creating a wallet. In this case, applications can access passwords without having to unlock the wallet first.

## Discover does not show any applications

This can be solved by installing [packagekit-qt6](https://archlinux.org/packages/?name=packagekit-qt6).

> **Warning:** As explained in a [GitHub comment](https://github.com/archlinux/archinstall/issues/1321#issuecomment-1151343223) by a Package Maintainer, "Handling system packages via packagekit is just fundamentally incompatible with our high-maintenance rolling release distro, where any update might leave the system in an unbootable or otherwise unusable state if the user does not take care reading pacman's logs or merging pacnew files before rebooting."

## Discover stops showing updates from Arch repositories

Discover sometimes will not remove its PackageKit alpm lock. To release it, remove `/var/lib/PackageKit/alpm/db.lck`. Use "Refresh" in Discover and updates should appear (if there are any updates pending).

## High CPU usage of kscreenlocker_greet with NVIDIA drivers

As described in [KDE Bug 347772](https://bugs.kde.org/show_bug.cgi?id=347772) NVIDIA OpenGL drivers and QML may not play well together with Qt 5. This may lead `kscreenlocker_greet` to high CPU usage after unlocking the session. To work around this issue, set the `QSG_RENDER_LOOP` [environment variable](../Environment_variables.md) to `basic`.

Then kill previous instances of the greeter with `killall kscreenlocker_greet`.

## OS error 22 when running Akonadi on ZFS

If your home directory is on a [ZFS](../ZFS.md) pool, create a `~/.config/akonadi/mysql-local.conf` file with the following contents:

```
[mysqld]
innodb_use_native_aio = 0
```

See [MariaDB#OS error 22 when running on ZFS](../MariaDB.md#os-error-22-when-running-on-zfs).

## Some programs are unable to scroll when their windows are inactive

This is caused by the problematic way of GTK3 handling mouse scroll events. A workaround for this is to set [environment variable](../Environment_variables.md) `GDK_CORE_DEVICE_EVENTS=1`. However, this workaround also breaks touchpad smooth scrolling and touchscreen scrolling.

## TeamViewer behaves slowly

When using TeamViewer, it may behave slowly if you use smooth animations (such as windows minimizing). See [#Disable desktop effects manually or automatically for defined applications](troubleshooting.md#disable-desktop-effects-manually-or-automatically-for-defined-applications) as a workaround.

## Kmail, Kontact and Wayland

Kmail may become unresponsive or show a black message viewer or similar, often after having been minimized and restored. A workaround may be to set [environment variable](../Environment_variables.md) `QT_QPA_PLATFORM="xcb;wayland"`. See [KDE Bug 397825](https://bugs.kde.org/show_bug.cgi?id=397825).

## Unlock widgets (Plasma ≥ 5.18)

If you previously locked your widgets, you will probably find yourself unable to unlock them again. You just have to run this command to do so:

```
$ qdbus6 org.kde.plasmashell /PlasmaShell evaluateScript "lockCorona(false)"
```

The new `Customize Layout` does not require locking them back up but if you want to do that:

```
$ qdbus6 org.kde.plasmashell /PlasmaShell evaluateScript "lockCorona(true)"
```

## KIO opens URLs with the wrong program

Check file associations regarding HTML, PHP, etc... and change it to a browser. KIO's cache files are located in `$HOME/.cache/kioexec`. See also [xdg-utils#URL scheme handlers](../Xdg-utils.md#url-scheme-handlers).

## Lock the screen before suspending and hibernating

In the System Settings application, KDE offers a setting to automatically lock the screen after waking up from sleep. Upon resuming, [some users](https://www.reddit.com/r/kde/comments/obnpeb/how_to_lock_system_before_suspend/) report that the screen is briefly shown before locking. To prevent this behavior and have KDE lock the screen before suspending, create a hook in [systemd(1)](https://man.archlinux.org/man/systemd.1) by creating the following file as the root user:

`/usr/lib/systemd/system-sleep/lock_before_suspend.sh`
```
#!/bin/bash

case $1/$2 in
    pre/*)
        case $2 in
            suspend|hibernate)
                loginctl lock-session
                sleep 1
                ;;
            esac
        ;;
esac
```

The use of `sleep` is necessary in order for the `loginctl lock-session` command to complete before the device is suspended. Using a lower timeout may not allow for this to complete.

After creating the file, make it [executable](../Help/Reading.md#make-executable).

Finally, make sure that the KDE setting is enabled by going to *System Settings > Screen Locking* and checking the *Lock screen automatically: After waking from sleep* checkbox.

## X11 shortcuts conflict on Wayland

Some X11 software like [freerdp](https://archlinux.org/packages/?name=freerdp) can grab keyboard input since KDE 5.27. Others like [VMware](../VMware.md) cannot grab correctly. [\[14\]](https://gitlab.freedesktop.org/wayland/wayland-protocols/-/blob/main/unstable/keyboard-shortcuts-inhibit/keyboard-shortcuts-inhibit-unstable-v1.xml)

It is inappropriate to force grab [in Xserver](https://gitlab.freedesktop.org/xorg/xserver/-/issues/1332) or in compositors. [\[15\]](https://gitlab.gnome.org/GNOME/mutter/-/issues/1720) You can solve it in an elegant way as follows:

- Right click the window titlebar (e.g. VMware or Citrix);
- *More Actions > Configure Special Window Settings...*
- Click *Add Property...* and select *Ignore global shortcuts*.
- Select *force* and *yes*. Apply it.

## System settings not applying when changed

This can be caused because system settings cannot access/modify the .config folder in your home directory.

To fix this, you need to change the owner of the folder:

```
# chown user:user /home/user/.config
```

`user` refers to the name of the user that you are logged into in KDE Plasma. If the name of your home directory is not the same as the user you are logged in as, you can change it accordingly.

If this does not work, you might need to change the permissions of the folder:

```
# chmod 755 /home/user/.config
```

## Plasma 6 Global Menu not working with some applications

There are issues with the Widget "Global Menu" not working with some applications even after installing [appmenu-gtk-module](https://archlinux.org/packages/?name=appmenu-gtk-module) and [libdbusmenu-glib](https://archlinux.org/packages/?name=libdbusmenu-glib). The fix is to install the [plasma5-integration](https://archlinux.org/packages/?name=plasma5-integration) and to restart your Session.

### Firefox, Thunderbird and their forks

> **This article or section is a candidate for moving to [GTK](../GTK.md).** **Notes:** This seems GTK specific. (Discuss in [Talk:KDE](https://wiki.archlinux.org/title/Talk:KDE))

The following flags must be enabled in the `about:config` section when running under wayland natively.

- `widget.gtk.global-menu.enabled`
- `widget.gtk.global-menu.wayland.enabled`

## Automatic mounting of internal drives not working

> **The factual accuracy of this article or section is disputed.** **Reason:** Doubtful advice from a security standpoint. Why not use [fstab user options](../Fstab.md#modifying-user-permissions-and-ownership) instead? (Discuss in [Talk:KDE](https://wiki.archlinux.org/title/Talk:KDE))

It is necessary to add a [Polkit](../Polkit.md) rule allowing mounting of internal drives without elevated privileges:

`/etc/polkit-1/rules.d/10-udisks2.rules`
```
polkit.addRule(function(action, subject) {
  if (action.id == "org.freedesktop.udisks2.filesystem-mount-system") {
    return polkit.Result.YES;
  }
});
```

## Various screen problems

KDE's [powerdevil](https://archlinux.org/packages/?name=powerdevil) uses [ddcutil](https://archlinux.org/packages/?name=ddcutil) by default, but may not be compatible with certain screen types (especially laptop screens) and lead to various screen problems such as frozen images, black screens after logging in, flickering, etc. To mitigate the problem, you can try to disable it.

Powerdevil can be configured with a [drop-in file](../Systemd.md#drop-in-files) for the [user unit](../Systemd/User.md):

`/etc/systemd/user/plasma-powerdevil.service.d/disable-ddcutil.conf`
```
[Service]
Environment="POWERDEVIL_NO_DDCUTIL=1"
```

Finally, [restart](../Help/Reading.md#control-of-systemd-units) the `plasma-powerdevil.service` [user unit](../Systemd/User.md).
