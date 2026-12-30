---
title: "Digikam"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Digikam"
license: "GFDL-1.3-or-later"
categories: ["Image", "KDE"]
revision: 851110
updated: "2025-10-28"
---

# Digikam

[Digikam](https://en.wikipedia.org/wiki/Digikam) is a KDE-based image organizer with built-in editing features via a plugin architecture.

## Installation

[Install](Help/Reading.md#installation-of-packages) [digikam](https://archlinux.org/packages/?name=digikam).

### Non-KDE Installations

In order to allow icons to display (no missing icons) correctly when you are not running a KDE desktop environment you must install a KDE icon theme and activate it in Digikam's settings.

[Install](Help/Reading.md#installation-of-packages) [breeze-icons](https://archlinux.org/packages/?name=breeze-icons)

Once installed you should configure Digikam to use the icons:

1. Navigate to *Settings > Configure digiKam > Miscellaneous*
2. Now in *Appearance*, select *"Breeze"* or *"Breeze Dark"* as *Icon Theme*

Restart Digikam and enjoy consistent icons within the app.

## Troubleshooting

### Unreadable tool tips

DigiKam has its own widget style setting. If tooltips are either blank (empty rectangles), or unreadable due to a poor foreground and background combination, choose a different widget style:

1. Navigate to *Settings > Configure digiKam > Miscellaneous*
2. Now in *Appearance*, choose *"Breeze"* as *Widget Style*

From Digikam's [documentation](https://docs.digikam.org/en/setup_application/miscs_settings.html#appearance-settings):

Breeze style is the best choice under all desktop.

### MariaDB / MySQL

To use MariaDB or MySQL to store the digiKam database, you must [Install](Help/Reading.md#installation-of-packages) [mariadb-clients](https://archlinux.org/packages/?name=mariadb-clients)
