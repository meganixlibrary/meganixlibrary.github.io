---
title: "MuPDF"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/MuPDF"
license: "GFDL-1.3-or-later"
categories: ["Office"]
revision: 846040
updated: "2025-09-02"
---

# MuPDF

**Related articles**

- [llpp](Llpp.md)
- [zathura](Zathura.md)
- [List of applications/Documents#Readers and viewers](List_of_applications/Documents/readers-and-viewers.md)

[MuPDF](https://en.wikipedia.org/wiki/MuPDF) is a lightweight document viewer and toolkit written in portable C. It can render [PDF](PDF,_PS_and_DjVu.md), XPS, EPUB, XHTML, CBZ, and various image formats such as PNG, JPEG, GIF, and TIFF. Native [Wayland](Wayland.md) support is [not planned](https://bugs.ghostscript.com/show_bug.cgi?id=702334#c1) yet.

The renderer in MuPDF is tailored for high quality anti-aliased graphics. It renders text with metrics and spacing accurate to within fractions of a pixel for the highest fidelity in reproducing the look of a printed page on screen.

MuPDF supports all static functions required by PDF 1.7 and is a lightweight alternative to poppler based pdf applications. It also support standard PDF annotations such as highlight, shape tools, drawing, notes and file attachment.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [mupdf](https://archlinux.org/packages/?name=mupdf) package or [mupdf-gl](https://archlinux.org/packages/?name=mupdf-gl) for the OpenGL backend and [mupdf-git](https://aur.archlinux.org/packages/mupdf-git/) (AUR) for the development version. For the document manipulation tools install the [mupdf-tools](https://archlinux.org/packages/?name=mupdf-tools) package.

## Usage

> **This article or section needs expansion.** **Reason:** Both packages contain the same man page. Deviations should be noted. (Discuss in [Talk:MuPDF](https://wiki.archlinux.org/title/Talk:MuPDF))

See `mupdf --help` or [mupdf(1)](https://man.archlinux.org/man/mupdf.1) and [mutool(1)](https://man.archlinux.org/man/mutool.1) for more information.

> **Note:** Options for [mupdf](https://archlinux.org/packages/?name=mupdf) and [mupdf-gl](https://archlinux.org/packages/?name=mupdf-gl) may differ.

The application is started either from the command-line with `mupdf filename.pdf` or from a [file manager](List_of_applications/Utilities/files.md#file-managers).

Navigation within a document works with standard keyboard shortcuts and mouse interaction. For example, `B` and `Space` scroll up and down.

### MuPDF

Supported arguments are `-d password` for required passwords, `-z N%` for the zoom level and `-p N` for the first selected page and more.

When zoomed in, the document can be moved by using the left mouse button. Pressing the right mouse button while moving the mouse will mark an area, and all text will be copied and can be inserted by clicking the middle mouse button.

### MuPDF GL

Press `I` to invert colours. See <https://mupdf.readthedocs.io/en/latest/tools/mupdf-gl.html> for the manual or press `F1` for help.

### Set as default PDF viewer

```
$ xdg-mime default mupdf.desktop application/pdf
```

For more information on setting default applications see [XDG MIME Applications](XDG_MIME_Applications.md).

### Annotation Support

To access annotation menu, simply press `a`, a sidebar for annotation will appear which support almost all standard PDF annotations tools (available at least in [mupdf-gl](https://archlinux.org/packages/?name=mupdf-gl)) .

## See also

- [MuPDF website](https://mupdf.com/)
- [Poppler website](https://poppler.freedesktop.org/)
- [PDF, PS and DjVu](PDF,_PS_and_DjVu.md)
