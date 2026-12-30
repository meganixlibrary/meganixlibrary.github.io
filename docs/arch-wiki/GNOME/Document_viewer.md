---
title: "GNOME/Document viewer"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/GNOME/Document_viewer"
license: "GFDL-1.3-or-later"
aliases: ["Evince"]
categories: ["Office", "GNOME"]
revision: 859032
updated: "2025-12-28"
---

# GNOME/Document viewer

[Document viewer](https://en.wikipedia.org/wiki/Evince) is specifically designed to support the following file formats: [PDF, PostScript, DjVu](../PDF,_PS_and_DjVu.md), tiff, dvi, XPS, SyncTex support with gedit, comics books (cbr,cbz,cb7 and cbt). For a comprehensive list of formats supported, see [Supported Document Formats](https://wiki.gnome.org/Apps/Evince/SupportedDocumentFormats).

Document viewer uses the poppler library as a backend.

> **Note:** Document viewer was previously known as [Evince](https://wiki.gnome.org/Apps/Evince) until the application was given new descriptive names, one for each supported language. The name *Evince* is still used in numerous places such as the executable name, some package names, some desktop entries, and some GSettings schemas.

## Installation

[Install](../Help/Reading.md#installation-of-packages) the [evince](https://archlinux.org/packages/?name=evince) package.

> **Tip:** Evince installs the [gnome-desktop](https://archlinux.org/packages/?name=gnome-desktop) as a dependency: for a standalone version, install [evince-no-gnome](https://aur.archlinux.org/packages/evince-no-gnome/) (AUR).

## Troubleshooting

### Zoom-in is limited

Increasing Evince's page cache size allows you to zoom in further, which is handy for large documents. By default the setting is set to 50MiB. Increasing the page cache size obviously increases Evince's memory consumption when zoomed-in.

The following command increases the page cache size to one gigabyte:

```
$ gsettings set org.gnome.Evince page-cache-size 'uint32 1000'
```

### PDF text is not shown correctly

Try setting `override-restrictions` parameter to false:

```
$ gsettings set org.gnome.Evince override-restrictions false
```

### Inverse search with SyncTeX does not work

Check that [python-dbus](https://archlinux.org/packages/?name=python-dbus) is [installed](../Help/Reading.md#installation-of-packages). After that `Ctrl+click` should work.

### WebP comic book support

Some comic books files (cbr, cbz etc.) use WebP images. Install [webp-pixbuf-loader](https://archlinux.org/packages/?name=webp-pixbuf-loader) for WebP comic book support.

### Annotations

Certain annotations created with Adobe Acrobat Reader are not displayed correctly. For annotations of type "insert text at cursor position" and "notice to replace text" only the visual part is displayed, while the text content of the comment appears wrongly to be empty. There currently is no solution for this problem.

## Tips and tricks

### Annotation handling

[Evince v3.31.0](https://gitlab.gnome.org/GNOME/evince/blob/d203432a5e6dd530574e3fe403576f9b0cc2d3a3/shell/ev-application.c#L1048) adds keyboard hotkeys `s` for adding note text annotations and `Ctrl+h` for adding a highlight text annotation.

The default author for note text animations is equal to the [GECOS comment](../Users_and_groups.md#user-database) for the current user, to change this:

```
# usermod -c "Your full new Real Name" yourusername
```

### Use as default PDF viewer

To set the default association for [xdg-open](../Xdg-utils.md#xdg-open),

```
$ xdg-mime default org.gnome.Evince.desktop application/pdf
```

[Other resource openers](../Default_applications.md) can be configured similarly.

## See also

- [Evince website](https://wiki.gnome.org/Apps/Evince)
- [Poppler website](https://poppler.freedesktop.org/)
