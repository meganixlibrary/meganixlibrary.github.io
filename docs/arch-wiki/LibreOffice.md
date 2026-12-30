---
title: "LibreOffice"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/LibreOffice"
license: "GFDL-1.3-or-later"
categories: ["Office"]
revision: 888321
updated: "2026-10-19"
---

# LibreOffice

**Related articles**

- [Apache OpenOffice](Apache_OpenOffice.md)

From [LibreOffice](https://www.libreoffice.org/) website:

LibreOffice is a powerful, free and private office suite - the successor project to OpenOffice - used by millions of people around the world. It's compatible with Microsoft Office (365) and is backed by a non-profit organisation, The Document Foundation. LibreOffice includes Writer (word processing), Calc (spreadsheets), Impress (presentations), Draw (vector graphics and flowcharts), Base (databases), and Math (formula editing).[\[1\]](https://www.libreoffice.org/discover/libreoffice/)

## Installation

[Install](Help/Reading.md#installation-of-packages) one of the following packages:

- [libreoffice-still](https://archlinux.org/packages/?name=libreoffice-still) is the stable maintenance branch with relatively rare updates, for conservative users.
- [libreoffice-fresh](https://archlinux.org/packages/?name=libreoffice-fresh) is the feature branch, with new program enhancements for early adopters or power users.

LibreOffice will be installed with an English user interface. Should a different language be desired, the appropriate language pack has to be installed; for example, [libreoffice-fresh-fr](https://archlinux.org/packages/?name=libreoffice-fresh-fr) for the French language pack.

After starting or restarting LibreOffice, the user interface should be the same as the system language; if it isn't, either the wrong language pack was installed or it has to be manually set. See [help.libreoffice.org](https://help.libreoffice.org/latest/en-US/text/shared/optionen/01140000.html) for additional information.

> **Note:**
> - In the past, the installation of at least one language pack was required. Currently, LibreOffice detects your system defaults and sets as locale setting; manual installation of a language pack is no longer needed, except to add additional languages. See [help.libreoffice.org](https://help.libreoffice.org/latest/en-US/text/shared/optionen/01140000.html) for additional information.
> - The British English language pack ([libreoffice-fresh-en-gb](https://archlinux.org/packages/?name=libreoffice-fresh-en-gb)) should not be confused with the pack for Ukrainian ([libreoffice-fresh-uk](https://archlinux.org/packages/?name=libreoffice-fresh-uk)) or Breton ([libreoffice-fresh-br](https://archlinux.org/packages/?name=libreoffice-fresh-br)).
> - For the SDK, install [libreoffice-fresh-sdk](https://archlinux.org/packages/?name=libreoffice-fresh-sdk).

Check the optional dependencies pacman displays. If [HSQLDB](https://en.wikipedia.org/wiki/HSQLDB) Embedded is in use for LibreOffice Base, you must install a [Java Runtime Environment](Java.md). You may need [hsqldb2-java](https://aur.archlinux.org/packages/hsqldb2-java/) (AUR) to use [some modules](https://wiki.documentfoundation.org/Base#Java_and_HSQLDB) in LibreOffice Base.

## Theme

LibreOffice includes support for [GTK](GTK.md) and [Qt](Qt.md) theme integration. See also [Uniform look for Qt and GTK applications](Uniform_look_for_Qt_and_GTK_applications.md).

LibreOffice will try to auto detect the most suitable [VCL](https://github.com/LibreOffice/core/blob/master/vcl/README.md) interface based on your desktop environment. To force the use of a certain VCL interface, e.g. "gtk4" set the [environment variables](Environment_variables.md) `SAL_USE_VCLPLUGIN=gtk4`. For more user interface options see `/etc/profile.d/libreoffice-fresh.sh` or `/etc/profile.d/libreoffice-still.sh`, where the variables are listed and can be uncommented.

Log out and back in for the changes to take effect.

> **Note:** When on Wayland with the VCL interface set to `qt6`, it can result in lag spikes when scrolling quickly. Setting the [environment variables](Environment_variables.md) to `gtk3` with `export SAL_USE_VCLPLUGIN=gtk3` seems to be mostly stable.

## Extension management

The following additional extensions are available:

- [libreoffice-extension-texmaths](https://archlinux.org/packages/?name=libreoffice-extension-texmaths), which can create LaTeX mathematical equations (as PNG or SVG images) inside Writer, Impress, and Draw [\[2\]](http://roland65.free.fr/texmaths/)
- [libreoffice-extension-writer2latex](https://archlinux.org/packages/?name=libreoffice-extension-writer2latex), which can convert Writer documents to LaTeX files [\[3\]](https://writer2latex.sourceforge.net/)

For more extensions, check the [AUR](https://wiki.archlinux.org/title/Arch_User_Repository), the built-in LibreOffice Extension manager, or [libreplanet](https://libreplanet.org/wiki/Group:OpenOfficeExtensions/List).

## Fonts

The Document Foundation [wiki](https://wiki.documentfoundation.org/Fonts) mentions various fonts that are packaged by default with LibreOffice on Windows and macOS. On Arch, the following packages may be installed for the fonts:

- [ttf-caladea](https://archlinux.org/packages/?name=ttf-caladea)
- [ttf-carlito](https://archlinux.org/packages/?name=ttf-carlito)
- [ttf-dejavu](https://archlinux.org/packages/?name=ttf-dejavu)
- [ttf-gentium-basic](https://aur.archlinux.org/packages/ttf-gentium-basic/) (AUR)
- [ttf-liberation](https://archlinux.org/packages/?name=ttf-liberation)
- [ttf-linux-libertine-g](https://archlinux.org/packages/?name=ttf-linux-libertine-g)
- [noto-fonts](https://archlinux.org/packages/?name=noto-fonts)
- [adobe-source-code-pro-fonts](https://archlinux.org/packages/?name=adobe-source-code-pro-fonts)
- [adobe-source-sans-fonts](https://archlinux.org/packages/?name=adobe-source-sans-fonts)
- [adobe-source-serif-fonts](https://archlinux.org/packages/?name=adobe-source-serif-fonts)

Also see [Fonts#Font packages](Fonts.md#font-packages).

## Language aids

### Spell checking

Spell checking needs two packages installed:

- the [hunspell](Language_checking.md#spell-checkers) engine
- a hunspell language dictionary, such as [hunspell-en_us](https://archlinux.org/packages/?name=hunspell-en_us)

Then enable the dictionary by restarting LibreOffice and enabling *Hunspell SpellChecker* under *Tools > Options > Language and Locales > Writing Aids > Available Language Modules*.

**Finnish**

Unlike other languages, Finnish spellchecking and grammar checking are based on [Voikko](https://voikko.puimula.org/). For LibreOffice [voikko-libreoffice](https://aur.archlinux.org/packages/voikko-libreoffice/) (AUR) should be installed.

**Greek**

Project [Orthos](https://sourceforge.net/projects/orthos-spell/?source=directory) provides more complete Greek spell checkers as Libreoffice extensions. Package [libreoffice-extension-orthos-greek-dictionary](https://aur.archlinux.org/packages/libreoffice-extension-orthos-greek-dictionary/) (AUR) provides a Greek-only spelling dictionary, while [libreoffice-extension-orthos-greek-english-dictionary](https://aur.archlinux.org/packages/libreoffice-extension-orthos-greek-english-dictionary/) (AUR) provides one that bundles Greek and US English.

### Bidirectional support

> **Note:** If your locale is set to a Bidi language, Libreoffice should enable CTL by default, but it might set it [incorrectly to Hindi](https://bugs.documentfoundation.org/show_bug.cgi?id=154495).

To enable Bidi support, select the check-box for [Complex Text Layout (CTL)](https://help.libreoffice.org/latest/en-US/text/shared/guide/ctl.html) from: *Tools > Options... > Languages and Locales > General > Default Languages for Documents*, then choose the appropriate language. Language alignment can then be forced by *RCtrl + RShift* and *LCtrl + LShift*. There's a [known issue](https://bugs.documentfoundation.org/show_bug.cgi?id=151857) that switches text direction when paragraph style changes.

### Hyphenation rules

For hyphenation rules, you will need [hyphen](https://archlinux.org/packages/?name=hyphen) and a language hyphen rule set ([hyphen-en](https://archlinux.org/packages/?name=hyphen-en) for English, [hyphen-de](https://archlinux.org/packages/?name=hyphen-de) for German, etc).

### Thesaurus

For the thesaurus option, you will need [libmythes](https://archlinux.org/packages/?name=libmythes) and a mythes language thesaurus (like [mythes-en](https://archlinux.org/packages/?name=mythes-en) for English, [mythes-de](https://archlinux.org/packages/?name=mythes-de) for German, etc).

**Greek**

For Greek, instead of [mythes-el](https://aur.archlinux.org/packages/mythes-el/) (AUR) you may want to try out [libreoffice-extension-orthos-greek-thesaurus](https://aur.archlinux.org/packages/libreoffice-extension-orthos-greek-thesaurus/) (AUR), which includes more words.

### Grammar checking with LanguageTool

For grammar checking, [several tools are available](Language_checking.md). The most common is [LanguageTool](LanguageTool.md). Instructions on how to use it depend on which version of LibreOffice you have.

Since version 7.4, [LibreOffice supports LanguageTool natively](https://wiki.documentfoundation.org/ReleaseNotes/7.4#New_remote_grammar_checker:_LanguageTool), no extensions are needed:

1. Click on *Tools > Options... > Language and Locales > LanguageTool Server*.
2. Enable LanguageTool by selecting the check-box.
3. The URL to use depends on whether you have a remote account (free or premium), or are running a local server:
   - If you have a remote free account, use `https://api.languagetool.org/v2`. Leave the other two text fields blank.
   - If you have a remote premium account, use `https://api.languagetoolplus.com/v2` as "Base URL", write your email address, and type in the API key.
   - If you have set up a [local LanguageTool server](https://dev.languagetool.org/http-server), use [`http://localhost:8081/v2`](http://localhost:8081/v2) as "Base URL". Leave *User name* and *API Key* empty.
4. Click *OK*, and open a Writer document if one is not already open.
5. Select the check-box *Tools > Automatic Spell Checking*.

[WritingTool](https://writingtool.org/index.php/en/) offers writing assistance with spelling and grammar (powered by LanguageTool), statistical analysis and AI support: [libreoffice-extension-writingtool](https://aur.archlinux.org/packages/libreoffice-extension-writingtool/) (AUR).

See [LanguageTool page for more information](https://languagetool.org/insights/post/product-libreoffice/).

### Offline help

[libreoffice-still](https://archlinux.org/packages/?name=libreoffice-still) and [libreoffice-fresh](https://archlinux.org/packages/?name=libreoffice-fresh) provide the offline help files for en-US. Help files for different locales is provided by the appropriate libreoffice language package, (i.e., [libreoffice-fresh-en-za](https://archlinux.org/packages/?name=libreoffice-fresh-en-za) provides the help files for en-ZA locales).

## Tips and tricks

### Speed up startup

> **The factual accuracy of this article or section is disputed.** **Reason:** Spell-checking and grammar-checking does not affect the startup speed of LibreOffice and it significantly limits its features. (Discuss in [Talk:LibreOffice](https://wiki.archlinux.org/title/Talk:LibreOffice))

- **Disable startup logo**: If you prefer to disable the startup logo screen with loading progress, open `/etc/libreoffice/sofficerc`, find the `Logo=` line and set it to `Logo=0`. Alternatively, use the `--nologo` [CLI](Command-line_shell.md) option.
- **Disable Java Runtime**: If you are not using features that rely on Java, consider disabling the Java runtime. Go to *Tools > Options > LibreOffice > Advanced* and uncheck *Use a Java runtime environment*.
- **Turn off AutoSpellcheck**: in *Tools > Options > Languages and Locales > Writing Aids* uncheck *Check spelling as you type* and *Check grammar as you type*.

### Installing macros

If you intend to use macros, you must have a Java Runtime Environment enabled.

The default path for macros in Arch Linux is different from most Linux distributions. Its location is: `~/.config/libreoffice/4/user/Scripts/`.

### Base as a database frontend

Base can be used as a frontend to a database like PostgreSQL. It cannot edit the tables but It gives a very nice overview of the columns and rows of a table with the possibility of hiding columns for better overview of the relevant data. It can also filter the data and enables deletion of multiple rows by selecting them and easy editing of single cells.

It can also help construct SQL queries with the help of a query GUI.

### Automated document conversion based on LibreOffice or OpenOffice

Document conversion can be done by libreoffice directly if called with the `--headless` command line option. For example, to convert a `.odt` into `.pdf` file, you can issue:

```
$ libreoffice --headless --convert-to pdf ./*.odt
```

One can also

```
$ libreoffice --cat ./*.odt
```

Both of these commands can not open password protected documents. They also require work around when old school [window managers](Window_manager.md) are used[\[4\]](https://ask.libreoffice.org/t/using-convert-to-output-to-stdout/38753/5?u=yjrk2).

Another option, which does not work with OpenOffice, is the `unoconvert` command line tool, and its companion tool `unoserver`, from the [python-unoserver](https://aur.archlinux.org/packages/python-unoserver/) (AUR) package. `unoconvert` is an automated conversion and styling tool that, by its `unoserver` companion, uses LibreOffice remote access capabilities. The package also has a `unocompare` and `unoping` tools. As of LibreOffice 26, circa February 2026, these tools replaced the previous `unoconv` command[\[5\]](https://gitlab.archlinux.org/archlinux/packaging/packages/unoconv/-/issues/1). Some of the differences between `unoconv` and `unoconvert` is their output[\[6\]](https://ask.libreoffice.org/t/unoconvert-convert-to-txt-also-outputs-for-example-colspan-13-is-it-by-design/132234/4?u=yjrk2) and the fact that `unoconv` does work with OpenOffice. There are more details at [Comparison with unoconv](https://github.com/unoconv/unoserver#comparison-with-unoconv). There is no need for a graphical environment in order to use any of these tools. And they can open password protected documents.

### Notification sounds

Some user actions like closing LibreOffice with an unsaved document will bring up the "Save Document?" popup window together with a notification sound. Enabling/disabling notification sounds can be tried by changing the GTK configuration option `gtk-enable-event-sounds`, see [GTK#Examples](GTK.md#examples).

## Troubleshooting

A general way to track down problems is the safe mode in LibreOffice:

```
$ libreoffice --safe-mode
```

### Font substitution

In case the document uses a font that is not installed in the system, LibreOffice will use an alternative font to render the document. This is called "font substitution".

LibreOffice uses [fontconfig](Font_configuration.md) to resolve fonts.

To find out which font is the substitute for a missing font, you can issue:

```
$ fc-match "My Font"
```

If the result is something like `My Font.otf`, it means the font is correctly installed. If the result is something different, it means that "My Font" is not installed and is being substituted by something else.

Note that LibreOffice will **not** issue any errors or messages when it substitutes a font with another. It just puts the name of the font on the toolbar in italics, which mean the font is missing and is being substituted.

Substitution proposed by fontconfig can be overridden with LibreOffice. To override a fontconfig substitution, proceed as follows.

From the drop-down menu, select *Tools > Options > LibreOffice > Fonts*. Check the box that says *Apply Replacement Table*. Type the name of your font, for example `My Font`, in the font box and choose your desired font for the *Replace with* option. When done, click the *checkmark*. Then choose the *Always* and *Screen only* options in the box below. Click *OK*.

### Anti-aliasing

> **This article or section is a candidate for merging with [Font configuration](Font_configuration.md).** **Notes:** please use the second argument of the template to provide more detailed indications. (Discuss in [Talk:LibreOffice](https://wiki.archlinux.org/title/Talk:LibreOffice))

Execute:

```
$ echo "Xft.lcdfilter: lcddefault" | xrdb -merge
```

To make the change persistent, add `Xft.lcdfilter: lcddefault` to your `~/.Xresources` file, and make sure to run `$ xrdb -merge ~/.Xresources` ([source](https://bugs.launchpad.net/ubuntu/+source/cairo/+bug/271283/comments/23)). See [X resources](X_resources.md) for more details.

If this does not work, you can also try adding `Xft.lcdfilter: lcddefault` to your `~/.Xdefaults`. If you do not have this file, you will have to create it.

### Hanging when using NFSv3 shares

If LibreOffice hangs when trying to open or save a document located on a NFSv3 share, try prepending the following lines with a `#` in `/usr/lib/libreoffice/program/soffice`:

```
# file locking now enabled by default
SAL_ENABLE_FILE_LOCKING=1
export SAL_ENABLE_FILE_LOCKING
```

To avoid overwriting on update you can copy `/usr/lib/libreoffice/program/soffice` in `/usr/local/bin`. Original post [here](http://195.110.9.173/computing/debian/bugs/openoffice-over-nfs.jspx).

### LibreOffice does not detect certificates

See the [official documentation](https://help.libreoffice.org/latest/en-US/text/shared/guide/digitalsign_send.html).

### Run .pps files in edit mode (without slideshow)

The only solution is to rename the `.pps` file to `.ppt`.

Add the following script to your home directory and use it to open every `.pps` file. Very useful to open `.pps` files received by email without the need to save them.

```
#!/bin/sh
f=$(mktemp --suffix .ppt)
cp "$1" "${f}" && libreoffice "${f}" && rm -f "${f}"
```

### Media support

If embedded videos are just gray boxes, make sure to have installed the [GStreamer plugins](GStreamer.md#installation) required.

### Default paper size in Writer and Draw

If the default paper size in blank Writer and Draw documents is persistently incorrect for your locale, try installing the [libpaper](https://archlinux.org/packages/?name=libpaper) optional dependency and either updating `/etc/papersize` (for a system-wide change) or creating `~/.config/papersize` (for a user change) with your preferred paper size. See [paper(1)](https://man.archlinux.org/man/paper.1) and `paper --no-size --all`.

> **Note:** [libpaper](https://archlinux.org/packages/?name=libpaper) defaults to **Letter** paper size if nothing else has been set.

### AutoText expected default behaviour not functional in system locales other than en_US

If expected default AutoText behaviour is not present (for example, typing `fn` in a document in Writer and then pressing the `F3` key does not result in the automatic insertion of a numbered function) when the system locale is not `en_US` you need to add the default `en_US` AutoText templates to your AutoText path. To do this, go to *Tools > AutoText...*, then click on *Path...* and add the following path to the list: `/usr/lib/libreoffice/share/autotext/en-US`. AutoText should now work as expected by default.

### LibreOffice freezes or crashes

Disable OpenCL and/or OpenGL by setting the [environment variable](Environment_variables.md) `SAL_DISABLE_OPENCL=1` and/or `SAL_DISABLEGL=1`. The LibreOffice safe mode also offers the option to disable both.

If LibreOffice is freezing or failing to start with the message "Application Error" but works fine when OpenCL is disabled, try installing an [OpenCL runtime](General-purpose_computing_on_graphics_processing_units.md#runtime).

### Wayland and HiDPI

To work around issues with scaling UI elements in Wayland on HiDPI screens, try to specify a VCL interface (e.g., `gtk3` or `qt6`). See [#Theme](LibreOffice.md#theme).

Multiple screens with different scaling are affected by [a bug preventing proper scaling on all screens](https://bugs.documentfoundation.org/show_bug.cgi?id=141578). As a workaround start LibreOffice in [Xwayland](Wayland.md#xwayland)-mode (e.g. `WAYLAND_DISPLAY= libreoffice`).

### kio-fuse and webdav

To ensure LibreOffice always falls back on [kio-fuse](https://archlinux.org/packages/?name=kio-fuse) for remote files (instead of its internal webdav implementation and password store), remove `,webdav,webdavs` from the `X-KDE-Protocols` key in all `libreoffice*.desktop` files.

### KDE Plasma/GNOME + Wayland with or without fractional scaling results in terrible lag when scrolling

Users of KDE Plasma 6 and 5 and some users testing with GNOME have reported issues of terrible lag while scrolling through documents as reported in [\[7\]](https://bugs.documentfoundation.org/show_bug.cgi?id=152911). Running LibreOffice through X11 *can* solve the issue (There are [reports](https://bugs.documentfoundation.org/show_bug.cgi?id=152911#c28) that the issue is not resolved in GNOME when using the GTK3 backend). This can be done individually by the setting the environment variable `QT_QPA_PLATFORM=xcb libreoffice` while in KDE Plasma (QT) or `GDK_BACKEND=x11 libreoffice` while in GNOME (GTK). There are multiple ways to apply a fix:

- each `libreoffice-*.desktop` [desktop entry](Desktop_entries.md) in `/usr/share/application/` can be overridden by placing a copy with the same name in `~/.local/share/application/` containing an adjusted `Exec=` line.
- an [executable](Help/Reading.md#make-executable) script can be placed in `/usr/local/bin/` to apply the appropriate environment variable system-wide, e.g. via `exec env QT_QPA_PLATFORM=xcb /usr/bin/libreoffice "$@"`.
- users can switch back to X11 to mediate the issue.

## See also

- [Libreoffice Extensions and Templates](https://extensions.libreoffice.org/)
- [Wikipedia:LibreOffice](https://en.wikipedia.org/wiki/LibreOffice)
