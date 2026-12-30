---
title: "Zeitgeist"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Zeitgeist"
license: "GFDL-1.3-or-later"
categories: ["Search"]
revision: 813523
updated: "2024-07-30"
---

# Zeitgeist

[Zeitgeist](https://zeitgeist.freedesktop.org/) is a service which logs user activities and events, anywhere from files opened to websites visited or conversations held via email and more. It makes this information readily available for other applications to use in the form of timelines and statistics. See the [Wikipedia article](https://en.wikipedia.org/wiki/Zeitgeist_%28framework%29) for a more detailed description of Zeitgeist itself.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [zeitgeist](https://archlinux.org/packages/?name=zeitgeist) package, which includes the daemon and the datahub. The daemon receives metadata from data sources, and provides them to applications using D-Bus. The datahub provides passive plugins which insert events into Zeitgeist.

To configure what gets logged by Zeitgeist, install [activity-log-manager](https://archlinux.org/packages/?name=activity-log-manager) which provides a graphical user interface where you can filter out specific folders, file types, and applications.

To monitor and inspect Zeitgeist's log at a low level, install [zeitgeist-explorer](https://archlinux.org/packages/?name=zeitgeist-explorer) which provides a graphical user interface where you can see the events logged in real-time just like Wireshark.

### Data providers

The following applications are just a few examples of software able to send metadata to Zeitgeist. In some cases this functionality must be enabled manually.

- [pantheon-code](https://archlinux.org/packages/?name=pantheon-code)
- [pantheon-files](https://archlinux.org/packages/?name=pantheon-files)
- [pantheon-music](https://archlinux.org/packages/?name=pantheon-music)
- [Zim](Zim.md)

### Applications

The following applications can be used to browse or search for recent activity using the Zeitgeist engine:

- **GNOME Activity Journal** — Browse a chronological log of your activities and easily find files, contacts, etc.
  <https://launchpad.net/gnome-activity-journal> || [gnome-activity-journal](https://aur.archlinux.org/packages/gnome-activity-journal/) (AUR)

- **Recent Events applet (Cairo-Dock plugin)** — Applet for [Cairo-Dock](Cairo-Dock.md) using Zeitgeist.
  <https://www.glx-dock.org/> || [cairo-dock-plug-ins](https://archlinux.org/packages/?name=cairo-dock-plug-ins)

- **Synapse** — Semantic launcher written in Vala that you can use to start applications as well as find and access relevant documents and files by making use of the Zeitgeist engine.
  <https://launchpad.net/synapse-project> || [synapse](https://archlinux.org/packages/?name=synapse)

## See also

- **Catfish** — Versatile file searching tool. Can be powered by Zeitgeist.
  <https://docs.xfce.org/apps/catfish/start> || [catfish](https://archlinux.org/packages/?name=catfish)
