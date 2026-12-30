---
title: "Bottles"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Bottles"
license: "GFDL-1.3-or-later"
categories: ["Emulation", "Gaming"]
revision: 884143
updated: "2026-09-01"
---

# Bottles

**Related articles**

- [Wine](Wine.md)
- [Proton](Steam.md#proton-steam-play)

> **This article or section is a candidate for merging with [Wine](Wine.md).** **Notes:** Not enough content for a standalone article. (Discuss in [Talk:Bottles](https://wiki.archlinux.org/title/Talk:Bottles))

Bottles is a graphical [Wine](Wine.md) prefix manager written in Python using the GTK framework. It can be used to easily create and manage Wine prefixes as well as automatically handling the installation of various Wine runners and Windows dependencies.

## Installation

> **Note:** The Bottles developers strongly [recommend](https://docs.usebottles.com/getting-started/installation) that users install Bottles through [Flatpak](Flatpak.md) as it is used for sandboxing.

Install Bottles from Flatpak using the following command:

```
$ flatpak install com.usebottles.bottles
```

Alternatively, Bottles is also available as [bottles](https://aur.archlinux.org/packages/bottles/) (AUR) and [bottles-git](https://aur.archlinux.org/packages/bottles-git/) (AUR).

## Usage

Bottles has an extensive documentation available. Check <https://docs.usebottles.com/getting-started/first-run> for first steps.

## See also

- [Project homepage](https://usebottles.com/)
- [Project Github repository](https://github.com/bottlesdevs/Bottles)
- [Project documentation](https://docs.usebottles.com/)
