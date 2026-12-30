---
title: "GNOME/Files"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/GNOME/Files"
license: "GFDL-1.3-or-later"
aliases: ["GNOME Files", "Nautilus"]
categories: ["File managers", "GNOME"]
revision: 886617
updated: "2026-10-02"
---

# GNOME/Files

**Related articles**

- [GNOME](../GNOME.md)
- [File manager functionality](../File_manager_functionality.md)
- [Nemo](../Nemo.md)
- [Thunar](../Thunar.md)
- [PCManFM](../PCManFM.md)

Files is the default file manager for [GNOME](https://wiki.gnome.org/). Files attempts to provide a streamlined method to manage both files and applications. Can be extended to provide access to files over the network via various protocols like SFTP, WebDav, NFS, etc.

> **Note:** Files was known as [Nautilus](https://apps.gnome.org/Nautilus/) prior to version 3.6. The application was given new descriptive names, one for each supported language. The name *Nautilus* is still used in numerous places such as the executable name, some package names, some desktop entries, and some GSettings schemas.

## Installation

[Install](../Help/Reading.md#installation-of-packages) the [nautilus](https://archlinux.org/packages/?name=nautilus) package. This package is part of the [gnome](https://archlinux.org/groups/x86_64/gnome/) group. See also [File manager functionality#Additional features](../File_manager_functionality.md#additional-features).

> **Note:** Files does not depend on the [gnome-shell](https://archlinux.org/packages/?name=gnome-shell) package, only requiring [gnome-desktop](https://archlinux.org/packages/?name=gnome-desktop).

### Extensions

#### Network Shares / Virtual Filesystems

By installing [gvfs](https://archlinux.org/packages/?name=gvfs) and the various `gvfs-*` packages, you can add support for various network based filesystems (e.g. SMB, NFS, WebDAV, Nextcloud) and some mobile phones (Android MTP, Apple AFC).

For more information and other supported virtual filesystems, see [File manager functionality](../File_manager_functionality.md).

#### Other examples

> **Note:** Extensions written in Python require the Python bindings for the Nautilus Extension API ([nautilus-python](https://archlinux.org/packages/?name=nautilus-python) package).

- **Actions For Nautilus** — An extension that allows you to add arbitrary actions to the file selection context menu. (written in Python)
  <https://github.com/bassmanitram/actions-for-nautilus> || [actions-for-nautilus-git](https://aur.archlinux.org/packages/actions-for-nautilus-git/) (AUR)

- **Folder Color** — A file browser extension for choosing the color of a folder (written in Python)
  <https://github.com/costales/folder-color> || [folder-color-nautilus](https://aur.archlinux.org/packages/folder-color-nautilus/) (AUR)

  > **Tip:** This extension works only with these icon-themes which contain additional colored icons, eg:\
  > [numix-icon-theme-git](https://aur.archlinux.org/packages/numix-icon-theme-git/) (AUR), [vibrancy-colors](https://aur.archlinux.org/packages/vibrancy-colors/) (AUR), [humanity-icon-theme](https://aur.archlinux.org/packages/humanity-icon-theme/) (AUR), [mint-x-icons](https://aur.archlinux.org/packages/mint-x-icons/) (AUR)

- **Nautilus Admin** — Add to menu: "Open as administrator" or "Edit as administrator" (written in Python)
  <https://github.com/MacTavishAO/nautilus-admin-gtk4> || [nautilus-admin-gtk4](https://aur.archlinux.org/packages/nautilus-admin-gtk4/) (AUR)

- **Nautilus Annotations** — Annotate files and directories (written in C)
  <https://gitlab.gnome.org/madmurphy/nautilus-annotations/> || [nautilus-annotations](https://aur.archlinux.org/packages/nautilus-annotations/) (AUR)

- **Nautilus Bluetooth** — Add to menu: "Send via Bluetooth" (written in C)
  <https://gitlab.gnome.org/madmurphy/nautilus-bluetooth/> || [nautilus-bluetooth](https://aur.archlinux.org/packages/nautilus-bluetooth/) (AUR)

- **Nautilus Checksums** — Add checksums to Nautilus' properties window (written in C)
  <https://gitlab.gnome.org/madmurphy/nautilus-checksums/> || [nautilus-checksums](https://aur.archlinux.org/packages/nautilus-checksums/) (AUR)

- **Nautilus Compare** — Context menu diff extension for Nautilus. It provides "*Compare*", "*Compare to ~/foo/bar*" and "*Compare Later*" in Nautilus context menu, by default using `meld` to do the comparison (written in Python)
  <https://launchpad.net/nautilus-compare> || [nautilus-compare](https://aur.archlinux.org/packages/nautilus-compare/) (AUR)

- **Nautilus Hide** — Add to menu: "Hide"/"Unhide" (written in C)
  <https://gitlab.gnome.org/madmurphy/nautilus-hide/> || [nautilus-hide](https://aur.archlinux.org/packages/nautilus-hide/) (AUR)

- **Nautilus Image Converter** — Resize/rotate images (written in C)
  <https://gitlab.gnome.org/coreyberla/nautilus-image-converter> || [nautilus-image-converter](https://archlinux.org/packages/?name=nautilus-image-converter)

- **Nautilus Launch** — Nautilus extension to run executables and launchers via right-click menu (written in C)
  <https://gitlab.gnome.org/madmurphy/nautilus-launch> || [nautilus-launch](https://aur.archlinux.org/packages/nautilus-launch/) (AUR)

- **Nautilus Open Any Terminal** — Nautilus extension which adds an context-entry for opening other terminal emulators.
  <https://github.com/Stunkymonkey/nautilus-open-any-terminal> || [nautilus-open-any-terminal](https://aur.archlinux.org/packages/nautilus-open-any-terminal/) (AUR)

- **Nautilus Metadata Editor** — Nautilus extension with simple Metadata Editor for the following mime types: `audio/x-mp3`, `audio/x-flac`, `audio/x-vorbis+ogg`, `audio/x-speex+ogg`, `audio/x-musepack`, `audio/x-wavpack`, `audio/x-tta`, `audio/x-aiff`, `audio/m4a`, `video/mp4`, `video/x-ms-asf` (written in C and Vala)
  <https://gitlab.com/nvlgit/nautilus-metadata-editor-extension> || [nautilus-metadata-editor](https://aur.archlinux.org/packages/nautilus-metadata-editor/) (AUR)

- **Nautilus Share** — Nautilus extension to share folder using Samba (written in C)
  <https://gitlab.gnome.org/coreyberla/nautilus-share> || [nautilus-share](https://archlinux.org/packages/?name=nautilus-share)

- **Seahorse Nautilus** — PGP encryption and signing for Files (written in C)
  <https://gitlab.gnome.org/GNOME/seahorse-nautilus> || [seahorse-nautilus](https://aur.archlinux.org/packages/seahorse-nautilus/) (AUR)

  > **Warning:** The upstream repository for *seahorse-nautilus* has been archived and warns against using it due to unfixed bugs.

- **[Sushi](https://en.wikipedia.org/wiki/GNOME_sushi)** — Quick file previewer for Nautilus. Part of [gnome](https://archlinux.org/groups/x86_64/gnome/).
  <https://gitlab.gnome.org/GNOME/sushi> || [sushi](https://archlinux.org/packages/?name=sushi)

> **Tip:** If you wish to write new extensions, [nextgen](https://aur.archlinux.org/packages/nextgen/) (AUR) is a helper script that lets you set up easily new extension projects for **GNOME Files** (defaults to the C language).

### Integrations

Some applications ship their own integrations with **GNOME Files**:

- **Eiciel** — GNOME file ACL editor — The application includes an "**Eiciel Nautilus**" extension that adds graphical [ACL](../Access_Control_Lists.md) editor into the file properties window (written in C++)
  <https://rofi.roger-ferrer.org/eiciel/> || [eiciel](https://aur.archlinux.org/packages/eiciel/) (AUR)

- **File Roller** — An application for browsing archives — The application includes a "**Nautilus FileRoller**" extension (written in C)
  <https://wiki.gnome.org/Apps/FileRoller> || [file-roller](https://archlinux.org/packages/?name=file-roller)

- **GNOME Terminal** — The GNOME Terminal Emulator — The application includes a "**Terminal Nautilus**" extension (written in C)
  <https://wiki.gnome.org/Apps/Terminal> || [gnome-terminal](https://archlinux.org/packages/?name=gnome-terminal)

- **Tilix** — A tiling terminal emulator for GNU/Linux using GTK+ 3 — The application includes an extension for Nautilus which adds an "Open in Tilix" option to the context menu (written in Python)
  <https://github.com/gnunn1/tilix> || [tilix](https://aur.archlinux.org/packages/tilix/) (AUR)

  > **Note:** The [nautilus-python](https://archlinux.org/packages/?name=nautilus-python) package, required for enabling the "Open in Tilix" extension, is marked as an optional dependency and must be installed explicitly

#### Integrations which rely on non-free software

Some, although free, might rely on non-free software. The following list provides a few examples:

- **Code Nautilus** — Nautilus extension to open files and directories in [Visual Studio Code](../Visual_Studio_Code.md) (written in Python)
  <https://github.com/cra0zy/code-nautilus> || [code-nautilus-git](https://aur.archlinux.org/packages/code-nautilus-git/) (AUR)

- **JetBrains Nautilus** — Nautilus extension to open files and directories in JetBrains Toolbox installed products (written in Python)
  <https://github.com/encounter/jetbrains-nautilus> || [jetbrains-nautilus-git](https://aur.archlinux.org/packages/jetbrains-nautilus-git/) (AUR)

- **Nautilus Code** — Nautilus extension which adds right-click menu items to open current folder in [VSCode](../Visual_Studio_Code.md) or GNOME Builder (written in C)
  <https://github.com/realmazharhussain/nautilus-code> || [nautilus-code](https://aur.archlinux.org/packages/nautilus-code/) (AUR)

## Configuration

Files is simple to configure graphically, but not all options are available in the preferences menu. More options are available with *dconf-editor* under `org.gnome.nautilus`.

> **Note:** If you are using Files outside of the GNOME desktop environment, you have to make sure that `/usr/lib/gsd-xsettings` is running, otherwise the dconf settings are not applied in Files.

### Change default item view

You can change the default view for the items by setting the `default-folder-viewer` variable, e.g. for the list view:

```
$ gsettings set org.gnome.nautilus.preferences default-folder-viewer 'list-view'
```

### Sort by type

To sort files in all folders by type:

```
$ gsettings set org.gnome.nautilus.preferences default-sort-order 'type'
```

### Always show text-entry location

The standard Files toolbar shows breadcrumbs interface for path navigation. To enter the path or URI, either click on a space in the breadcrumbs that is not a button, or press `Ctrl+l`.

To make the location text-entry field always present, use *gsettings* as shown below:

```
$ gsettings set org.gnome.nautilus.preferences always-use-location-entry true
```

> **Note:** After changing this setting, you will not be able to expose the button bar. Only when the setting is **false** can both forms of location navigation be employed.

## Tips and tricks

### Thumbnails

See [File manager functionality#Thumbnail previews](../File_manager_functionality.md#thumbnail-previews).

> **Note:** On [linux-hardened](https://archlinux.org/packages/?name=linux-hardened), thumbnails generation fails (all thumbnails go in `~/.cache/thumbnails/fail/`). This is due to unprivileged user namespace being disabled by default on this kernel for security reasons. Nautilus uses `bwrap` (provided by [bubblewrap](../Bubblewrap.md)) to sandbox thumbnailers. You may decide to [enable unprivileged user namespaces](../Security/kernel-hardening.md#disable-unprivileged-user-namespaces) despite its security implications. See [FS#63316](https://bugs.archlinux.org/task/63316) for more information.

Sometimes video thumbnails are not shown. To solve it (as mentioned in [No video thumbnails on nautilus](https://bbs.archlinux.org/viewtopic.php?id=168626)), you must install [ffmpegthumbnailer](https://archlinux.org/packages/?name=ffmpegthumbnailer), [gst-libav](https://archlinux.org/packages/?name=gst-libav), [gst-plugins-ugly](https://archlinux.org/packages/?name=gst-plugins-ugly), and remove the content of `~/.cache/thumbnails/fail/`.

### Create a new document from the right-click menu

To get this option one has to create a `~/Templates/` folder in your home folder and place an empty file inside the folder through your favorite Terminal by `touch ~/Templates/new` or by using any other file manager. Then just restart Files.

On non-English installations, the templates directory might have another name. One can find the actual directory with `xdg-user-dir TEMPLATES`.

The templates directory can be configured in the `~/.config/user-dirs.dirs` file:

```
XDG_TEMPLATES_DIR="$HOME/some/path"
```

### Hiding files

Like most other file managers GNOME Files hides files with names starting with a dot by default.

GNOME Files additionally hides files when their names are listed in a `.hidden` file in the same directory (one filename per line). See [nautilus-hide](https://aur.archlinux.org/packages/nautilus-hide/) (AUR) for an extension that facilitates adding/removing entries from such `.hidden` files.

### Open current directory in Tilix

If you are using [tilix](https://aur.archlinux.org/packages/tilix/) (AUR) terminal you can easily add "Open in Tilix" option to the context menu of GNOME Files by installing its optional dependency [nautilus-python](https://archlinux.org/packages/?name=nautilus-python).

### Add a folder to bookmarks

To add a folder to your bookmarks, simply press `Ctrl+d` when you have the folder opened in Nautilus. Note that the list of bookmarks is shared with other GNOME-based graphical file managers (e.g. Nemo), so a folder added or removed from one will affect the bookmarks seen in the other.

### Custom scripts

Scripts placed in `~/.local/share/nautilus/scripts` can be run from the right click context menu of a file.

The context menu can also be organized into subfolders, e.g. `~/.local/share/nautilus/scripts/images` and `~/.local/share/nautilus/scripts/music`.

Scripts have access to the following environment variables:

```
NAUTILUS_SCRIPT_SELECTED_FILE_PATHS
NAUTILUS_SCRIPT_SELECTED_URIS
NAUTILUS_SCRIPT_CURRENT_URI
NAUTILUS_SCRIPT_WINDOW_GEOMETRY
```

Some example scripts:

`~/.local/share/nautilus/scripts/open-terminal-here`
```
#!/bin/sh
gnome-terminal
```

`~/.local/share/nautilus/scripts/remove-extension`
```
#!/bin/sh
echo "$NAUTILUS_SCRIPT_SELECTED_FILE_PATHS" | while read -r filename; do
    mv -n "$filename" "${filename%.*}"
done
```

> **Note:** Make sure the scripts are marked as [executable](../Help/Reading.md#make-executable). You may have to restart nautilus with `nautilus -q` for them to show up.

#### Keybinds

Keybinds to execute scripts can be assigned in the `~/.config/nautilus/scripts-accels` file:

```
; Example Keybinds
; Modifiers: <Control> <Alt> <Shift>
F4 open-terminal-here
<Alt>x remove-extension
```

> **Note:** You cannot overwrite any pre-existing nautilus keybinds.

## Troubleshooting

### Files is no longer the default file manager

This can be caused by the file association for directories being reset. Installing [anjuta](https://aur.archlinux.org/packages/anjuta/) (AUR) or [visual-studio-code-bin](https://aur.archlinux.org/packages/visual-studio-code-bin/) (AUR) tend to do this.

To solve this, open Files, right-click on a folder, and choose *Open With Other Application > Files > Select*. This will set the association for directories back to Files.

If this does not solve the issue, see [File manager functionality#Directories are not opened in the file manager](../File_manager_functionality.md#directories-are-not-opened-in-the-file-manager).

### Freezes for a few seconds after every copy operation

In case you have [kdeconnect](https://archlinux.org/packages/?name=kdeconnect) installed in your system, the problem might be caused by its file sharing module. Deactivate file sharing, and it should stop happening.

### Windows machines with shared folders do not show up in Network view

> **Tip:** See [Samba#Windows 1709 or up does not discover the samba server in Network view](../Samba.md#windows-1709-or-up-does-not-discover-the-samba-server-in-network-view) for the technical details.

To activate [WSD support](https://gitlab.gnome.org/GNOME/gvfs/-/issues/506), [install](../Help/Reading.md#installation-of-packages) [gvfs-wsdd](https://archlinux.org/packages/?name=gvfs-wsdd) to make GNOME/Files discover newer Windows machines in the network view.

### WebDAV missing from mounting options

Install [gvfs-dnssd](https://archlinux.org/packages/?name=gvfs-dnssd) and restart Nautilus.

### Run as a Program does not work without gnome-console

'Run as a Program' context menu option is hardcoded for [gnome-console](https://archlinux.org/packages/?name=gnome-console) and if you use different terminal and the default gnome terminal is not present, the context menu option will not do anything.

Since it's just executing `/usr/bin/kgx` (executable for [gnome-console](https://archlinux.org/packages/?name=gnome-console)) directly, you can create script (or symlink if your terminal has the same arguments) named `kgx` and place it inside `/usr/bin/` to use your terminal for 'Run as a Program' context menu option.

Example for using [wezterm-git](https://aur.archlinux.org/packages/wezterm-git/) (AUR) as a terminal for 'Run as a Program'

`/usr/bin/kgx`
```
#!/bin/sh

wezterm -e $@
```

> **Note:** [gnome-console](https://archlinux.org/packages/?name=gnome-console) will keep window open with output until manually closed once the child program finishes. Different terminal emulators (like wezterm) will close immediately after the program that is being run exits. Use something like `read -n 1 -s -r -p "Press any key to continue"` at the end of above script to pause it until any button is pressed.

### Open directory in an arbitrary terminal

It is possible to open a directory in a terminal emulator with "Open with..." right click menu entry. But the XDG desktop entry of the terminal is expected to contain appropriate `Exec` and `MimeType` values.

Following example shows how to create additional desktop entry for Alacritty terminal emulator which will be recognized by "Open with...".

`~/.local/share/applications/alacritty-directory.desktop`
```
[Desktop Entry]
Type=Application

# Flag `working-directory` takes argument
Exec=alacritty --working-directory %f
# MimeType contains special type `inode/directory;`
MimeType=inode/directory;

Icon=Alacritty
Terminal=false
Categories=System;TerminalEmulator;
Name=Open in Alacritty
GenericName=Terminal
StartupNotify=true
StartupWMClass=Alacritty
```

Run `update-desktop-database ~/.local/share/applications/` to apply changes.

If a terminal app became default file manager, it can be fixed with command `xdg-mime default org.gnome.Nautilus.desktop inode/directory`.

Check flags and desktop entry file of your preferred terminal application to adopt the example.
