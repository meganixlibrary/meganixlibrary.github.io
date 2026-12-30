---
title: "KDE: Applications"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/KDE#Applications"
license: "GFDL-1.3-or-later"
aliases: ["KDE4", "KWin"]
categories: ["KDE"]
revision: 888518
updated: "2026-10-22"
part_of: "KDE.md"
---

# KDE: Applications

The KDE project provides a suite of applications that integrate with the Plasma desktop. See the [kde-applications](https://archlinux.org/groups/x86_64/kde-applications/) group for a full listing of the available applications. Also see [Category:KDE](../Category/KDE.md) for related KDE application pages.

Aside from the programs provided in KDE Applications, there are many other applications available that can complement the Plasma desktop. Some of these are discussed below.

## System administration

### Terminate Xorg server through KDE System Settings

Navigate to the submenu *System Settings > Keyboard > Advanced (tab) > Key sequence to kill the X server* and ensure that the checkbox is ticked.

### KCM

KCM stands for *KC*onfig *M*odule. KCMs can help you configure your system by providing interfaces in System Settings, or through the command line with *kcmshell6*. Some applications bundle their configuration modules, while others need to be installed separately:

- **sddm-kcm** — KDE Configuration Module for [SDDM](../SDDM.md).
  <https://invent.kde.org/plasma/sddm-kcm> || [sddm-kcm](https://archlinux.org/packages/?name=sddm-kcm)

- **kde-gtk-config** — GTK2 and GTK3 Configurator for KDE.
  <https://invent.kde.org/plasma/kde-gtk-config> || [kde-gtk-config](https://archlinux.org/packages/?name=kde-gtk-config)

More KCMs can be found at [linux-apps.com](https://www.linux-apps.com/find?search=kcm).

## Desktop search

KDE implements desktop search with software called [Baloo](../Baloo.md), a file indexing and searching solution.

## Web browsers

The following web browsers can integrate with Plasma:

- **[Konqueror](https://en.wikipedia.org/wiki/Konqueror)** — Part of the KDE project, supports two rendering engines – KHTML and the [Chromium](../Chromium.md)-based Qt WebEngine.
  <https://konqueror.org/> || [konqueror](https://archlinux.org/packages/?name=konqueror)

- **[Falkon](https://en.wikipedia.org/wiki/Falkon)** — A Qt web browser with Plasma integration features, previously known as Qupzilla. It uses Qt WebEngine.
  <https://userbase.kde.org/Falkon/> || [falkon](https://archlinux.org/packages/?name=falkon)

- **[Chromium](../Chromium.md)** — Chromium and Chrome can be configured to better integrate with Plasma; see [Chromium#KDE integration](../Chromium.md#kde-integration).
  <https://www.chromium.org/> || [chromium](https://archlinux.org/packages/?name=chromium)

- **[Firefox](../Firefox.md)** — Firefox can be configured to better integrate with Plasma; see [Firefox#KDE integration](../Firefox/configuration.md#kde-integration).
  <https://mozilla.org/firefox> || [firefox](https://archlinux.org/packages/?name=firefox)

> **Tip:** Starting from Plasma 5.13, there is an official browser extension for [Firefox](../Firefox.md), [Chromium](../Chromium.md), Edge and [Vivaldi](../Vivaldi.md) to integrate with Plasma. It provides media playback control from the Plasma tray, download notifications, and the find open tabs feature in KRunner. [Install](../Help/Reading.md#installation-of-packages) [plasma-browser-integration](https://archlinux.org/packages/?name=plasma-browser-integration) and the corresponding browser extension. See [details on Plasma wiki](https://community.kde.org/Plasma/Browser_Integration).

> **Note:** Regardless of installation status, Plasma Browser Integration uses a background service called “Plasma Browser Integration Flatpak Integration” to create data for [flatpak](../Flatpak.md) browsers in `~/.var/app` that repopulates even after removal through flatpak and directory commands. This service can be disabled through “Background Services” in KRunner. See [details on the KDE thread.](https://discuss.kde.org/t/krunner-is-placing-search-results-in-var-app/38884/8)

## PIM

KDE offers its own stack for [personal information management](https://en.wikipedia.org/wiki/Personal_information_management) (PIM). This includes emails, contacts, calendars, etc. To install all the PIM packages, you could use the [kde-pim](https://archlinux.org/groups/x86_64/kde-pim/) package group or the [kde-pim-meta](https://archlinux.org/packages/?name=kde-pim-meta) meta package.

### Akonadi

Akonadi is a system meant to act as a local cache for PIM data, regardless of its origin, which can be then used by other applications. This includes the user's emails, contacts, calendars, events, journals, alarms, notes, and so on. Akonadi does not store any data by itself: the storage format depends on the nature of the data (for example, contacts may be stored in vCard format).

Install [akonadi](https://archlinux.org/packages/?name=akonadi). For additional addons, install [kdepim-addons](https://archlinux.org/packages/?name=kdepim-addons).

#### SQLite

By default Akonadi will use [SQLite](../SQLite.md) and store the database in `~/.local/share/akonadi/akonadi.db`. To configure Akonadi to use SQLite explicitly, [edit](../Help/Reading.md#append-add-create-edit) the Akonadi configuration file to match the configuration below:

`~/.config/akonadi/akonadiserverrc`
```
[%General]
Driver=QSQLITE
```

> **Note:** When Akonadi starts, it will create the `[QSQLITE]` section and set the appropriate variables in it.

#### PostgreSQL

Akonadi supports either using the existing system-wide [PostgreSQL](../PostgreSQL.md) instance, i.e. `postgresql.service`, or running a PostgreSQL instance with user privileges and the database in `~/.local/share/akonadi/db_data/`.

##### Per-user PostgreSQL instance

[Install](../Help/Reading.md#installation-of-packages) [postgresql](https://archlinux.org/packages/?name=postgresql) and [postgresql-old-upgrade](https://archlinux.org/packages/?name=postgresql-old-upgrade).

[Edit](../Help/Reading.md#append-add-create-edit) the Akonadi configuration file so that it has the following contents:

`~/.config/akonadi/akonadiserverrc`
```
[%General]
Driver=QPSQL
```

> **Note:**
> - When Akonadi starts, it will create the `[QPSQL]` section and set the appropriate variables in it.
> - The database will be stored in `~/.local/share/akonadi/db_data/`.

Start Akonadi with `akonadictl start`, and check its status: `akonadictl status`.

> **Note:**
> - Starting with [akonadi](https://archlinux.org/packages/?name=akonadi) 19.08.0-1, the PostgreSQL database cluster in `~/.local/share/akonadi/db_data/` will get automatically upgraded when a major PostgreSQL version upgrade is detected.
> - For previous [akonadi](https://archlinux.org/packages/?name=akonadi) versions, major PostgreSQL version upgrades will require a manual database upgrade. Follow the [update instructions on KDE UserBase Wiki](https://userbase.kde.org/Akonadi/Postgres_update). Make sure to adjust the paths to PostgreSQL binaries to those used by [postgresql](https://archlinux.org/packages/?name=postgresql) and [postgresql-old-upgrade](https://archlinux.org/packages/?name=postgresql-old-upgrade), see [PostgreSQL#Upgrading PostgreSQL](../PostgreSQL.md#upgrading-postgresql).

##### System-wide PostgreSQL instance

This requires an already configured and running [PostgreSQL](../PostgreSQL.md).

Create a PostgreSQL user account for your user:

```
[postgres]$ createuser username
```

Create a database for Akonadi:

```
[postgres]$ createdb -O username -E UTF8 --locale=C -T template0 akonadi-username
```

[Edit](../Help/Reading.md#append-add-create-edit) the Akonadi configuration file to match the configuration below:

`~/.config/akonadi/akonadiserverrc`
```
[%General]
Driver=QPSQL

[QPSQL]
Host=/run/postgresql
Name=akonadi-username
StartServer=false
```

> **Note:** Custom port, username and password can be specified with options `Port=`, `User=`, `Password=` in the `[QPSQL]` section.

Start Akonadi with `akonadictl start`, and check its status: `akonadictl status`.

#### MySQL

For Akonadi to run a managed [MariaDB](../MariaDB.md) instance (see [MySQL](../MySQL.md) for alternative providers) with the database stored in `~/.local/share/akonadi/db_data/`, [edit](../Help/Reading.md#append-add-create-edit) the Akonadi configuration file to match the configuration below:

`~/.config/akonadi/akonadiserverrc`
```
[%General]
Driver=QMYSQL
```

> **Note:** If Akonadi cannot find `/usr/bin/mysqld` upon first start, it will fall back to using SQLite.

##### System-wide MySQL instance

Akonadi supports using the system-wide [MySQL](../MySQL.md) for its database.[\[9\]](https://techbase.kde.org/KDE_PIM/Akonadi#Can_Akonadi_use_a_normal_MySQL_server_running_on_my_system.3F)

> **This article or section needs expansion.** **Reason:** Add instructions. (Discuss in [Talk:KDE](https://wiki.archlinux.org/title/Talk:KDE))

`~/.config/akonadi/akonadiserverrc`
```
[%General]
Driver=QMYSQL

[QMYSQL]
Host=
Name=akonadi_username
Options="UNIX_SOCKET=/run/mysqld/mysqld.sock"
StartServer=false
```

#### Disabling Akonadi

Users who want to disable Akonadi would need to not start any KDE applications that rely on it. See this [section in the KDE userbase](https://userbase.kde.org/Akonadi#Disabling_the_Akonadi_subsystem) for more information.

## KDE Connect

[KDE Connect](https://community.kde.org/KDEConnect) provides several features to connect your [Android](../Android.md) or [iOS](../IOS.md) phone with your Linux desktop:

- Share files and URLs to/from KDE from/to any app, without wires.
- Touchpad emulation: Use your phone screen as your computer's touchpad.
- Notifications sync (4.3+): Read your Android notifications from the desktop.
- Shared clipboard: copy and paste between your phone and your computer.
- Multimedia remote control: Use your phone as a remote for Linux media players.
- Wi-Fi connection: no USB or Bluetooth needed.
- RSA Encryption: Your information is safe.

You will need to install KDE Connect both on your computer and on your phone. For PC, [install](../Help/Reading.md#installation-of-packages) the [kdeconnect](https://archlinux.org/packages/?name=kdeconnect) package. For Android, install KDE Connect from [Google Play](https://play.google.com/store/apps/details?id=org.kde.kdeconnect_tp) or from [F-Droid](https://f-droid.org/packages/org.kde.kdeconnect_tp/). If you want to browse your phone's filesystem, you need to [install](../Help/Reading.md#installation-of-packages) [sshfs](https://archlinux.org/packages/?name=sshfs) as well and configure filesystem exposes in your Android app. For iOS, install KDE Connect from the [App Store](https://apps.apple.com/app/kde-connect/id1580245991). Not all features from the Android version are available on the iOS version.

To use remote input functionality on a Plasma Wayland session, the [xdg-desktop-portal](https://archlinux.org/packages/?name=xdg-desktop-portal) package is required.

It is possible to use KDE Connect even if you do not use the Plasma desktop. For GNOME users, better integration can be achieved by installing [gnome-shell-extension-gsconnect](https://aur.archlinux.org/packages/gnome-shell-extension-gsconnect/) (AUR) instead of [kdeconnect](https://archlinux.org/packages/?name=kdeconnect). To start the KDE Connect daemon manually, execute `/usr/bin/kdeconnectd`.

If you use a [firewall](../Category/Firewalls.md), you need to open UDP and TCP ports `1714` through `1764`.

Sometimes, KDE Connect will not detect a phone. You can restart the services by running `killall kdeconnectd` and then opening kdeconnect in system settings or running `kdeconnect-cli --refresh` followed by `kdeconnect-cli -l`. You can also use *Pair new device > Add devices by IP* on KDE Connect for Android.
