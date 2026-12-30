---
title: "Desktop entries"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Desktop_entries"
license: "GFDL-1.3-or-later"
aliases: [".desktop", "Desktop entry", "Desktop file", "Desktop launcher"]
categories: ["Freedesktop.org", "Configuration files", "Package development"]
revision: 883287
updated: "2026-08-14"
---

# Desktop entries

The [XDG Desktop Entry specification](https://specifications.freedesktop.org/desktop-entry-spec/latest/) defines a standard for applications to integrate into application menus of [desktop environments](Desktop_environment.md) implementing the [XDG Desktop Menu](https://specifications.freedesktop.org/menu-spec/latest/) specification.

## Basics

The format of desktop entries is similar to [INI files](https://en.wikipedia.org/wiki/INI_file). These must have a `.desktop` extension, and contain a `[Desktop Entry]` section. Within the `[Desktop Entry]` section, keys named `Type` and `Name` [are required](https://specifications.freedesktop.org/desktop-entry/latest/recognized-keys.html#id-1.7.6); other keys can optionally define its appearance in the application menu and other behaviors.

The three available `Type`s are:

- `Type=Application` defines how to launch an application and what MIME types it supports (used by [XDG MIME Applications](XDG_MIME_Applications.md)). With [XDG Autostart](XDG_Autostart.md) Application entries can be [started automatically](Autostarting.md) by placing them in specific directories. Application entries use the *.desktop* file extension. See [#Desktop entries for applications](Desktop_entries.md#desktop-entries-for-applications).
- `Type=Link` defines a shortcut to a `URL`. Link entries use the *.desktop* file extension.
- `Type=Directory` defines the appearance of a submenu in the application menu. Directory entries use the *.directory* file extension.

The following sections will roughly explain how these are created and validated.

### Desktop environment support

The following table describes desktop environments' support for various features of the Desktop Entry specification.

| [Desktop environment](Desktop_environment.md) | Launcher ([Package](https://wiki.archlinux.org/title/Pacman#Installing_packages)) | [Autostart](XDG_Autostart.md) | Application | Link |
|---|---|---|---|---|
| [COSMIC](COSMIC.md) | [cosmic-launcher](https://archlinux.org/packages/?name=cosmic-launcher) | Yes | Yes |  |
| [Cinnamon](Cinnamon.md) | *gio* ([glib2](https://archlinux.org/packages/?name=glib2)) | No | [Yes](https://gitlab.gnome.org/GNOME/glib/-/issues/54) | No |
| [GNOME](GNOME.md) | *gio* ([glib2](https://archlinux.org/packages/?name=glib2)) | No | [Yes](https://gitlab.gnome.org/GNOME/glib/-/issues/54) | No |
| [GNOME Flashback](GNOME/Flashback.md) | *gio* ([glib2](https://archlinux.org/packages/?name=glib2)) | No | [Yes](https://gitlab.gnome.org/GNOME/glib/-/issues/54) | No |
| [MATE](MATE.md) | *gio* ([glib2](https://archlinux.org/packages/?name=glib2)) | No | [Yes](https://gitlab.gnome.org/GNOME/glib/-/issues/54) | No |
| [Deepin](Deepin_Desktop_Environment.md) | *dde-open*¹ ([deepin-api](https://archlinux.org/packages/?name=deepin-api)) | Yes | [Partially](https://wiki.deepin.org/en/System_Management/GUI/Desktop_entry) |  |
| [Enlightenment](Enlightenment.md) | *enlightenment_open* ([enlightenment](https://archlinux.org/packages/?name=enlightenment)) |  |  |  |
| [KDE Plasma](KDE/installation.md#plasma) | *kde-open*² ([kde-cli-tools](https://archlinux.org/packages/?name=kde-cli-tools)) | [Yes](https://docs.kde.org/stable_kf6/en/plasma-workspace/kcontrol/autostart/index.html) | [Yes](https://userbase.kde.org/Adding_an_entry_to_the_Create_New_menu) | [Yes](https://userbase.kde.org/Adding_an_entry_to_the_Create_New_menu) |
| [LXDE](LXDE.md) | *pcmanfm* ([pcmanfm](https://archlinux.org/packages/?name=pcmanfm)) |  |  |  |
| [LXQt](LXQt.md) | *pcmanfm-qt* ([pcmanfm-qt](https://archlinux.org/packages/?name=pcmanfm-qt)) |  |  |  |
| [Xfce](Xfce.md) | *exo-open*³ ([exo](https://archlinux.org/packages/?name=exo)) |  |  |  |
| **Environment-agnostic** | *gtk-launch*⁴ ([gtk3](https://archlinux.org/packages/?name=gtk3)) | No | Partially | No |
| **Environment-agnostic** | *dex* ([dex](https://archlinux.org/packages/?name=dex)) | Yes | Yes | [No](https://github.com/jceb/dex/issues/65) |
| **Environment-agnostic** | *xdg-open* ([xdg-utils](https://archlinux.org/packages/?name=xdg-utils)) | No | Buggy | [No](https://gitlab.freedesktop.org/xdg/xdg-utils/-/issues/213) |
| **Environment-agnostic** | *app2unit*⁵ ([app2unit](https://aur.archlinux.org/packages/app2unit/) (AUR)) | No⁶ | Yes | Yes |
| **Environment-agnostic** | *uwsm app*⁵ ([uwsm](https://archlinux.org/packages/?name=uwsm)) | No⁶ | Yes | No |
| **Environment-agnostic** | *tomloader sd-xdg-v0.3*⁵ ([tomloader](https://aur.archlinux.org/packages/tomloader/) (AUR)) | No⁶ | Yes | No |

1. *.desktop* files of type **Application** must have the executable bit set to be launched by *dde-open*
2. If `KDE_SESSION_VERSION` is unset, then *kfmclient* from [konqueror](https://archlinux.org/packages/?name=konqueror) will be used instead. (KDE Plasma should set this variable under any condition, though.)
3. *gio* (from [glib2](https://archlinux.org/packages/?name=glib2)) will also be tried
4. Only if application is in `/usr/share/applications`
5. Designed for systemd-managed graphical sessions
6. Systemd manages XDG autostart natively

## Usage

Users commonly interact with desktop entries through the main menu of their desktop environment, such as [GNOME](GNOME.md)'s "Activity Overview," or a dock or keystroke launcher like [dmenu](Dmenu.md).

Main menu entries are typically installed by new programs in a [system-wide location](Desktop_entries.md#desktop-entries-for-applications), but users can create their own in their home directory. Menu entries can be modified with one of the [graphical tools](Desktop_entries.md#tools) mentioned below, or with a plain [text editor](List_of_applications/Documents/text-editors.md).

Desktop entries can also be invoked from the command line, with a tool like [dex](https://archlinux.org/packages/?name=dex):

```
$ dex /usr/share/applications/firefox.desktop
```

## Desktop entries for applications

Desktop entries for applications, or *.desktop files*, are basically comprised of a path to an executable with some metadata. They must have `Type=Application` and contain *at least* the `Name=` and `Exec=` keys, to locate the executable on disk.

These files usually reside in `/usr/share/applications/` or `/usr/local/share/applications/` for applications installed system-wide, or `~/.local/share/applications/` for user-specific applications. User entries take precedence over system entries, and can be used to, for example, [hide](Desktop_entries.md#hide-desktop-entries) or change the default icon of a system entry.

### Example .desktop file

Following is an example of a `.desktop` file for launching an application, with comments to explain each key. It is only meant to give an impression and does not show how to utilize [all possible entry keys](https://specifications.freedesktop.org/desktop-entry-spec/latest/recognized-keys.html).

System-wide application entries are typically found in `/usr/share/applications`; you can create your own in `~/.local/share/applications` with a text editor, or use one of the available [tools](Desktop_entries.md#tools) to help with that.

> **Note:** As discussed [above](Desktop_entries.md#basics), only the `Type` and `Name` keys are required.

`~/.local/share/applications/jmemorize.desktop`
```
[Desktop Entry]

# The type as listed above
Type=Application

# The version of the desktop entry specification to which this file conforms
Version=1.0

# The name of the application
Name=jMemorize

# A comment which can/will be used as a tooltip
Comment=Flash card based learning tool

# The path to the folder in which the executable is run
Path=/opt/jmemorise

# The executable of the application, possibly with arguments.
Exec=jmemorize

# The name of the icon that will be used to display this entry
Icon=jmemorize
 
# Describes whether this application needs to be run in a terminal or not
Terminal=false
 
# Describes the categories in which this entry should be shown
Categories=Education;Languages;Java;
```

### Keys commonly found in application entries

All recognized entries can be found on the [freedesktop](https://specifications.freedesktop.org/desktop-entry-spec/latest/recognized-keys.html) site. Here are some examples:

- `Type` (required)

  defines what *type* of desktop entry this is, as discussed [above](Desktop_entries.md#basics) (**required**); commonly `Type=Application`
- `Version`

  specifies which version of the Desktop Entry spec this entry conforms to (optional)
- `Name` (required)
- `GenericName`, `Comment` and `Keywords`

  the name of the menu item or icon for this entry, along with other descriptive information about it
- `TryExec` and `Exec`

  when `Type=Application`, these keys specify where to find the program it is intended to run

Although `Comment` and `Keywords` are not always exposed by the user interface (e.g. the main menu), they can help user to locate the application based on keywords or concepts. For example:

```
Name=Pidgin
GenericName=Internet messenger
```

or

```
Name=NoteCase
GenericName=Note manager
Comment=NoteCase is a hierarchical note manager (outliner), organizing notes in a tree-like structure
```

Some best practices:

- `Name` should be the official name of the application, as it would appear in the title bar or "About" box
- `GenericName` is what you would generally call an application that performs this application's functions, i.e., Firefox is a "Web Browser"

### The Exec key

The `Exec=` key in an application entry is typically the name of an executable which is expected to be in the user's [search path](Environment_variables.md#examples), but an absolute path can be specified for greater security.

The `Exec` key accepts several "field codes" which can be used to transmit arguments to the launched program, e.g., when used as a drag-and-drop target, or identified as the preferred application for opening a specific type of file or URL. These arguments are passed to the program such that internal whitespace and [shell metacharacters](https://en.wikipedia.org/wiki/Metacharacter) are preserved, so you do not need to worry (as much) about quoting.

Here are the most useful field codes:

| Field code ([reference](https://specifications.freedesktop.org/desktop-entry/latest/exec-variables.html)) | Expands to |
|---|---|
| `%`, `%F` | a single filename, or a list of files, each as a separate argument |
| `%u`, `%U` | a single URL, or a list of URLs |
| `%i` | **two** separate arguments to the program: `--icon`, followed by the value of the `Icon` |

### Flatpak file forwarding

The `Exec` key for [Flatpak](Flatpak.md) applications often contains some syntax unique to `flatpak run` .

```
Exec=/usr/bin/flatpak run --command=imhex --file-forwarding net.werwolv.ImHex @@u %U @@
```

See [flatpak-run(1)](https://man.archlinux.org/man/flatpak-run.1) for the details, but in a nutshell:

```
--file-forwarding
   […] all arguments that are enclosed between a pair of '@@' arguments are interpreted as
   file paths, exported in the document store, and passed to the command in the form of the
   resulting document path. Arguments between '@@u' and '@@' are considered uris, and any file:
   uris are exported. The exports are non-persistent and with read and write permissions for the
   application.
```

### Context menu actions

Some desktop environments and [file managers](File_manager_functionality.md) also register contextual actions with desktop entries, *e.g.* right-click menu actions for a selected file or files. [Pantheon](Pantheon.md) is one example, using a background service called [Contractor](https://github.com/elementary/contractor#readme) and desktop entries with a `.contract` extension.

Here is a simple example using [notify-send(1)](https://man.archlinux.org/man/notify-send.1) to send a desktop notification with the path of a selected file:

`~/.local/share/contractor/notify-send.contract`
```
[Contractor Entry]
Name=Notify
Icon=dialog-information
Description=Create a notify-send notification with the current filename(s)
# appear in the context menu for every file type except directories
MimeType=!inode;
TryExec=notify-send
# %i is expanded as '--icon <Icon>'!
Exec=notify-send %i -u low "Message from Files" "%F"
```

Here is a more complex example that will convert any PNG files selected to [PNMs](https://en.wikipedia.org/wiki/Netpbm#File_formats) [in parallel](https://www.gnu.org/software/parallel):

`~/.local/share/contractor/png-to-pnm.contract`
```
[Contractor Entry]
Name=Convert to PNM
Icon=image-x-generic
Description=Convert PNGs to PPMs
MimeType=image/png;
TryExec=parallel
TryExec=pngtopnm
# from the spec:
# > Note that the general escape rule for values of type string states
# > that the backslash character can be escaped as ("\\") as well and that
# > this escape rule is applied before the quoting rule.
Exec=sh -c 'parallel pngtopnm {} \\> {.}.pnm ::: "$@"' parallel %F
```

One thing to note from the above is that if either of the `TryExec=` keys fails, the entry is not shown. It may also be instructive to read what the spec has to say [about quoting](https://specifications.freedesktop.org/desktop-entry/latest/exec-variables.html), but *in general* it behaves like you are used to from the shell, with the additional requirement that `%%` must be used to produce a literal `%`.

When troubleshooting complex command lines, it can be helpful to prefix the `Exec` command with `echo` and examine the system logs for the output (e.g. with `journalctl -f SYSLOG_IDENTIFIER=org.elementary.Contractor`), noting which characters do or do not get passed literally.

## Maintenance

Desktop entries for applications are typically put in place by package's installation scripts and need little attention. Over time, though, broken or outdated *.desktop* files *can* accumulate, particularly those installed to your home directory.

When the executable named by a desktop entry's `Exec=` or `TryExec=` cannot be found on the filesystem, that entry *should* be hidden from main menus and other launchers automatically. Still, it is worthwhile to do some cleanup of `~/.local/share/applications` now and then. The following sections describe how to accomplish that.

### Validation

As some keys have become deprecated over time, you may want to validate your desktop entries using [desktop-file-validate(1)](https://man.archlinux.org/man/desktop-file-validate.1) which is part of the [desktop-file-utils](https://archlinux.org/packages/?name=desktop-file-utils) package. To validate, run:

```
$ desktop-file-validate your_file.desktop
```

This will give you very verbose and useful warnings and error messages.

### Installation

Use [desktop-file-install(1)](https://man.archlinux.org/man/desktop-file-install.1) to install desktop file into target directory. For example:

```
$ desktop-file-install --dir=$HOME/.local/share/applications ~/app.desktop
```

This is also useful for customizing existing desktop entries (e.g. from `/usr/share/applications`) via edit options.

### Update database of desktop entries

Usually, desktop entry changes are automatically picked up by the desktop environment.

If this is not the case, and you want to forcefully update the desktop entries defined in `~/.local/share/applications`, run the following command:

```
$ update-desktop-database ~/.local/share/applications
```

> **Tip:** Add the `-v` (verbose) argument to show possible desktop entry errors.

## Icons

See also the [Icon Theme Specification](https://specifications.freedesktop.org/icon-theme-spec/latest/).

### Common image formats

Here is a short overview of image formats commonly used for icons.

**Support for image formats for icons as specified by the freedesktop.org standard.**

| Extension | Full Name and/or Description | Graphics Type | Container Format | Supported |
|---|---|---|---|---|
| .[png](https://en.wikipedia.org/wiki/Portable_Network_Graphics) | Portable Network Graphics | [Raster](https://en.wikipedia.org/wiki/Raster_graphics) | No | Yes |
| .[svg(z)](https://en.wikipedia.org/wiki/Scalable_Vector_Graphics) | Scalable Vector Graphics | [Vector](https://en.wikipedia.org/wiki/Vector_graphics) | No | Yes (optional) |
| .[xpm](https://en.wikipedia.org/wiki/X_PixMap) | X PixMap | [Raster](https://en.wikipedia.org/wiki/Raster_graphics) | No | Yes (deprecated) |
| .[gif](https://en.wikipedia.org/wiki/Graphics_Interchange_Format) | Graphics Interchange Format | [Raster](https://en.wikipedia.org/wiki/Raster_graphics) | No | No |
| .[ico](https://en.wikipedia.org/wiki/ICO_%28icon_image_file_format%29) | MS Windows Icon Format | [Raster](https://en.wikipedia.org/wiki/Raster_graphics) | Yes | No |
| .[icns](https://en.wikipedia.org/wiki/Apple_Icon_Image) | Apple Icon Image | [Raster](https://en.wikipedia.org/wiki/Raster_graphics) | Yes | No |

### Converting icons

See also [ImageMagick#Usage](ImageMagick.md#usage).

If you stumble across an icon which is in a format that is not supported by the freedesktop.org standard (like `gif` or `ico`), you can use the *magick* tool (which is part of the [imagemagick](https://archlinux.org/packages/?name=imagemagick) package) to convert it to a supported/recommended format, e.g.:

```
$ magick icon_name.gif icon_name.png
```

If you convert from a container format like `ico`, you will get all images that were encapsulated in the `ico` file in the form `icon_name-number.png`. If you want to know the size of the image, or the number of images in a container file like `ico` you can use the *identify* tool (also part of the [imagemagick](https://archlinux.org/packages/?name=imagemagick) package):

`$ identify /usr/share/vlc/vlc48x48.ico`
```
/usr/share/vlc/vlc48x48.ico[0] ICO 32x32 32x32+0+0 8-bit DirectClass 84.3kb
/usr/share/vlc/vlc48x48.ico[1] ICO 16x16 16x16+0+0 8-bit DirectClass 84.3kb
/usr/share/vlc/vlc48x48.ico[2] ICO 128x128 128x128+0+0 8-bit DirectClass 84.3kb
/usr/share/vlc/vlc48x48.ico[3] ICO 48x48 48x48+0+0 8-bit DirectClass 84.3kb
/usr/share/vlc/vlc48x48.ico[4] ICO 32x32 32x32+0+0 8-bit DirectClass 84.3kb
/usr/share/vlc/vlc48x48.ico[5] ICO 16x16 16x16+0+0 8-bit DirectClass 84.3kb
```

As you can see, the example *.ico* file, although its name might suggest a single image of size 48x48, contains no less than 6 different sizes, of which one is even greater than 48x48, namely 128x128.

Alternatively, you can use *icotool* (from [icoutils](https://archlinux.org/packages/?name=icoutils)) to extract PNG images from ICO container:

```
$ icotool -x icon_name.ico
```

For extracting images from .icns container, you can use *icns2png* (provided by [libicns](https://archlinux.org/packages/?name=libicns)):

```
$ icns2png -x icon_name.icns
```

### Obtaining icons

Although packages that already ship with a *.desktop* file most certainly contain an icon or a set of icons, there is sometimes the case when a developer has not created a *.desktop* file, but may ship icons, nonetheless. So a good start is to look for icons in the source package.

You can i.e. first filter for the extension with *find* and then use *grep* to filter further for certain buzzwords like the package name, "icon", "logo", etc, if there are quite a lot of images in the source package.

```
$ find /path/to/source/package -regex ".*\.\(svg\|png\|xpm\|gif\|ico\)$"
```

If the developers of an application do not include icons in their source packages, the next step would be to search on their web sites.

Some projects, like [tvbrowser](https://aur.archlinux.org/packages/tvbrowser/) (AUR) have an [artwork/logo page](https://enwiki.tvbrowser.org/index.php/Banners,_Logos_and_other_Promotion_Material) where additional icons may be found. If a project is multi-platform, there may be the case that even if the Linux/UNIX package does not come with an icon, the Windows package might provide one. If the project uses a [Version control system](https://en.wikipedia.org/wiki/Version_control_system) like CVS/SVN/etc. and you have some experience with it, you also might consider browsing it for icons.

If everything fails, the project might simply have no icon/logo yet.

### Icon path

The [freedesktop.org standard](https://specifications.freedesktop.org/icon-theme-spec/latest/) specifies in which order and directories programs should look for icons:

1. `$HOME/.icons` (for backwards compatibility)
2. `$XDG_DATA_DIRS/icons`
3. `/usr/share/pixmaps`

## Tools

### Application menu editors

- **[Alacarte](https://en.wikipedia.org/wiki/Alacarte)** — A graphical menu editor for [GNOME](GNOME.md) using the freedesktop.org menu specification that also supports overriding desktop entries.
  <https://gitlab.gnome.org/GNOME/alacarte> || [alacarte](https://archlinux.org/packages/?name=alacarte)

- **AppEditor** — Edit application entries in the application menu.
  <https://github.com/donadigo/appeditor> || [appeditor-git](https://aur.archlinux.org/packages/appeditor-git/) (AUR)

- **Ezame** — Desktop and menu file editor.
  <https://github.com/linux-man/ezame> || [ezame](https://aur.archlinux.org/packages/ezame/) (AUR)

- **KMenuEdit** — Edit one of the KDE application launchers. Part of [plasma](https://archlinux.org/groups/x86_64/plasma/).
  <https://invent.kde.org/plasma/kmenuedit> || [kmenuedit](https://archlinux.org/packages/?name=kmenuedit)

- **lxmed** — Application menu editor written in Java.
  <https://sourceforge.net/projects/lxmed/> || [lxmed](https://aur.archlinux.org/packages/lxmed/) (AUR)

- **jdDesktopEntryEdit** — A graphical program using [Qt](Qt.md) to edit desktop entries.
  <https://codeberg.org/JakobDev/jdDesktopEntryEdit> || [jddesktopentryedit](https://aur.archlinux.org/packages/jddesktopentryedit/) (AUR)

- **LibreMenuEditor** — A graphical program using [libadwaita](https://archlinux.org/packages/?name=libadwaita) for editing desktop entries that aims to be feature-rich yet beginner-friendly.
  <https://codeberg.org/libre-menu-editor/libre-menu-editor> || [libre-menu-editor](https://aur.archlinux.org/packages/libre-menu-editor/) (AUR)

- **MenuLibre** — A graphical menu editor using [GTK](GTK.md) that provides modern features in a clean, easy-to-use interface.
  <https://github.com/bluesabre/menulibre> || [menulibre](https://aur.archlinux.org/packages/menulibre/) (AUR)

- **Meow** — Application menu editor written in Java.
  <https://pnmougel.github.io/meow/> || [meow-bin](https://aur.archlinux.org/packages/meow-bin/) (AUR)

- **Mozo** — Change which applications are shown on the main menu.
  <https://github.com/mate-desktop/mozo> || [mozo](https://archlinux.org/packages/?name=mozo)

- **Pin It!** — Pin shortcuts for portable apps like raw executable files, AppImage files, etc. to the app launcher on your desktop.
  <https://github.com/ryonakano/pinit> || [pinit](https://aur.archlinux.org/packages/pinit/) (AUR)

- **Pins** — Customize your app menu by editing .desktop files.
  <https://github.com/fabrialberio/Pins> || [pins](https://aur.archlinux.org/packages/pins/) (AUR)

### Application menu generators

- **MenuGenerator** — Simple application menu generator following XDG menu spec for Fluxbox, Openbox and JWM.
  <https://github.com/BlackCodec/MenuGenerator/> || [menugenerator](https://aur.archlinux.org/packages/menugenerator/) (AUR)

- **MenuMaker** — Heuristics-driven menu generator for Blackbox, Fluxbox, IceWM, Openbox, PekWM and WindowMaker.
  <https://menumaker.sourceforge.net/> || [menumaker](https://archlinux.org/packages/?name=menumaker)

- **[xdg-menu](Xdg-menu.md)** — Generate XDG application menus for various window managers.
  <https://github.com/p5n/archlinux-stuff/tree/master/xdg-menu> || [archlinux-xdg-menu](https://archlinux.org/packages/?name=archlinux-xdg-menu)

- **xdgmenumaker** — Command line tool that generates XDG menus for several window managers.
  <https://github.com/gapan/xdgmenumaker> || [xdgmenumaker](https://aur.archlinux.org/packages/xdgmenumaker/) (AUR)

### Other

- **Arronax** — A graphical program to create and modify desktop entries for applications and locations.
  <https://www.florian-diesch.de/software/arronax/> || [arronax](https://aur.archlinux.org/packages/arronax/) (AUR)

- **fbrokendesktop** — A Bash script to detect broken *.desktop* files with Exec values pointing to non-existent paths.
  <https://github.com/AndyCrowd/fbrokendesktop> || [fbrokendesktop](https://aur.archlinux.org/packages/fbrokendesktop/) (AUR)

- **gendesk** — A (formerly Arch-specific) tool for generating *.desktop* files by fetching needed information from PKGBUILD files or taking command-line arguments.
  <https://github.com/xyproto/gendesk> || [gendesk](https://archlinux.org/packages/?name=gendesk)

- **lsdesktopf** — A utility to list available *.desktop* files or search their contents and [perform MIME-type-related searches](XDG_MIME_Applications.md#lsdesktopf).
  <https://github.com/AndyCrowd/list-desktop-files> || [lsdesktopf](https://aur.archlinux.org/packages/lsdesktopf/) (AUR)

## Tips and tricks

### Modify desktop files

For system-wide *.desktop* files (e.g. those installed from a package), first copy the relevant *.desktop* file (e.g. from `/usr/share/applications/`) to `$XDG_DATA_HOME/applications/` (e.g. `~/.local/share/applications/`). This prevents your changes from being overwritten when the package gets updated during [system upgrades](System_maintenance.md#upgrading-the-system). The local user-specific *.desktop* files should automatically take precedence over the system-wide files. Now you can modify the local user-specific *.desktop* file as needed.

> **Note:** If you have configured this application to autostart, there may already be a copy of the system desktop entry in `$XDG_CONFIG_HOME/autostart`, as per [XDG Autostart](XDG_Autostart.md). If you want to modify the behavior only while autostarting, proceed to edit this file. Otherwise, if you want to modify the behavior in all circumstances, you should:
> - Move the desktop file from `$XDG_CONFIG_HOME/autostart/` to `$XDG_DATA_HOME/applications`.
> - Using `ls -l`, make sure that this desktop entry is a regular file you can edit, and not a link to the system location. If it is a link, replace it with a copy of the original as described above.
> - Make a symbolic link to the user application directory (default XDG dirs substituted for convenience):
> ```
> ln -s ~/.local/share/applications/desktop_entry ~/.config/autostart/
> ```
>
> Now, the file in your application launcher will stay the same as the one that is autostarted.

#### Modify environment variables

To set [environment variables](Environment_variables.md), in the *.desktop* file, edit the `Exec=` line to first use the [env(1)](https://man.archlinux.org/man/env.1) command to set your variables. For example, with the original line commented out:

`~/.local/share/applications/abiword.desktop`
```
...
# Exec=abiword %U
Exec=env LANG=he_IL.UTF-8 abiword %U
...
```

Also remove `DBusActivatable=true` (or set it to `false`) if present as it will cause the `Exec` line to be ignored.[\[1\]](https://wiki.gnome.org/HowDoI/DBusApplicationLaunching#Changes_to_the_desktop_file)

This technique can be appropriated to set a per-application desktop theme, provided you always launch that application from the system menu or another launcher which utilizes the desktop entry specification:

`~/.local/share/applications/gvim-dark.desktop`
```
...
Exec=/usr/bin/env GTK_THEME=Adwaita:dark gvim -f %F
...
```

See [Dark mode switching](Dark_mode_switching.md) for more details.

#### Modify command line arguments

To change or add the command line arguments, edit the `Exec=` line to append the desired options. As an example, with the original line commented out:

`~/.local/share/applications/steam.desktop`
```
...
# Exec=/usr/bin/steam-runtime %U
Exec=/usr/bin/steam-runtime -no-browser %U
...
```

Also remove `DBusActivatable=true` (or set it to `false`) if present as it will cause the `Exec` line to be ignored.[\[2\]](https://wiki.gnome.org/HowDoI/DBusApplicationLaunching#Changes_to_the_desktop_file)

#### Hide desktop entries

The visibility of the desktop entry can be controlled in multiple ways. See the [Desktop Entry Specification](https://specifications.freedesktop.org/desktop-entry-spec/latest/recognized-keys.html) for more information. [Add](Help/Reading.md#append-add-create-edit) one of the following lines to your *.desktop* file:

- *All* desktop environments, choose one (or both) of the following:
  - Add the line `NoDisplay=true` for applications that you do not want displayed in the menus.
  - Add the line `Hidden=true` for applications that you consider deleted and do not want displayed in the menus.
- *Specified* desktop environments, choose one of the following where `desktop_names` is a semicolon-delimited list of desktop environments (e.g. `GNOME`, `GNOME;Xfce;KDE;`):
  - Add the line `NotShowIn=desktop_names` to *hide* the entry only in the specified desktop environments.
  - Add the line `OnlyShowIn=desktop_names` to *show* the entry only in the specified desktop environments.

## See also

- [Wikipedia:.desktop](https://en.wikipedia.org/wiki/.desktop)
- [Information for developers](https://freedesktop.org/wiki/Howto_desktop_files/)
