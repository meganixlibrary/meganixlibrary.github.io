---
title: "Amarok"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Amarok"
license: "GFDL-1.3-or-later"
categories: ["Music", "KDE"]
revision: 857481
updated: "2025-12-20"
---

# Amarok

[Amarok](https://amarok.kde.org/) is a music player and organizer for Linux with an intuitive [Qt](Qt.md) interface that integrates very well with [KDE](KDE.md).

## Installation

[Install](Help/Reading.md#installation-of-packages) the [amarok](https://archlinux.org/packages/?name=amarok) package.

Amarok now depends on [gstreamer](https://archlinux.org/packages/?name=gstreamer) directly. See [GStreamer#Installation](GStreamer.md#installation) for information on codec support through plugins.

## Customization

### Integration with GNOME

See [Uniform look for Qt and GTK applications](Uniform_look_for_Qt_and_GTK_applications.md) for visual integration of the main GUI.

### Scripts and applets

New scripts and applets can be found either directly from within Amarok (*Tools > Script Manager > Get More Scripts*) or at [store.kde.org](https://store.kde.org/browse/cat/).

### Moodbar

The moodbar is a feature which turns your standard progress slider bar into a progress slider bar coloured depending on the mood of your track.

Install [moodbar](https://aur.archlinux.org/packages/moodbar/) (AUR).

Then go to *Settings > Configure Amarok* and check "Show moodbar in progress slider".

Since Amarok 2 does **not** generate moodfiles, you can follow [this tutorial](https://userbase.kde.org/Amarok/Manual/Various/Moodbar#Moodbar_File_Generation_Script) to create them yourself.

## SHOUTcast

To get SHOUTcast use the "SHOUTcast service" script. Start Amarok, go *Tools > Script Manager > Get More Scripts*, search for *SHOUTcast* install *Shoutcast Service*, restart Amarok. Then you have it in "Internet" context.

See also: [How can I use Amarok to stream to my own radio station?](https://userbase.kde.org/Amarok/Manual/Various/FAQ/en#How_can_I_use_Amarok_to_stream_to_my_own_radio_station.3F), which recommends [Internet DJ Console](https://idjc.sourceforge.net/), available as [idjc](https://aur.archlinux.org/packages/idjc/) (AUR).

## Ampache/MP3 streaming

If you are streaming MP3s directly or with the Ampache plugin, you are not able to seek in tracks if you are not using the [GStreamer](GStreamer.md) backend. Install the needed packages: [phonon-qt4-gstreamer](https://aur.archlinux.org/packages/phonon-qt4-gstreamer/) (AUR) [phonon-qt5-gstreamer](https://aur.archlinux.org/packages/phonon-qt5-gstreamer/) (AUR) [gst-libav](https://archlinux.org/packages/?name=gst-libav). Then go inside Amarok to *Settings > Configure Amarok > Playback > Configure Phonon >* *tab* *Backend*. Here make GStreamer the prefered backend.

## Collection database

Amarok 2.x can use Sqlite (default) or MySQL to store the collection database. Users with large collections and more demanding performance requirements might prefer to use MySQL.

### MySQL

For basic MySQL configuration refer to the [MariaDB](MariaDB.md) page.

When using Amarok with MySQL you need to create a MySQL user that can access the database. To do use, enter the following:

`# mysql -p -u root`
```
CREATE DATABASE amarokdb;
USE amarokdb;
GRANT ALL ON amarokdb.* TO amarokuser@localhost IDENTIFIED BY "password";
FLUSH PRIVILEGES;
quit
```

This creates a database called 'amarokdb' and a user with name 'amarokuser' with the password *password* who can access said database from localhost. If you want to connect to your database computer from a different computer, change the line to

```
GRANT ALL ON amarok.* TO amarokuser@'%' IDENTIFIED BY "password";
```

To configure Amarok to use MySQL, enter the Configure Amarok screen, choose Database and mark "use external MySQL database". Enter the server (usually "localhost" if on your local box, else the name of the remote box), the username ("amarokuser" in this example) and your chosen password-user. Do not forget to select the path to your music collection.

## Audio CD playback

If you are not using KDE as your Desktop Environment, Amarok may not have the utilities it needs to play back Audio CDs. [Install](Help/Reading.md#installation-of-packages) [audiocd-kio](https://archlinux.org/packages/?name=audiocd-kio) to obtain this functionality.

## Firefly/Daap share

To make Daap shares visible in Amarok enable the "DAAP Collection" plugin in the Amarok settings.

Install [nss-mdns](https://archlinux.org/packages/?name=nss-mdns) and complete the hosts line in `/etc/nsswitch.conf` to look like:

`/etc/nsswitch.conf`
```
hosts: files mdns4_minimal [NOTFOUND=return] nis dns mdns4
```

After that, [start](Help/Reading.md#control-of-systemd-units) `avahi-daemon.service`.

## See also

[List of applications/Multimedia#Audio players](List_of_applications/Multimedia/audio/audio-players.md)
