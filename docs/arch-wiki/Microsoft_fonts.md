---
title: "Microsoft fonts"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Microsoft_fonts"
license: "GFDL-1.3-or-later"
categories: ["Fonts"]
revision: 883283
updated: "2026-08-14"
---

# Microsoft fonts

**Related articles**

- [Metric-compatible fonts](Metric-compatible_fonts.md)
- [Fonts](Fonts.md)
- [Font configuration](Font_configuration.md)
- [Java Runtime Environment Fonts](Java_Runtime_Environment_fonts.md)

This article explains how to install TrueType Microsoft fonts and emulate Windows' font rendering.

> **Tip:** See [Metric-compatible fonts](Metric-compatible_fonts.md) for alternatives.

## Installation

### Automatic installation

> **Note:** These packages automatically fetch the Windows Enterprise 90-day evaluation edition ISO and extract the required fonts from it at build time.

The easiest way to install the fonts is by installing one of the following:

- [win11fonts-auto](https://aur.archlinux.org/packages/win11fonts-auto/) (AUR) — Windows 11 fonts
- [win10fonts-auto](https://aur.archlinux.org/packages/win10fonts-auto/) (AUR) — Windows 10 fonts
- [ttf-vista-fonts](https://aur.archlinux.org/packages/ttf-vista-fonts/) (AUR) — Vista and Office 2007 fonts

### Current packages

> **Note:** These packages require manually acquiring the fonts from either [a Windows partition](Microsoft_fonts.md#using-fonts-from-a-windows-partition) or [extracting them from a Windows and/or Office 2007 ISO](Microsoft_fonts.md#extracting-fonts-from-a-windows-iso) beforehand. Consult the corresponding [PKGBUILDs](https://wiki.archlinux.org/title/PKGBUILD) for details.

- [ttf-ms-win11](https://aur.archlinux.org/packages/ttf-ms-win11/) (AUR) / [win11fonts-auto](https://aur.archlinux.org/packages/win11fonts-auto/) (AUR) — Windows 11 fonts
- [ttf-ms-win10](https://aur.archlinux.org/packages/ttf-ms-win10/) (AUR) / [win10fonts-auto](https://aur.archlinux.org/packages/win10fonts-auto/) (AUR) — Windows 10 fonts
- [ttf-ms-win8](https://aur.archlinux.org/packages/ttf-ms-win8/) (AUR) — Windows 8.1 fonts
- [ttf-win7-fonts](https://aur.archlinux.org/packages/ttf-win7-fonts/) (AUR) — Windows 7 fonts
- [ttf-ms-office365](https://aur.archlinux.org/packages/ttf-ms-office365/) (AUR) — Office 365 fonts
- [ttf-office-2007-fonts](https://aur.archlinux.org/packages/ttf-office-2007-fonts/) (AUR) — Office 2007 fonts

### Using fonts from a Windows partition

If there is a Windows partition mounted, its fonts can be used directly. There are a few options on how to do this (assuming the Windows `C:\` drive is mounted at `/windows`):

- Using a symlink:

```
# ln -s /windows/Windows/Fonts /usr/local/share/fonts/WindowsFonts
```

> **Note:** Users of [google-chrome](https://aur.archlinux.org/packages/google-chrome/) (AUR) should opt to not use this method, because symlinked fonts can cause Chrome to crash.

- Copying the files to `/usr/local/share/fonts/`:

```
# mkdir -p /usr/local/share/fonts/WindowsFonts
# cp -r /windows/Windows/Fonts/* /usr/local/share/fonts/WindowsFonts/
# chmod -R 644 /usr/local/share/fonts/WindowsFonts/*
```

- Using a bind mount:

```
# mount --bind /windows/Windows/Fonts /usr/local/share/fonts/WindowsFonts
```

To make this permanent, edit the [fstab](Fstab.md) file like so:

`/etc/fstab`
```
/windows/Windows/Fonts    /usr/local/share/fonts/WindowsFonts    none    bind    0    0
```

See [mount(8) § Bind mount operation](https://man.archlinux.org/man/mount.8#Bind_mount_operation) for more details.

Keep in mind that it may be necessary to apply a workaround for [system compressed files](NTFS-3G.md#unsupported-reparse-point) in order to read the font files.

After choosing one of these options, regenerate the fontconfig cache:

```
# fc-cache --force
# fc-cache-32 --force
```

### Extracting fonts from a Windows ISO

The fonts can also be found in a Windows ISO file. The format of the image file containing the fonts in the ISO is either WIM (*Windows Imaging Format*) if the ISO is downloaded online or ESD (*Windows Electronic Software Download*) if it is built with Windows' *Media Creation Tool*. Extract the `sources/install.esd` or the `sources/install.wim` file from the *.iso* and look for a `Windows/Fonts` directory within this file. It can be extracted using [7z](7-Zip.md) or *wimextract* (in [wimlib](https://archlinux.org/packages/?name=wimlib)). See an example below using *7z*:

```
$ 7z e WinXY_YYMM_English_x64.iso sources/install.wim
$ 7z e install.wim 1/Windows/{Fonts/"*".{ttf,ttc},System32/Licenses/neutral/"*"/"*"/license.rtf} -ofonts/
```

The fonts and the license will be located in the `fonts` directory.

### Legacy packages

> **Note:** The fonts provided by these packages are out-of-date and are missing modern hinting instructions and the full character sets, but has the benefit of not needing user provided font files. It is recommended to use the packages from [#Current packages](Microsoft_fonts.md#current-packages) instead.

[ttf-ms-fonts](https://aur.archlinux.org/packages/ttf-ms-fonts/) (AUR) includes:

- [Andalé Mono](https://en.wikipedia.org/wiki/Andal%C3%A9_Mono)
- [Arial](https://en.wikipedia.org/wiki/Arial)
- [Arial Black](https://en.wikipedia.org/wiki/Arial_Black)
- [Comic Sans](https://en.wikipedia.org/wiki/Comic_Sans)
- [Courier New](https://en.wikipedia.org/wiki/Courier_New)
- [Georgia](https://en.wikipedia.org/wiki/Georgia_%28typeface%29)
- [Impact](https://en.wikipedia.org/wiki/Impact_%28typeface%29)
- [Lucida Sans](https://en.wikipedia.org/wiki/Lucida_Sans)
- [Lucida Console](https://en.wikipedia.org/wiki/Lucida_Console)
- [Microsoft Sans Serif](https://en.wikipedia.org/wiki/Microsoft_Sans_Serif)
- [Times New Roman](https://en.wikipedia.org/wiki/Times_New_Roman)
- [Trebuchet](https://en.wikipedia.org/wiki/Trebuchet_MS)
- [Verdana](https://en.wikipedia.org/wiki/Verdana)
- [Webdings](https://en.wikipedia.org/wiki/Webdings)

> **Warning:** According to [original Microsoft's End User License Agreement](https://web.archive.org/web/20020227054122/www.microsoft.com/typography/fontpack/eula.htm), there are *some* legal limitations when using the above fonts.

You can also obtain [ttf-tahoma](https://aur.archlinux.org/packages/ttf-tahoma/) (AUR) which, as you might expect, contains [Tahoma](https://en.wikipedia.org/wiki/Tahoma_%28typeface%29).

[ttf-vista-fonts](https://aur.archlinux.org/packages/ttf-vista-fonts/) (AUR) includes:

- [Calibri](https://en.wikipedia.org/wiki/Calibri)
- [Cambria](https://en.wikipedia.org/wiki/Cambria_%28typeface%29)
- [Candara](https://en.wikipedia.org/wiki/Candara)
- [Consolas](https://en.wikipedia.org/wiki/Consolas)
- [Constantia](https://en.wikipedia.org/wiki/Constantia_%28typeface%29)
- [Corbel](https://en.wikipedia.org/wiki/Corbel_%28typeface%29)

## Fontconfig rules useful for MS Fonts

### Rule mapping for similar fonts

Often websites specify the fonts using generic names (helvetica, courier, times or times new roman) and a rule in fontconfig maps these names to free fonts (Liberation, Google CrOS, GUST TeX Gyre...). The substitutions are defined in `/etc/fonts/conf.d/30-metric-aliases.conf`.

To make full use of the Ms Windows fonts it is necessary to create a rule mapping those generic names to the Ms Windows specific fonts contained in the various packages above:

```
<?xml version="1.0"?>
<!DOCTYPE fontconfig SYSTEM "fonts.dtd">
<fontconfig>
       <alias binding="same">
         <family>Helvetica</family>
         <accept>
         <family>Arial</family>
         </accept>
       </alias>
       <alias binding="same">
         <family>Times</family>
         <accept>
         <family>Times New Roman</family>
         </accept>
       </alias>
       <alias binding="same">
         <family>Courier</family>
         <accept>
         <family>Courier New</family>
         </accept>
       </alias>
</fontconfig>
```

It is also useful to associate serif,sans-serif,monospace fonts in your favourite browser to MS fonts.

### Disable embedded bitmap fonts

Some Microsoft TTF fonts such as Calibri and Cambria contain embedded bitmap fonts for specific font sizes, which are not anti-aliased. If embedded bitmaps are enabled, the fonts are not anti-aliased at those specific sizes. Embedded bitmap fonts can be [disabled in the font configuration](Font_configuration.md#disable-bitmap-fonts).

## Known issues

### Symbols not displaying properly with Poppler-based PDF readers

The TrueType Microsoft font for Symbol ([Wikipedia:Symbol (typeface)](https://en.wikipedia.org/wiki/Symbol_%28typeface%29)) are buggy with Poppler, math symbols may not display correctly in Poppler-based PDF readers.
