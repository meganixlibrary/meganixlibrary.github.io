---
title: "Ktorrent"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Ktorrent"
license: "GFDL-1.3-or-later"
categories: ["BitTorrent", "KDE"]
revision: 880715
updated: "2026-07-04"
---

# Ktorrent

[KTorrent](https://www.kde.org/applications/internet/ktorrent/) is the [BitTorrent](Category/BitTorrent.md) client for [KDE](KDE.md). Note that [ktorrent does not support local peer discovery](https://discuss.kde.org/t/ktorrent-cannot-find-peers-in-my-local-network/33763).

## Installation

[Install](Help/Reading.md#installation-of-packages) [ktorrent](https://archlinux.org/packages/?name=ktorrent) package.

## Troubleshooting

### Unable to see some bottom panel tools

To be able to show any information about the files, seeders, leechers and the current trackers, [install](Help/Reading.md#installation-of-packages) the optional dependency [geoip](https://archlinux.org/packages/?name=geoip). It is advised to enable DHT inside the Settings to avoid slow speeds and low amount of seeders.

## Script to manage it in command line

Since KTorrent is a GUI only application, it fortunately has a DBUS interface, so you can use scripts to manage it in command line (i.e. from SSH). See the following [linuxquestions forum answer](https://www.linuxquestions.org/questions/linux-software-2/terminal-commands-for-ktorrent-4175441715/#post4851070) for details.
