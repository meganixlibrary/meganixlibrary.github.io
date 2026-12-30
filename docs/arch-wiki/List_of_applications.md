---
title: "List of applications"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/List_of_applications"
license: "GFDL-1.3-or-later"
aliases: ["Common Applications"]
categories: ["Applications", "Lists of software"]
revision: 887403
updated: "2026-10-09"
---

# List of applications

[Documents](List_of_applications/Documents.md) – [Internet](List_of_applications/Internet.md) – [Multimedia](List_of_applications/Multimedia.md) – [Science](List_of_applications/Science.md) – [Security](List_of_applications/Security.md) – [Utilities](List_of_applications/Utilities.md) – [Other](List_of_applications/Other.md)

**Related articles**

- [Core utilities](Core_utilities.md)
- [List of games](List_of_games.md)

This article is a general list of applications sorted by category, as a reference for those looking for packages. Many sections are split between console and graphical applications. Applications listed in "Console" sections can have graphical front-ends, official ones are currently omitted.

> **Tip:**
> - Please consider [installing](Help/Reading.md#installation-of-packages) the [pkgstats](https://wiki.archlinux.org/title/Pkgstats) package, which provides a [timer](Systemd/Timers.md) that sends a list of the packages installed on your system, along with the architecture and the mirrors you use, to the Arch Linux developers in order to help them prioritize their efforts and make the distribution even better. The information is sent anonymously and cannot be used to identify you. You can view the collected data at the [Statistics page](https://pkgstats.archlinux.de/packages). More information is available in [this forum thread](https://bbs.archlinux.org/viewtopic.php?id=105431).
> - Daemon packages usually include the relevant systemd unit file to [start](Help/Reading.md#control-of-systemd-units); some packages even include different ones. After installation `pacman -Qql package | grep -Fe .service -e .socket` can be used to check and find the relevant one.

The content is split into the following subpages for individual categories (also accessible via the navigation bar at the top of the page and each subpage):

- [/Documents](List_of_applications/Documents.md)
- [/Internet](List_of_applications/Internet.md)
- [/Multimedia](List_of_applications/Multimedia.md)
- [/Science](List_of_applications/Science.md)
- [/Security](List_of_applications/Security.md)
- [/Utilities](List_of_applications/Utilities.md)
- [/Other](List_of_applications/Other.md)

## Generic software lists

- [Wikipedia:Portal:Free and open-source software](https://en.wikipedia.org/wiki/Portal:Free_and_open-source_software)
- [Wikipedia:List of free and open-source software packages](https://en.wikipedia.org/wiki/List_of_free_and_open-source_software_packages)
- [Wikipedia:List of GNU packages](https://en.wikipedia.org/wiki/List_of_GNU_packages)
- [AlternativeTo](https://alternativeto.net/browse/all/?platform=linux) — Linux alternatives to popular applications
- [Awesome Linux Software](https://github.com/luong-komorebi/Awesome-Linux-Software) — Collection of Linux applications and tools
- [Linux Alternative Project](https://www.linuxalt.com/) — Linux equivalents to Windows software
- [Linux Links Directory](https://www.linuxlinks.com/links/Software/) — Linux applications directory
- [Open Source Alternative](https://www.osalt.com/) — Alternatives to commercial software

## Software lists of other distributions

- [AppImageHub](https://appimage.github.io/)
- [Flathub](https://flathub.org/)
- [Snapcraft](https://snapcraft.io/)
- [Debian packages](https://packages.debian.org) and [screenshots](https://screenshots.debian.net)
- [Fedora packages](https://packages.fedoraproject.org)
- [Gentoo packages](https://packages.gentoo.org/)
- [openSUSE Software](https://software.opensuse.org/)
- [Ubuntu packages](https://packages.ubuntu.com/)

## Specialized software lists

- [awesome-linuxaudio](https://github.com/nodiscc/awesome-linuxaudio) — Software for audio and video production
- [awesome-selfhosted](https://github.com/Kickball/awesome-selfhosted) — Network services and web applications
- [awesome-shell](https://github.com/alebcay/awesome-shell) — Command-line frameworks, toolkits and guides
- [awesome-sysadmin](https://github.com/n1trux/awesome-sysadmin) — Software for system administrators
- [GNOME applications](https://apps.gnome.org/)
- [awesome-gnome](https://github.com/Kazhnuz/awesome-gnome) — All-things GNOME software list
- [awesome-gtk](https://github.com/valpackett/awesome-gtk) — All-things GTK software list
- [KDE applications](https://apps.kde.org/)
- [awesome-kde](https://github.com/francoism90/awesome-kde) — All-things KDE software list
- [awesome-qt](https://github.com/JesseTG/awesome-qt) **(archived)** — All-things Qt software list
- [Inconsolation](https://inconsolation.wordpress.com/index/) — Lightweight and minimalist applications reviews
- [K.Mandla's blog](https://kmandla.wordpress.com/software/) — Console applications screenshots and reviews
- [Libre Projects](https://libreprojects.net/) — Open-source hosted web services
- [LinApp](https://web.archive.org/web/20200530213904/http://lin-app.com/) — Commercial applications and games for Linux
- [PRISM Break](https://prism-break.org/en/all/) — Software against mass surveillance
- [Privacy Guides](https://www.privacyguides.org/en/tools/) — Ad-free articles and recommendations about privacy tools and services

## Software forges

From [Wikipedia](https://en.wikipedia.org/wiki/Forge_%28software%29):

a *forge* is a web-based collaborative software platform for both developing and sharing computer applications.

For a list of self-hostable software forges, see [List of applications/Utilities#Code forges](List_of_applications/Utilities/development.md#code-forges).

- [Codeberg](https://codeberg.org/)
- [GitHub](https://github.com/explore)
- [GitLab](https://gitlab.com/explore)
- [Launchpad](https://launchpad.net/)
- [SourceHut](https://sourcehut.org/)
