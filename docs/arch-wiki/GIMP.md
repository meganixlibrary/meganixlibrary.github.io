---
title: "GIMP"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/GIMP"
license: "GFDL-1.3-or-later"
categories: ["Image", "GNOME"]
revision: 869282
updated: "2026-03-16"
---

# GIMP

**Related articles**

- [GIMP/CMYK support](GIMP/CMYK_support.md)
- [List of applications/Multimedia#Raster graphics editors](List_of_applications/Multimedia/image.md#raster-graphics-editors)

[GIMP](https://en.wikipedia.org/wiki/GIMP) is a powerful raster image editing program, and commonly used for photo retouching, image composition, and general graphic design work. It can be used as a simple paint program, an expert quality photo retouching program, an online batch processing system, a mass production image renderer, an image format converter, etc.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [gimp](https://archlinux.org/packages/?name=gimp) package.

## Tips and tricks

### Captions

To caption an image follow these steps after inputting the desired text:

1. Click *Layer* and *Text to Path*
2. Click *Select* and *From Path*
3. Click *Select* and *Invert*
4. Click *Edit* and *Stroke Path*

### Create a circle

To draw a circle in GIMP follow these steps:

1. Select the *Ellipse tool* and hold `Shift`
2. Click *Edit* and *Fill with Color*
3. Click *Select* and *Shrink*
4. Press `Delete`

> **Tip:** *Grow* and *Border* give the same result.

### Photoshop behaviour

Since GIMP is highly configurable, it is possible to change the keybinds, and even the UI, to be more familiar to those who are used to the raster image editing program [Photoshop](https://en.wikipedia.org/wiki/Adobe_Photoshop).

Specifically the [GimpPs](https://github.com/doctormo/GimpPs) theme aims to make GIMP behave more like Photoshop, which you can install on top of GIMP.

Alternately, if you just want the keybinds, the relevant lines are included in the theme's `menurc` file, which you can then add to your local `~/.config/GIMP/2.10/menurc`.

There is also the [PhotoGIMP](https://github.com/Diolinux/PhotoGIMP) project, aiming to do to the same.

## Plugins

GIMP has an extensive [plugin system](https://docs.gimp.org/en/gimp-scripting.html), as well as a [Scheme](Scheme.md) interpreter which can be used to write *Script-Fu* scripts.

Most plugins are distributed via the [official repositories](https://archlinux.org/packages/?sort=&q=gimp-plugin) (for example, [gimp-plugin-gmic](https://archlinux.org/packages/?name=gimp-plugin-gmic)) and the [AUR](https://aur.archlinux.org/packages?K=gimp-plugin); some, but not all, are listed as optional dependencies of the [gimp](https://archlinux.org/packages/?name=gimp) package.

> **Note:** The Python-Fu plugin is not available on the version of GIMP distributed via the official repositories, since it requires [python2](https://aur.archlinux.org/packages/python2/) (AUR), which has reached end of life in 2020. To restore the functionality, [python2-gimp](https://aur.archlinux.org/packages/python2-gimp/) (AUR) can be used instead.

### Manual installation

If not distributed via the repositories, plugins can be compiled and installed using the `gimptool` executable.

To install a plugin from source:

```
$ gimptool --install source.c
```

To install a pre-compiled plugin:

```
$ gimptool --install-bin executable
```

To install a Script-Fu script:

```
$ gimptool --install-script script.scm
```

Further options may be found in the `gimptool --help` message.

### Packaging

Plugin packages should add their files to a directory with their name within `/usr/lib/gimp/3.0/plug-ins/`.

## Troubleshooting

### Green text

Add the following to `~/.config/GIMP/2.10/fonts.conf` if you see a green tint around letters with antialiasing enabled:

`~/.config/GIMP/2.10/fonts.conf`
```
<?xml version='1.0'?>
<!DOCTYPE fontconfig SYSTEM 'fonts.dtd'>
<fontconfig>
  <match target="font">
    <edit name="rgba" mode="assign">
      <const>none</const>
    </edit>
  </match>
</fontconfig>
```

### Hide Noto

Add the following to `~/.config/GIMP/2.10/fonts.conf` if you have [noto-fonts](https://archlinux.org/packages/?name=noto-fonts) installed and would like to remove them from GIMP's fonts list:

`~/.config/GIMP/2.10/fonts.conf`
```
<?xml version='1.0'?>
<!DOCTYPE fontconfig SYSTEM 'fonts.dtd'>
<fontconfig>
  <rejectfont>
    <glob>/usr/share/fonts/noto</glob>
  </rejectfont>
</fontconfig>
```

See [fonts-conf(5)](https://man.archlinux.org/man/fonts-conf.5) and [Font configuration#Whitelisting and blacklisting fonts](Font_configuration.md#whitelisting-and-blacklisting-fonts) for more information.

### PDF files

GIMP requires the [poppler-glib](https://archlinux.org/packages/?name=poppler-glib) library to open PDF files or it will report that they are unrecognised.

Since GIMP rasterizes PDF files right from the start, it will not exploit intrinsic PDF capabilities while editing them. Other programs (like [LibreOffice Draw](LibreOffice.md)) can be used to better edit PDF files.

### Global menu in KDE Plasma under Wayland

If you don't see the global menu in GIMP, make sure you have installed the packages from [KDE#Plasma 6 Global Menu not working with some applications](KDE/troubleshooting.md#plasma-6-global-menu-not-working-with-some-applications). If the problem still persists, use [environment variable](Environment_variables.md) to launch GIMP: `WAYLAND_DISPLAY= gimp`.

## See also

- [Official website](https://www.gimp.org)
- [debian:GIMP](https://wiki.debian.org/GIMP)
- [GIMP Forum](https://gimp-forum.net)
