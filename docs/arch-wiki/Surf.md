---
title: "surf"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Surf"
license: "GFDL-1.3-or-later"
categories: ["Web browser", "Suckless"]
revision: 847834
updated: "2025-10-02"
---

# surf

[surf](https://surf.suckless.org/) is a simple web browser based on [WebKit/GTK](List_of_applications/Internet.md). It is able to display websites and follow links. It supports the XEmbed protocol which makes it possible to embed it in another application. Furthermore, one can point surf to another URI by setting its XProperties.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [surf](https://aur.archlinux.org/packages/surf/) (AUR) package. Due to the absence of releases since 2021, you may want to try the [surf-git](https://aur.archlinux.org/packages/surf-git/) (AUR) package for the development version.

Optionally also install the [dmenu](https://archlinux.org/packages/?name=dmenu) package for URL-bar

## Configuration

surf is configured through its `config.h` file. A sample `config.def.h` file is included with the source and should be instructive.

As with other packages such as [dwm](Dwm.md), consider using the Arch Build System ([ABS](https://wiki.archlinux.org/title/Arch_build_system)) and maintaining your own [PKGBUILD](https://wiki.archlinux.org/title/PKGBUILD) with sources and md5sums for your own configuration and source files.

## Extended usage

### Patches & additional features

There are many user-created [patches](https://surf.suckless.org/patches/) available from the offical site that greatly extend the functionality of surf. Patches can be applied to both the source `surf.c` file and the `config.h` file:

```
$ cd src/surf-version/
$ patch -p1 < path/to/patch.diff
```

### Tabbed browsing

The [tabbed-git](https://aur.archlinux.org/packages/tabbed-git/) (AUR) program can be used with surf to create a simple tabbed browsing experience.

A basic set-up:

```
$ tabbed surf -e
```

Note that to achieve a similar effect to Firefox or Chromium where upon closing the last tab, the browser exits, use instead:

```
$ tabbed -c surf -e
```

See man page [tabbed(1)](https://manpages.debian.org/latest/suckless-tools/tabbed.1.en.html) for more details and possibilities.

## Troubleshooting

### Fuzzy font in Github

Install [gnu-free-fonts](https://archlinux.org/packages/?name=gnu-free-fonts) or add this in your `~/.config/fontconfig/fonts.conf` inside the fontconfig-tags:

```
 <selectfont>
   <rejectfont>
     <pattern>
       <patelt name="family">
         <string>Clean</string>
       </patelt>
     </pattern>
   </rejectfont>
 </selectfont>
```

## See also

- [surf's official website](https://surf.suckless.org/)
- [dmenu](Dmenu.md) - Simple application launcher from the developers of dwm
- [Hacking surf thread](https://bbs.archlinux.org/viewtopic.php?id=167804/)
