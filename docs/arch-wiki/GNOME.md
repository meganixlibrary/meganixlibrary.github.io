---
title: "GNOME"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/GNOME"
license: "GFDL-1.3-or-later"
aliases: ["GNOME Shell", "Gnome Shell"]
categories: ["GNOME"]
revision: 885404
updated: "2026-09-09"
---

# GNOME

**Related articles**

- [Desktop environment](Desktop_environment.md)
- [GTK](GTK.md)
- [GDM](GDM.md)
- [GNOME/Tips and tricks](GNOME/Tips_and_tricks.md)
- [GNOME/Troubleshooting](GNOME/Troubleshooting.md)
- [GNOME/Files](GNOME/Files.md)
- [GNOME/Gedit](GNOME/Gedit.md)
- [GNOME/Web](GNOME/Web.md)
- [GNOME/Evolution](GNOME/Evolution.md)
- [GNOME/Flashback](GNOME/Flashback.md)
- [GNOME/Keyring](GNOME/Keyring.md)
- [GNOME/Document viewer](GNOME/Document_viewer.md)
- [Official repositories#gnome-unstable](https://wiki.archlinux.org/title/Official_repositories#gnome-unstable)

[GNOME](https://en.wikipedia.org/wiki/GNOME) (/(ɡ)noʊm/) is a [desktop environment](Desktop_environment.md) that aims to be simple and easy to use. It is designed by [The GNOME Project](https://en.wikipedia.org/wiki/The_GNOME_Project) and is composed entirely of free and open-source software. It uses [Wayland](Wayland.md), and the available sessions are

- **GNOME**, the default, runs GNOME Shell on [Wayland](Wayland.md). Traditional X applications are run through Xwayland.
- **GNOME Classic** provides a "[traditional desktop experience](https://help.gnome.org/users/gnome-help/stable/gnome-classic.html.en)" (with an interface similar to GNOME 2) by using [certain extensions and values](https://web.archive.org/web/20190503163814/http://www.worldofgnome.org/welcome-to-gnome-3-8-flintstones-mode/). Thus, it is a customized form of GNOME Shell rather than a truly distinct mode.

## Installation

The following [package groups](https://wiki.archlinux.org/title/Meta_package_and_package_group) are available:

- [gnome](https://archlinux.org/groups/x86_64/gnome/) contains the base GNOME desktop and the well-integrated [core applications](https://apps.gnome.org/#core);
- [gnome-circle](https://archlinux.org/groups/x86_64/gnome-circle/) contains various [extra applications](https://apps.gnome.org/#circle) extending the GNOME ecosystem.
- [gnome-extra](https://archlinux.org/groups/x86_64/gnome-extra/) contains [development tools](https://apps.gnome.org/#development) as well as some further applications and games that fit well into GNOME.

The base desktop consists of [GNOME Shell](https://en.wikipedia.org/wiki/GNOME_Shell), a plugin for the [Mutter](https://en.wikipedia.org/wiki/Mutter_%28software%29) window manager. It can be installed separately with [gnome-shell](https://archlinux.org/packages/?name=gnome-shell).

> **Note:** *mutter* acts as a composite manager for the desktop, employing hardware graphics acceleration to provide effects aimed at reducing screen clutter. The GNOME session manager automatically detects if your video driver is capable of running GNOME Shell and if not, falls back to software rendering using *llvmpipe*.

Unstable releases can also be used; see [Official repositories#gnome-unstable](https://wiki.archlinux.org/title/Official_repositories#gnome-unstable).

## Starting

GNOME can be started either graphically with a [display manager](Display_manager.md) or manually from the console (some features may be missing). The display manager included in [gnome](https://archlinux.org/groups/x86_64/gnome/) is [GDM](GDM.md).

> **Note:** Support for screen locking (and more) in GNOME is provided by GDM. If GNOME is not started with GDM, another screen locker may be used. See [List of applications/Security#Screen lockers](List_of_applications/Security.md#screen-lockers).

### Graphically

If you installed the [gnome](https://archlinux.org/groups/x86_64/gnome/) group and want GNOME to start automatically on next boot, [enable](Help/Reading.md#control-of-systemd-units) `gdm.service`. You can then select the desired session: *GNOME* or *GNOME Classic* (only displayed if [gnome-shell-extensions](https://archlinux.org/packages/?name=gnome-shell-extensions) is installed) from the display manager's session menu.

If you prefer to start GNOME right away, thereby avoiding a reboot, [start](Help/Reading.md#control-of-systemd-units) the aforementioned `gdm.service` from a graphically unoccupied tty instead.

### Manually

> **Note:** An X server is still necessary to run applications that have not yet been ported to [Wayland](Wayland.md), see [Wayland#Xwayland](Wayland.md#xwayland) for details. Applications using certain graphics libraries, such as Qt, can be forced to use Wayland by setting environment variables. See [Wayland#GUI libraries](Wayland.md#gui-libraries) for more information.

#### Session type

GNOME session inherits session type from systemd. The systemd session type is determined from the `XDG_SESSION_TYPE` environment variable when the session is started and can only be changed by the controller of that session afterwards. See the systemd issue on [Github](https://github.com/systemd/systemd/issues/14489).

Therefore merely setting `XDG_SESSION_TYPE` after login does not work. Instead, create a systemd drop-in file to set the environment for getty:

`/etc/systemd/system/getty@tty1.service.d/wayland.conf`
```
[Service]
Environment=XDG_SESSION_TYPE=wayland
```

To show session type after reload:

```
$ loginctl session-status
```

#### Start session

After `XDG_SESSION_TYPE` and login session type is set correctly, manually starting a Wayland session is possible with:

```
$ gnome-session
```

Running `gnome-shell --wayland` directly is not recommended, because it lacks session management.

Note that manual invocation of Gnome does **not** require `gdm` (consequently also the accompanying `gdm.service`) at all and is thus also accessible for users with a (possibly very) minimal installation of Gnome composing of a selected few packages included in the more inclusive `gnome` group in accordance to personal preference.

To start on login to tty1, add to your `.bash_profile`:

```
gnome-session --no-reexec
```

The `--no-reexec` flag prevents gnome-session from starting a login shell which sources the profile again and loops.

Firefox and QT applications do not respect `XDG_SESSION_TYPE`, so add variables for them as well:

```
if [[ -z $DISPLAY && $(tty) == /dev/tty1 && $XDG_SESSION_TYPE == wayland ]]; then
  MOZ_ENABLE_WAYLAND=1 QT_QPA_PLATFORM=wayland exec gnome-session --no-reexec
fi
```

### GNOME applications in Wayland

When the *GNOME* session is used, GNOME applications will be run using Wayland. For debugging cases, <https://docs.gtk.org/gtk3/running.html> and <https://docs.gtk.org/gtk4/running.html> list options and environment variables.

## Navigation

To learn how to use the GNOME shell effectively, read the [GNOME Shell Cheat Sheet](https://wiki.gnome.org/Projects/GnomeShell/CheatSheet); it highlights GNOME shell features and keyboard shortcuts. Features include task switching, keyboard use, window control, the panel, overview mode, and more. A few of the shortcuts are:

- `Super+m`: show notification list
- `Super+a`: show application grid
- `Alt+Tab`: cycle active applications
- `` Alt+` `` (the key above `Tab` on US keyboard layouts): cycle windows of the application in the foreground
- `Alt+F2`, then enter `r` or `restart`: restart the shell in case of graphical shell problems (only in X/legacy mode, not in Wayland mode).

See [/Tips and tricks#Navigation](GNOME/Tips_and_tricks.md#navigation) for changes to the default configuration making the window-switching resemble that of Windows.

See [Keyboard navigation](https://help.gnome.org/users/gnome-help/stable/keyboard-nav.html.en) for more shortcuts.

## Legacy names

> **Note:** Some GNOME programs have undergone name changes where the application's name in documentation and about dialogs has been changed but the executable name has not. A few such applications are listed in the table below.

> **Tip:** Searching for the legacy name of an application in the Shell search bar will successfully return the application in question. For instance, searching for *nautilus* will return *Files*.

| Legacy | Current |
|---|---|
| Baobab | Disk Usage Analyzer |
| Decibels | Audio Player |
| Epiphany | [Web](GNOME/Web.md) |
| Loupe | Image Viewer |
| Nautilus | [Files](GNOME/Files.md) |
| Papers | Document Viewer |
| Showtime | Video Player |
| Simple Scan | Document Scanner |
| Snapshot | Camera |

## Configuration

GNOME Settings (*gnome-control-center*) and GNOME applications use the [dconf](https://en.wikipedia.org/wiki/Dconf) configuration system to store their settings.

You can directly access the dconf database using the [gsettings(1)](https://man.archlinux.org/man/gsettings.1) command line tool. This also allows you to configure settings not exposed by the user interfaces. The command line tool [dconf(1)](https://man.archlinux.org/man/dconf.1) can directly modify the underlying database, bypassing validation. The configuration keys of gsettings and dconf are equivalent but in a slightly different format: `gsettings set mygroup.mysubgroup mysetting myvalue` in gsettings would be `dconf write /mygroup/mysubgroup/mysetting myvalue` in dconf.

Up until GNOME 3.24, settings were applied by the GNOME settings daemon (located at `/usr/lib/gnome-settings-daemon/gnome-settings-daemon`), which could be run outside of a GNOME session.

GNOME 3.24, however, replaced the GNOME settings daemon with several separate settings plugins `/usr/lib/gnome-settings-daemon/gsd-*` which were later moved to `/usr/lib/gsd-*`. These plugins are now controlled via desktop files under `/etc/xdg/autostart/` (matching `org.gnome.SettingsDaemon.*.desktop`). To run these plugins outside of a GNOME session, you will now need to copy/edit the appropriate [desktop entries](Desktop_entries.md) to `~/.config/autostart`.

The configuration is usually performed user-specifically; this section does not cover how to create configuration templates for multiple users.

### System settings

#### Color

The daemon `colord` reads the display's EDID and extracts the appropriate color profile. Most color profiles are accurate and no setup is required; however, for those that are not accurate, or for older displays, color profiles can be put in `~/.local/share/icc/` and directed to.

#### Night Light

GNOME comes with a built-in blue light filter similar to [Redshift](Redshift.md). You can enable and customise the time you want to enable night light from the display settings menu. Furthermore, you can tweak the kelvin temperature with the following [dconf](https://archlinux.org/packages/?name=dconf) setting, where 5000 is an example value:

```
$ gsettings set org.gnome.settings-daemon.plugins.color night-light-temperature 5000
```

> **Tip:** To change the daytime temperature in a Wayland session, install the [Night Light Slider extension](https://extensions.gnome.org/extension/1276/night-light-slider/).

> **Note:** Night Light works on NVIDIA cards in Wayland sessions since version 545.29.02

#### Date & time

If the system has a configured [Network Time Protocol daemon](Network_Time_Protocol_daemon.md), it will be effective for GNOME as well. The synchronization can be set to manual control from the menu, if required.

GNOME supports automatic time zone selection (can be enabled in the *Date & Time* section of the system settings, given that location services are enabled (see *Privacy* section of the settings).

> **Note:** Automatic time zone selection might not work anymore because of the retirement of Mozilla Location Services. See [\[1\]](https://gitlab.gnome.org/GNOME/gnome-settings-daemon/-/issues/841#note_2300635). For workarounds see [System time#Setting based on geolocation](System_time.md#setting-based-on-geolocation).

To show the date in the top bar, execute:

```
$ gsettings set org.gnome.desktop.interface clock-show-date true
```

Additionally, to show week numbers in the calendar opened on the top bar, execute:

```
$ gsettings set org.gnome.desktop.calendar show-weekdate true
```

#### Default applications

Upon installing GNOME for the first time, you may find that the wrong applications are handling certain protocols. For example, *totem* opens videos instead of the previously used [VLC](VLC_media_player.md). Some of the associations can be set from system settings via *Default Applications*.

For other protocols and methods, see [Default applications](Default_applications.md) for configuration.

#### Mouse and touchpad

Most touchpad settings can be set from system settings via *Mouse & Touchpad*.

Depending on your device, other configuration settings may be available, but not exposed via the default GUI. For example, a different touchpad `click-method`

`$ gsettings range org.gnome.desktop.peripherals.touchpad click-method`
```
enum
'default'
'none'
'areas'
'fingers'
```

to be set manually:

```
$ gsettings set org.gnome.desktop.peripherals.touchpad click-method 'fingers'
```

or via [gnome-tweaks](https://archlinux.org/packages/?name=gnome-tweaks).

> **Note:** The [synaptics](Touchpad_Synaptics.md) driver is not supported by GNOME. Instead, you should use [libinput](Libinput.md). See [this bug report](https://bugzilla.gnome.org/show_bug.cgi?id=764257#c12).

##### Resize windows by mouse

By default, you can use your mouse to move windows by holding down `Super`, clicking and holding the left mouse button and dragging the mouse around.

Additionally, you can enable using your mouse to resize windows by holding down `Super`, clicking and holding the right mouse button and dragging the mouse around:

```
$ gsettings set org.gnome.desktop.wm.preferences resize-with-right-button true
```

If you don't like the `Super` key, you can also change the modifier to something else, like `Alt` or `Ctrl`:

```
$ gsettings set org.gnome.desktop.wm.preferences mouse-button-modifier "'<Alt>'"
```

##### Enable middle-click paste

Since X11, the middle mouse button could be used to paste the clipboard of the currently selected text.

In GNOME Wayland, the default middle mouse button paste has been set to `false` by default since [this merge](https://gitlab.gnome.org/GNOME/gsettings-desktop-schemas/-/merge_requests/119). This results in applications like `gnome-terminal` or `gnome-text-editor` [not working with middle-click paste in newer releases](https://bbs.archlinux.org/viewtopic.php?id=313089).

This setting can be reverted back to `true` with:

```
$ gsettings set org.gnome.desktop.interface gtk-enable-primary-paste true
```

#### Network

[NetworkManager](NetworkManager.md) is the native tool of the GNOME project to control network settings from the shell. If you have not already, [install](Help/Reading.md#installation-of-packages) the [networkmanager](https://archlinux.org/packages/?name=networkmanager) package and [enable](Help/Reading.md#control-of-systemd-units) the `NetworkManager.service` systemd unit.

While any other [network manager](Network_configuration.md#network-managers) can be used alternatively, NetworkManager provides the full integration via the shell network settings and a status indicator applet [network-manager-applet](https://archlinux.org/packages/?name=network-manager-applet) (not required for GNOME).

> **Note:** Hidden wireless networks set up with [networkmanager](https://archlinux.org/packages/?name=networkmanager)'s *nmtui* do not connect automatically. You need to create a new profile using GNOME control center in order to restore auto-connect capabilities for that network.

#### Online accounts

Some online accounts, such as [Nextcloud](Nextcloud.md), require [gvfs-goa](https://archlinux.org/packages/?name=gvfs-goa) and [gvfs-dnssd](https://archlinux.org/packages/?name=gvfs-dnssd) to be installed for full functionality in GNOME applications such as [GNOME Files](GNOME/Files.md) and GNOME Documents [\[2\]](https://wiki.gnome.org/ThreePointSeven/Features/Owncloud).

See [Online accounts](https://help.gnome.org/users/gnome-help/stable/accounts.html.en) for more information.

#### Search

The GNOME shell has a search that can be quickly accessed by pressing the `Super` key and starting to type. The [localsearch](https://archlinux.org/packages/?name=localsearch) package is installed by default as a dependency of [nautilus](https://archlinux.org/packages/?name=nautilus) from the [gnome](https://archlinux.org/groups/x86_64/gnome/) group and provides an indexing application and metadata database. It can be configured with the *Search* menu item in *Settings*. It is started automatically by *gnome-session* when the user logs in.

localsearch does not automatically recurse into all directories under the user's home directory, so you may need to add custom paths via the *Search > Search locations* menu item. To exclude a directory from the indexing, create an empty `.nomedia` file.

A status is available with `localsearch status` and the indexed content can be searched (`localsearch search --help`), edited (`localsearch tag --help`), or reset from the commandline. See `localsearch help` and `localsearch command --help`, or the [online help](https://gnome.pages.gitlab.gnome.org/localsearch/commandline.html) for reference.

The database uses [tinysparql-sql(1)](https://man.archlinux.org/man/tinysparql-sql.1) and can also be queried directly, if needed.

#### Accessibility

GNOME has accessibility settings available via *Settings > Accessibility*. The main settings may be toggled directly after enabling a top bar icon, but note further settings are available via the sub-menus for *Seeing*, *Hearing*, *Typing*, *Pointing and clicking* and *Zoom*. See <https://help.gnome.org/users/gnome-help/stable/a11y.html.en> for information on them.

Additionally, a default set of keyboard shortcuts can be set via *Settings > Keyboard > View and Customize Keyboard Shortcuts > Accessibility*. For example, pressing `Alt`, `Super` and `8` toggles zooming.

#### Device security settings

GNOME has a [Device Security](https://release.gnome.org/43/) panel via the *Settings > Privacy & Security > Device Security* menu. This requires [fwupd](https://archlinux.org/packages/?name=fwupd) in order to function.[\[3\]](https://gitlab.gnome.org/GNOME/gnome-control-center/-/issues/2122)

### Advanced settings

As noted above, many configuration options such as changing the [GTK](GTK.md) theme or the [window manager](Window_manager.md) theme are not exposed in GNOME Settings (*gnome-control-center*). Those users that want to configure these settings may wish to use one of the following tools:

- **Dconf Editor** — Tool to allow direct editing of the dconf configuration database. Editing your configuration directly is an advanced feature and may cause applications to not work correctly.
  <https://apps.gnome.org/DconfEditor/> || [dconf-editor](https://archlinux.org/packages/?name=dconf-editor)

- **GNOME Tweaks** — Allows adjusting advanced GNOME options. It can manage keyboard mapping customizations, add startup applications, and set custom window controls among other settings.
  <https://gitlab.gnome.org/GNOME/gnome-tweaks> || [gnome-tweaks](https://archlinux.org/packages/?name=gnome-tweaks)

- **Ignition** — Simple UI to add, remove and modify startup entries. This tool can add apps, scripts, and arbitrary commands to run at login.
  <https://github.com/flattool/ignition/> || [ignition-startup](https://aur.archlinux.org/packages/ignition-startup/) (AUR)

- **Refine** — Helps discover advanced and experimental features in GNOME.
  <https://tesk.page/refine/> || [refine](https://archlinux.org/packages/?name=refine)

The dconf configuration database (where GNOME settings are stored) can also be edited using the [gsettings(1)](https://man.archlinux.org/man/gsettings.1) command line tool.

#### Extensions

The catalogue of extensions is available at <https://extensions.gnome.org>, they can be installed either through [official repositories](https://archlinux.org/packages/?q=gnome-shell-extension) (only a few), [the AUR](https://aur.archlinux.org/packages?K=gnome-shell-extension) or through [the browser](https://extensions.gnome.org) directly from the GNOME project.

> **Note:**
> - Installing extensions through the browser makes them available for the current user only and requires you to handle updates the same way. Install [gnome-browser-connector](https://archlinux.org/packages/?name=gnome-browser-connector) first for this option.
> - Installing extensions through the AUR (or through official repositories, if you find them there) makes them available system-wide.

Installed extensions can also be configured, enabled or disabled through a GUI with *gnome-extensions-app*, from the command line with [gnome-extensions(1)](https://man.archlinux.org/man/gnome-extensions.1), or from the browser. In your browser, extensions can be installed then activated in the browser by setting the switch in the top right of the screen to **ON** and clicking **Install** on the popup window (if the extension in question is not installed). Installed extensions may be seen at <https://extensions.gnome.org/local/>, where available updates can be checked.

The [gnome-shell-extensions](https://archlinux.org/packages/?name=gnome-shell-extensions) package provides a set of very useful extensions maintained as part of the GNOME project.

[extension-manager](https://archlinux.org/packages/?name=extension-manager) is a graphical tool which can also be used to install and remove extensions, as well as enable and disable them, both system-wide and for a user. Prior to using it, consider its [list of known issues](https://github.com/mjakeman/extension-manager/labels/bug).

To enable usage of extensions (disabled by default):

```
$ gsettings set org.gnome.shell disable-user-extensions false
```

To list currently enabled extensions:

```
$ gsettings get org.gnome.shell enabled-extensions
```

The above command may list extensions that have been removed. To only list extensions that are enabled *and* installed, use *gnome-extensions* instead:

```
$ gnome-extensions list --enabled
```

For more information about GNOME shell extensions, see <https://extensions.gnome.org/about/>.

#### Appearance

##### Themes

> **Note:** As of [Gnome 42](https://release.gnome.org/42/), many default Gnome applications use GTK 4 with libadwaita. These apps do not currently support changing themes through gsettings or [gnome-tweaks](https://archlinux.org/packages/?name=gnome-tweaks), the only visual configuration available is through Settings > Appearance. See [GTK#Themes](GTK.md#themes) for setting a GTK theme other than Adwaita or Adwaita-dark.

GNOME uses Adwaita by default. To apply Adwaita-dark only to GTK 2 applications, use the following symlink:

```
$ ln -s /usr/share/themes/Adwaita-dark ~/.themes/Adwaita
```

> **Note:** The Adwaita-dark theme is provided by [gnome-themes-extra](https://archlinux.org/packages/?name=gnome-themes-extra) which may not be installed on a minimal installation of GNOME.

To select new themes (move them to the appropriate directory and) use GNOME Tweaks or the GSettings commands below.

For the GTK theme:

```
$ gsettings set org.gnome.desktop.interface gtk-theme theme-name
```

For the icon theme:

```
$ gsettings set org.gnome.desktop.interface icon-theme theme-name
```

> **Note:** The window manager theme follows the GTK theme. Using `org.gnome.desktop.wm.preferences theme` is deprecated and ignored.

See [GTK#Themes](GTK.md#themes) and [Icons#Icon themes](Icons.md#icon-themes).

##### Titlebar button order

To set the order for the GNOME window manager (Mutter, Metacity):

```
$ gsettings set org.gnome.desktop.wm.preferences button-layout ':minimize,maximize,close'
```

> **Tip:** The colon indicates which side of the titlebar the window buttons will appear.

##### GNOME Shell themes

The theme of GNOME Shell itself is configurable. To use a Shell theme, firstly ensure that you have the [gnome-shell-extensions](https://archlinux.org/packages/?name=gnome-shell-extensions) package installed. Then enable the *User Themes* extension, either through the GNOME Extensions application or through the [GNOME Shell Extensions](https://extensions.gnome.org) webpage. Shell themes can then be loaded and selected using GNOME Extensions.

There are a number of GNOME Shell themes available [in the AUR](https://aur.archlinux.org/packages?K=gtk+theme), many themes do not have the same name format, so instead try searching for the appropriate theme in the AUR. Shell themes can also be downloaded from [gnome-look.org](https://gnome-look.org/).

##### AppIndicators/Top bar icons

To enable AppIndicators, which is useful for controlling/monitoring certain applications running in the background, Install [gnome-shell-extension-appindicator](https://archlinux.org/packages/?name=gnome-shell-extension-appindicator) or [gnome-shell-extension-appindicator-git](https://aur.archlinux.org/packages/gnome-shell-extension-appindicator-git/) (AUR), [restart the GNOME Shell](GNOME.md#navigation), then enable the AppIndicator extension in the GNOME Extensions application or by running

```
$ gnome-extensions enable $(gnome-extensions list | grep -m 1 appindicatorsupport)
```

##### Shell animation speed

The GNOME shell animation can be sped up, slowed down or disabled. See [GNOME/Tips and tricks#Change animation speed](GNOME/Tips_and_tricks.md#change-animation-speed).

##### Shell blur

Blur my Shell is an extension that adds blur effects to the overview screen as well as the shell itself and other apps. Install [gnome-shell-extension-blur-my-shell](https://aur.archlinux.org/packages/gnome-shell-extension-blur-my-shell/) (AUR) or [gnome-shell-extension-blur-my-shell-git](https://aur.archlinux.org/packages/gnome-shell-extension-blur-my-shell-git/) (AUR) for development updates. This extension is highly customizable, and you may choose to blur certain applications.

##### Better Alt-Tab Functionality

The default Alt-Tab in GNOME is very simple and does not show overviews of the selected windows. You can change the Alt-Tab shortcut from "Switch Applications" to "Switch Windows" in Settings to show window overviews.

You can also use Coverflow Alt-Tab. It is an extension that expands the Alt-Tab behavior and adds features to make switching between applications easier while also giving it a better look. Install [gnome-shell-extension-coverflow-alt-tab-git](https://aur.archlinux.org/packages/gnome-shell-extension-coverflow-alt-tab-git/) (AUR), then you may change the configuration of this extension to your liking.

Note: Super-\` provides "Switch windows of an application\` by default.

#### Autostart

GNOME implements [XDG Autostart](XDG_Autostart.md).

The [gnome-tweaks](https://archlinux.org/packages/?name=gnome-tweaks) allows managing *autostart-entries*.

> **Tip:** If the plus sign button in the Tweaks' *Startup Applications* menu section is unresponsive; try starting the Tweaks from the terminal using the following command: `gnome-tweaks`. See the following [forum thread](https://bbs.archlinux.org/viewtopic.php?pid=1413631#p1413631).

#### Desktop

##### Dash to Dock

To move the dash out of the overview and turn it into a dock to easily launch and switch applications, [install](Help/Reading.md#installation-of-packages) [gnome-shell-extension-dash-to-dock](https://aur.archlinux.org/packages/gnome-shell-extension-dash-to-dock/) (AUR).

##### Startup in Overview Mode

Starting from GNOME 40, the desktop will start directly in Overview Mode instead of an empty desktop (like in previous versions). To mimic legacy behaviour, one may [install](Help/Reading.md#installation-of-packages) [gnome-shell-extension-no-overview](https://aur.archlinux.org/packages/gnome-shell-extension-no-overview/) (AUR).

Alternatively, you can disable it using gsettings if using [gnome-shell-extension-dash-to-dock](https://aur.archlinux.org/packages/gnome-shell-extension-dash-to-dock/) (AUR):

```
$ gsettings set org.gnome.shell.extensions.dash-to-dock disable-overview-on-startup true
```

See the discussion at [\[4\]](https://discourse.gnome.org/t/gnome-40-login-is-to-the-activities-overview-mode-how-do-you-disable-this/5783).

#### Clipboard history

Unlike other desktop environments, GNOME does not have a built-in tool to manage the clipboard history. This can be done however with the help of an extension. Install [gnome-shell-extension-clipboard-indicator](https://aur.archlinux.org/packages/gnome-shell-extension-clipboard-indicator/) (AUR).

#### Weather

To display the current weather information in the top panel based on a chosen location, install [gnome-shell-extension-openweather](https://aur.archlinux.org/packages/gnome-shell-extension-openweather/) (AUR). The weather information is updated in real-time and displays useful data such as conditions, wind speed, pressure, etc.

#### Fonts

> **Tip:** If you set the *Scaling factor* to a value above 1.00, the Accessibility menu will be automatically enabled.

Fonts can be set for window titles, interfaces (applications), documents and monospace. See the Fonts tab in the Tweaks for the relevant options.

For hinting, RGBA will likely be desired, as this fits most monitor types, and if fonts appear too blocked, reduce hinting to *Slight* or *None*.

#### Input methods

GNOME has integrated support for [input methods](Input_method.md) through [IBus](IBus.md). Only [ibus](https://archlinux.org/packages/?name=ibus) and the wanted input method engine (e.g. [ibus-libpinyin](https://archlinux.org/packages/?name=ibus-libpinyin) for Intelligent Pinyin) needed to be installed. After installation, the input method engine can be added as a keyboard layout under *Keyboard > Input Sources* in GNOME Settings (*gnome-control-center*).

#### Keyboard Layout quirks

If you are using an alternative keyboard layout like Neo2 which uses multiple layers/modifiers, you might need to go to *Keyboard > Type Special Characters* in GNOME Settings (*gnome-control-center*) and change the *Alternate Characters Key* away from *Right Alt* so that it can be used as a native modifier of the keyboard layout. Setting it to e.g. *Left Alt* prevents *Alt+Tab*, so be careful what you change it to. Without this change, your left *Mod3* key might work, but the right one (*AltGr*) does not. (As of 2021-05-18)

#### Power

When using a laptop, you might want to change how GNOME behaves when the system is idle, when the screen is blanked or locked, when the system is suspended or hibernated, when the power button is pressed, or when the lid is closed.

##### Power button actions

To change the action taken when the power button is pressed (choose `nothing`, `suspend`, `hibernate`, or `interactive`):

```
$ gsettings set org.gnome.settings-daemon.plugins.power power-button-action suspend
```

GNOME no longer provides settings for configuring the actions of the individual sleep, suspend, and hibernate buttons. The corresponding hardware events are now handled by [systemd-logind(8)](https://man.archlinux.org/man/systemd-logind.8). See [logind.conf(5)](https://man.archlinux.org/man/logind.conf.5) for the `HandlePowerKey=`, `HandleSuspendKey=`, `HandleHibernateKey=`, and related settings.

See [Power management#ACPI events](Power_management.md#acpi-events) for more details.

##### Action when the laptop lid is closed

GNOME on [Wayland](Wayland.md) does not provide a setting for changing the action taken when the laptop lid is closed. Configure the behavior through [logind.conf(5)](https://man.archlinux.org/man/logind.conf.5) using `HandleLidSwitch=`, `HandleLidSwitchExternalPower=`, and `HandleLidSwitchDocked=` instead.

See [Power management#ACPI events](Power_management.md#acpi-events) for more details.

##### Blank and lock the screen when idle

To change how long GNOME waits before considering the session idle and blanking the screen (in seconds):

```
$ gsettings set org.gnome.desktop.session idle-delay 300
```

To prevent the session from being automatically locked when the screen is blanked after idling:

```
$ gsettings set org.gnome.desktop.lockdown disable-lock-screen true
```

To temporarily disable session idling and blanking / locking the screen, install the GNOME Shell extension [gnome-shell-extension-caffeine](https://archlinux.org/packages/?name=gnome-shell-extension-caffeine) (also see the [#Extensions](GNOME.md#extensions) section above).

##### Automatically suspend or hibernate the system

To automatically suspend or hibernate the system after a period of inactivity:

```
$ gsettings set org.gnome.settings-daemon.plugins.power sleep-inactive-ac-timeout 3600
$ gsettings set org.gnome.settings-daemon.plugins.power sleep-inactive-ac-type hibernate
$ gsettings set org.gnome.settings-daemon.plugins.power sleep-inactive-battery-timeout 1800
$ gsettings set org.gnome.settings-daemon.plugins.power sleep-inactive-battery-type hibernate
```

`sleep-inactive-*-timeout` specifies the inactivity timeout in seconds. For `sleep-inactive-*-type`, choose from `nothing`, `blank`, `suspend`, `hibernate`, `logout`, `shutdown`, or `interactive`. The available values can be queried with `gsettings range`.

Please note that your system might not support suspending or hibernating out of the box. See [Power management/Suspend and hibernate](Power_management/Suspend_and_hibernate.md) for information on sleep modes and how to enable them.

GNOME does not support [systemd's suspend-then-hibernate mode](Power_management/Suspend_and_hibernate.md#high-level-interface-systemd) when automatically suspending the system due to inactivity. To use `systemctl suspend-then-hibernate` in this situation, either disable GNOME's native power management (set `sleep-inactive-*-type` to `nothing`) and configure the behavior through [logind.conf(5)](https://man.archlinux.org/man/logind.conf.5) instead (see [main article](Power_management/Suspend_and_hibernate.md#suspending-or-hibernating-automatically-when-idle)), or make systemd use `suspend-then-hibernate` whenever a `suspend` action is requested:

```
$ ln -s /usr/lib/systemd/system/systemd-suspend-then-hibernate.service /etc/systemd/system/systemd-suspend.service
```

The latter changes the system-wide behavior of the `suspend` action, including when it is requested by applications other than GNOME.

##### Change critical battery level action

The settings panel does not provide an option for changing the critical battery level action. These settings have been removed from dconf as well. They are now managed by upower. Edit the upower settings in `/etc/UPower/UPower.conf`. Find these settings and adjust to your needs.

`/etc/UPower/UPower.conf`
```
PercentageLow=10
PercentageCritical=3
PercentageAction=2
CriticalPowerAction=HybridSleep
```

##### Power modes

Install the [power-profiles-daemon](CPU_frequency_scaling.md#power-profiles-daemon) optional dependency (of [gnome-control-center](https://archlinux.org/packages/?name=gnome-control-center)) for power profile support. Explicitly [starting/enabling](Help/Reading.md#control-of-systemd-units) the `power-profiles-daemon` service is unnecessary since *gnome-shell* and GNOME Settings both request its activation upon launching.

When the service is active, power profiles can be managed through the *Power* section of GNOME Settings and in the system menu.

#### Screencast

The built-in screenshot tool comes without the Screencast option by default. Install the [gst-plugin-pipewire](https://archlinux.org/packages/?name=gst-plugin-pipewire) optional dependency (of [gnome-shell](https://archlinux.org/packages/?name=gnome-shell)) to enable screen recording.

### Use a different window manager

GNOME Shell does not support using a different [window manager](Window_manager.md); however, [GNOME Flashback](GNOME/Flashback.md) provides sessions for Metacity and [Compiz](Compiz.md). Furthermore, it is possible to define your own [custom GNOME sessions](GNOME/Tips_and_tricks.md#custom-gnome-sessions) which use alternative components.

Replacing GNOME Shell with a different [Wayland compositor](https://wiki.archlinux.org/title/Wayland_compositor) will cause certain sections of [gnome-control-center](https://archlinux.org/packages/?name=gnome-control-center) (GNOME Settings) to populate incorrectly. *gnome-control-center* will work, but since [mutter](https://archlinux.org/packages/?name=mutter) (GNOME Shell) will not be available to provide settings for populating these sections, they will not have an effect or may not populate accurately with your settings. Sections affected are Bluetooth, display, and mouse/touchpad, to name a few.

## See also

- [Official Website](https://www.gnome.org/)
- [Contributing to GNOME, feature requests, bugs, code](https://blogs.gnome.org/tbernard/2021/06/15/community-power-2/)
- [Wikipedia article](https://en.wikipedia.org/wiki/GNOME)
- [GNOME-Shell Extensions](https://extensions.gnome.org/)
- [GNOME Shell Cheat Sheet](https://wiki.gnome.org/Projects/GnomeShell/CheatSheet)
- Customization (themes, icons...):
  - [Personalize GNOME](https://wiki.gnome.org/Personalization)
  - [GNOME Look](https://www.gnome-look.org/)
- GNOME applications:
  - [GNOME Apps Index](https://wiki.gnome.org/Apps)
  - [Wikipedia:GNOME Core Applications](https://en.wikipedia.org/wiki/GNOME_Core_Applications)
- GNOME Source/Mirrors:
  - [GNOME GitLab](https://gitlab.gnome.org/)
  - [GNOME Github Mirror](https://github.com/GNOME)
