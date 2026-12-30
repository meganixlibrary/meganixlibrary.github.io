---
title: "Default applications"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Default_applications"
license: "GFDL-1.3-or-later"
aliases: ["MIME"]
categories: ["System administration"]
revision: 886573
updated: "2026-10-01"
---

# Default applications

> **This article or section needs expansion.** **Reason:** Add more applications to the table. Do [KDE](KDE.md) applications use [QDesktopServices::openUrl](https://doc.qt.io/qt-5/qdesktopservices.html#openUrl)? Mention [exo-open(1)](https://man.archlinux.org/man/exo-open.1). Mention xdg-document-portal association system used by GTK 4.10 and newer via [GtkUriLauncher](https://docs.gtk.org/gtk4/class.UriLauncher.html) API. (Discuss in [Talk:Default applications](https://wiki.archlinux.org/title/Talk:Default_applications))

Programs implement default application associations in different ways. While command-line programs traditionally use [environment variables](Environment_variables.md#default-programs), graphical applications tend to use [XDG MIME Applications](XDG_MIME_Applications.md) through either the [GIO](https://en.wikipedia.org/wiki/GIO_%28software%29) API, the [Qt](Qt.md) API, or by executing `/usr/bin/xdg-open`, which is part of [xdg-utils](Xdg-utils.md). Because [xdg-open](Xdg-utils.md#xdg-open) and [XDG MIME Applications](XDG_MIME_Applications.md) are quite complex, various alternative [resource openers](Default_applications.md#resource-openers) were developed. The following table lists example applications for each method.

| Method | Uses XDG | Application examples | Checking association |
|---|---|---|---|
| [GIO's GAppInfo](https://docs.gtk.org/gio/iface.AppInfo.html) | Yes | [Firefox](Firefox.md), [GNOME Files](GNOME/Files.md), [PCManFM](PCManFM.md), [Thunar](Thunar.md), [Thunderbird](Thunderbird.md), [Telegram](Telegram.md) | `gio mime mimetype` |
| `/usr/bin/xdg-open` | By default | [Chromium](Chromium.md) (Open downloaded file) | `xdg-mime query default  mimetype` |
| Custom | Usually not | [mc](Midnight_Commander.md), [ranger](Ranger.md) | – |
| [Environment variables](Environment_variables.md#default-programs) | No | [man](Man_page.md), [sudoedit](Sudo.md#editing-files), [systemctl](Systemd.md#basic-systemctl-usage) | – |
| [D-Bus](D-Bus.md)'s FileManager1 | org.freedesktop.FileManager1 | [Firefox](Firefox.md) (Open containing folder), Zotero (Show file), [Telegram](Telegram.md) (Show in folder) | – |

Many [desktop environments](Desktop_environment.md) and graphical [file managers](File_manager_functionality.md) provide a GUI for configuring default applications.

> **Note:** [XDG MIME Applications](XDG_MIME_Applications.md) specification allows MIME type definition files to subclass and alias other types. This can cause non-obvious handling of some MIME types where applications do not directly support the target type, but support the one that it subclasses. For example Firefox can resolve `application/rss+xml` via GIO to be eventually opened by itself, due to the type subclassing `application/xml` and Firefox being the default handler for that.

## Background information

Programs sometimes need to open a file or a [URI](https://en.wikipedia.org/wiki/Uniform_Resource_Identifier) in the user's preferred application. To open a file in the user's preferred application the filetype needs to be detected (usually using filename extensions or [magic numbers](https://en.wikipedia.org/wiki/List_of_file_signatures) mapped to [MIME types](https://en.wikipedia.org/wiki/Media_type)) and there needs to be an application associated with the filetype.

[Heirloom](Core_utilities.md#alternatives) UNIX programs used [mime.types](https://en.wikipedia.org/wiki/Media_type#mime.types) for MIME type detection and [mailcap](https://en.wikipedia.org/wiki/Media_type#Mailcap) for application association.

## Resource openers

- **XDG MIME Apps**: implements the [XDG MIME Applications](XDG_MIME_Applications.md) specification
- **RegEx rules**: allows MIME types to be associated with applications using regular expressions
- **URI support**: allows arbitrary URI schemes to be associated with applications

| Name | Package | XDG MIME Apps | RegEx rules | URI support |
|---|---|---|---|---|
| [xdg-open](Xdg-utils.md#xdg-open) | [xdg-utils](Xdg-utils.md) | Yes | No | Yes |
| [gio(1)](https://man.archlinux.org/man/gio.1) | [glib2](https://archlinux.org/packages/?name=glib2) | Yes | – | Yes |
| [mimeopen(1p)](https://man.archlinux.org/man/mimeopen.1p) | [perl-file-mimeinfo](https://archlinux.org/packages/?name=perl-file-mimeinfo) | Yes | No | No |
| mimeo | [mimeo](https://aur.archlinux.org/packages/mimeo/) (AUR) | Yes | Yes | Yes |
| mimi | [mimi](https://aur.archlinux.org/packages/mimi/) (AUR), [mimi-git](https://aur.archlinux.org/packages/mimi-git/) (AUR) | No | No | partly |
| busking | [busking-git](https://aur.archlinux.org/packages/busking-git/) (AUR) | No | Yes | Yes |
| [rifle(1)](https://man.archlinux.org/man/rifle.1) | [ranger](Ranger.md) | No | Yes | No |
| handlr | [handlr-regex](https://archlinux.org/packages/?name=handlr-regex) | Yes | Yes | Yes |
| clifm | [clifm](https://aur.archlinux.org/packages/clifm/) (AUR) | No | Yes | partly |
| mimejs-git | [mimejs-git](https://aur.archlinux.org/packages/mimejs-git/) (AUR) | No | No | Yes |

### xdg-open

[xdg-open](Xdg-utils.md#xdg-open) (part of [xdg-utils](Xdg-utils.md)) implements [XDG MIME Applications](XDG_MIME_Applications.md) and is used by many programs.

Because of the complexity of the [xdg-utils](Xdg-utils.md) version of [xdg-open](Xdg-utils.md#xdg-open), it can be difficult to debug when the wrong default application is being opened. Because of this, there are many alternatives that attempt to improve upon it. Several of these alternatives replace the `/usr/bin/xdg-open` executable, thus changing the default application behavior of most applications. Others simply provide an alternative method of choosing default applications.

### perl-file-mimeinfo

[perl-file-mimeinfo](https://archlinux.org/packages/?name=perl-file-mimeinfo) provides the tools [mimeopen(1p)](https://man.archlinux.org/man/mimeopen.1p) and [mimetype(1p)](https://man.archlinux.org/man/mimetype.1p). These have a slightly nicer interface than their [xdg-utils](https://archlinux.org/packages/?name=xdg-utils) equivalents:

```
# determine a file's MIME type
$ mimetype photo.jpeg
photo.jpeg: image/jpeg

# choose the default application for this file
$ mimeopen -d photo.jpeg
Please choose an application

    1) Feh (feh)
    2) GNU Image Manipulation Program (gimp)
    3) Pinta (pinta)

use application #

# open a file with its default application
$ mimeopen -n photo.jpeg
```

Most importantly, [xdg-utils](Xdg-utils.md) programs will actually call `file` instead of `mimetype` for MIME type detection if it does not detect your [desktop environment](Desktop_environment.md). This is important because `file` does not follow the XDG standard.

> **Note:** [perl-file-mimeinfo](https://archlinux.org/packages/?name=perl-file-mimeinfo) does not *entirely* follow the XDG standard.
> - For example, before 0.28-1 it did not not read [distribution-wide defaults](https://github.com/mbeijen/File-MimeInfo/issues/20) and it saved its configuration in [deprecated locations](https://github.com/mbeijen/File-MimeInfo/issues/8).
> - As of 0.35-3 it still deviates from the specification by not applying [glob resolution precedence, glob weights, or file magic priorities](https://github.com/mbeijen/File-MimeInfo/issues/11). Having it installed can subtly alter the behavior of `xdg-mime` and `xdg-open` for a set of MIME types which are associated with the **same** file extension.

### mimeo

[mimeo](https://aur.archlinux.org/packages/mimeo/) (AUR) provides the tool `mimeo`, which unifies the functionality of `xdg-open` and `xdg-mime`.

In the following example we see how to associate SVG files with Inkscape:

```
# determine a file's MIME type
$ mimeo --mimetype Svg_example2.svg
Svg_example2.svg
 image/svg+xml

# determine desktop file associated with executable "inkscape"
$ mimeo --app2desk inkscape
inkscape
 org.inkscape.Inkscape.desktop
 
# find desktop file path
$ mimeo --finddesk org.inkscape.Inkscape.desktop
/usr/share/applications/org.inkscape.Inkscape.desktop

# choose the default application for this MIME type
$ mimeo --prefer image/svg+xml org.inkscape.Inkscape.desktop

# check association
$ mimeo --mime2desk image/svg+xml
image/svg+xml
 org.inkscape.Inkscape.desktop
 
# open a file with its default application
$ mimeo Svg_example2.svg
```

One can also find the path to the `mimeapps.list` file:

```
$ mimeo --mimeapps-list
/home/user/.config/mimeapps.list
```

However a big difference with *xdg-utils* is that mimeo also supports custom "association files" that allow for more complex associations. For example, passing specific command line arguments based on a regular expression match:

```
# open youtube links in VLC without opening a new instance
vlc --one-instance --playlist-enqueue %U
  ^https?://(www.)?youtube.com/watch\?.*v=
```

[xdg-utils-mimeo](https://aur.archlinux.org/packages/xdg-utils-mimeo/) (AUR) patches *xdg-utils* so that `xdg-open` falls back to mimeo if no desktop environment is detected.

### handlr-regex

[handlr-regex](https://archlinux.org/packages/?name=handlr-regex) (a fork of *handlr* with regex support written in Rust) provides the functionality of `xdg-open` and `xdg-mime` with a streamlined interface.

Compared to `xdg-utils`, it includes:

- setting associations by extension, removing the need to look up or remember mime types
- validation for mime types and extensions
- removal of invalid entries from `mimeapps.list`
- intelligent detection of mime types from file content in case filename is ambiguous
- autocompletion of mimes, extensions, and desktop entries
- setting arbitrary commands as handlers based on regular expressions

```
# The following two are identical
handlr set .png feh.desktop
handlr set image/png feh.desktop

# List default apps
handlr list

# Get the handler for a mime/extension
$ handlr get .png --json
{"handler":"pqiv.desktop","name":"pqiv","cmd":"/usr/bin/pqiv"}

# Launch a handler with optional path/URL
handlr launch x-scheme-handler/https
handlr launch x-scheme-handler/https -- https://google.ca
```

To use `handlr` as a replacement for `xdg-open`, shadow it with the following script:

```
#!/usr/bin/bash
handlr open "$@"
```

### clifm

*Lira*, `clifm`'s built-in resource opener, can be used as a standalone resource opener via the `--open` command line option. The configuration file (`~/.config/clifm/profiles/PROFILE_NAME/mimelist.clifm`) supports regular expressions for both MIME types and file names (or file extensions). A few examples:

```
# Open a regular file
clifm --open /etc/hosts

# Open a directory
clifm --open /media/data

# Open an URL (via the application associated to the text/http MIME type in the configuration file)
clifm --open www.archlinux.org
```

### Minimalist replacements

The following packages conflict with and provide [xdg-utils](https://archlinux.org/packages/?name=xdg-utils) because they provide their own `/usr/bin/xdg-open` script.

If you want to use one of these resource openers while still being able to use [xdg-utils](https://archlinux.org/packages/?name=xdg-utils), install them manually in a PATH directory before `/usr/bin`.

- [mimi](https://aur.archlinux.org/packages/mimi/) (AUR), [mimi-git](https://aur.archlinux.org/packages/mimi-git/) (AUR) - 130-line Bash script, can change command arguments for each MIME type
- [busking-git](https://aur.archlinux.org/packages/busking-git/) (AUR) - 80-line Perl script similar to *mimi* but also supports regex rules

#### run-mailcap

> **Warning:** If you use [run-mailcap](https://aur.archlinux.org/packages/run-mailcap/) (AUR), it is possible for `xdg-open` to delegate to it. This will cause an infinite loop if you are using the `/etc/mailcap` from [mailcap](https://archlinux.org/packages/?name=mailcap), because it also delegates to `xdg-open`.
