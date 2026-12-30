---
title: "PCManFM"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/PCManFM"
license: "GFDL-1.3-or-later"
categories: ["File managers", "LXDE"]
revision: 855695
updated: "2025-12-09"
---

# PCManFM

**Related articles**

- [LXDE](LXDE.md)
- [Openbox](Openbox.md)
- [File manager functionality](File_manager_functionality.md)
- [SpaceFM](SpaceFM.md)
- [Thunar](Thunar.md)
- [GNOME Files](GNOME/Files.md)
- [Nemo](Nemo.md)

[PCManFM](https://en.wikipedia.org/wiki/PCManFM) is an extremely fast and lightweight file manager and the standard file manager of [LXDE](LXDE.md). It uses [GTK](GTK.md) for its UI and [GVFS](File_manager_functionality.md#mounting) (within GNOME's [GIO](https://en.wikipedia.org/wiki/GIO_%28Software%29) library) to provide virtual filesystem functionality such as trashing files and mounting remote filesystems.

[PCManFM-Qt](https://github.com/lxqt/pcmanfm-qt) is a port to [Qt](Qt.md) which is the standard file manager of [LXQt](LXQt.md). Despite using Qt as the UI toolkit, PCManFM-Qt retains [GVFS](File_manager_functionality.md#mounting) rather than using KDE's [KIO](https://en.wikipedia.org/wiki/KIO) [\[1\]](https://blog.lxde.org/2013/02/19/pcmanfm-file-manager-is-ported-to-qt/). At their cores, both file managers are desktop-environment-agnostic.

## Installation

[Install](Help/Reading.md#installation-of-packages) one of the following the packages:

- [GTK 3](GTK.md): [pcmanfm](https://archlinux.org/packages/?name=pcmanfm)
- [Qt6](Qt.md): [pcmanfm-qt](https://archlinux.org/packages/?name=pcmanfm-qt)

Optionally also install [gvfs](https://archlinux.org/packages/?name=gvfs) for support for mounting volumes (with [udisks](Udisks.md)), managing trash, and exploring remote filesystems. Certain protocols such as SMB may require additional dependencies mentioned in [Gvfs](File_manager_functionality.md).

## Desktop management

PCManFM can manage the desktop, including setting a background wallpaper and showing desktop icons. To launch the desktop manager, run:

```
$ pcmanfm --desktop
```

The native desktop menu of the window manager will be replaced with that provided by PCManFM. The native menu can be restored from the PCManFM menu by selecting *Desktop Preferences* and then enabling the *Show menus provided by window managers when desktop is clicked* option in the *Advanced* tab.

### Desktop preferences

If using the native desktop menu provided by a window manager, enter the following command to set or amend desktop preferences at any time:

```
$ pcmanfm --desktop-pref
```

Consider adding this command to a keybind and/or the native desktop menu for easy access.

### Creating new icons

Files can be dragged and dropped directly onto the desktop. To create shortcuts for applications, copy their `.desktop` files to the `~/Desktop` directory. Do not drag and drop the files there as they will be moved completely. The command is:

```
$ cp /usr/share/applications/name-of-application.desktop ~/Desktop
```

For example to create a desktop shortcut for [lxterminal](https://archlinux.org/packages/?name=lxterminal):

```
$ cp /usr/share/applications/lxterminal.desktop ~/Desktop
```

For those who used the [XDG user directories](XDG_user_directories.md) program to create their `$HOME` directories, no further configuration will be required.

## Daemon mode

To run PCManFM as a background daemon (i.e. to automatically mount removable media), use:

```
$ pcmanfm --daemon-mode
```

Only one instance of PCManFM may run as a daemon at atime.

Should automount fail, see [udisks](Udisks.md).

## Autostarting

PCManFM may be [autostarted](Autostarting.md#on-xorg-startup) as a [daemon](Systemd.md) process or to manage the desktop.

## Additional features and functionality

Less experienced users should be aware that a file manager alone — especially when installed in a standalone [window manager](Window_manager.md) such as [Openbox](Openbox.md) — will not provide the features and functionality users of full desktop environments such as [Xfce](Xfce.md) and [KDE](KDE.md) will be accustomed to. Review the [file manager functionality](File_manager_functionality.md) article for further information.

## Tips and tricks

### Get thumbnails for other file types

See [File manager functionality#Use PCManFM to get thumbnails for other file types](File_manager_functionality.md#use-pcmanfm-to-get-thumbnails-for-other-file-types).

### Set the terminal emulator

You can configure what terminal emulator PCManFM should use for *Tools > Open Current Folder in Terminal* under *Edit > Preferences > Advanced*.

### Integrate an archiver

It is possible to choose the integrated archiver under *Edit > Preferences > Advanced*. PCManFM and PCManFM-Qt both support [file-roller](https://archlinux.org/packages/?name=file-roller), [xarchiver](https://archlinux.org/packages/?name=xarchiver), [engrampa](https://archlinux.org/packages/?name=engrampa) and [ark](https://archlinux.org/packages/?name=ark) [\[2\]](https://github.com/lxde/libfm/blob/5346a5390a0881d5713a71e15f371132680056ee/data/archivers.list) [\[3\]](https://github.com/lxqt/libfm-qt/blob/d5c15390917f55a0d8ee3283234addf4f8bf5a40/data/archivers.list). PCManFM-Qt additionally supports [lxqt-archiver](https://archlinux.org/packages/?name=lxqt-archiver), which is the default choice for LXQt.

### Adding custom items to the context menu

PCManFM supports [Desktop file specification extension](https://web.archive.org/web/20180627170128/http://www.nautilus-actions.org/?q=node/377) (DES-EMA) which allows you to add arbitrary items to the context menu of files and directories. To add your own items, create `~/.local/share/file-manager/actions/` (if it does not already exist) and add `.desktop` files inside:

`~/.local/share/file-manager/actions/action.desktop`
```
[Desktop Entry]
Type=Action
Profiles=profile_id
Name=Action name in English
Name[cc]=Action name in Language
Icon=Icon name
# Example: Icon=text-editor
 
[X-Action-Profile profile_id]
MimeTypes=MIME-types (semicolon separated)
Exec=command and arguments
# Example: Exec=gedit %f
```

You can bind one or more profiles to a single action by listing their id separated by semicolons. Profiles allow you to specify which commands to execute for which file types — thus the same action can run different commands depending on the type of file selected. Besides specific MIME types (e.g. `text/plain` for text files), you can use the following general types:

- `all/allfiles` - any files;
- `inode/directory` - any directories;
- `all/all` - any files and directories.

> **Note:** It is possible to run commands as root using [pkexec](Polkit.md), but calling it directly will not work and you need to create an intermediate script as described on [LXDE's wiki](https://web.archive.org/web/20220428194115/https://wiki.lxde.org/en/PCManFM#pkexec_method).

### Templates are accessible under *Create New...*

PCManFM adds the files in `~/Templates` as *Create New...* context menu items on startup.

### Thumbnails

> **The factual accuracy of this article or section is disputed.** **Reason:** When using a modern SSD, PCManFM can render thumbnails for directories containing thousands of media files without issue. (Discuss in [Talk:PCManFM](https://wiki.archlinux.org/title/Talk:PCManFM))

Like some other file managers (e.g. [Nautilus](GNOME/Files.md)), PCManFM will load previews of all images in a folder. To not abuse the HDD, keep the number of images in a folder to a hundred.

## Troubleshooting

### "Open With" dialog window empty

If you do not see any applications to choose from in the open with dialog, then you can try removing [gnome-menus](https://archlinux.org/packages/?name=gnome-menus) and instead install [lxmenu-data](https://archlinux.org/packages/?name=lxmenu-data). Furthermore, set the following [environment variables](Environment_variables.md):

- `XDG_MENU_PREFIX=lxde-`
- `XDG_CURRENT_DESKTOP=LXDE`

### No "Applications"

You can try this method: Delete all files in the `$HOME/.cache/menus` directory, and run PCManFM again.

PCManFM requires the environment variable `XDG_MENU_PREFIX` to be set. The value of the variable should match the beginning of a file present in the `/etc/xdg/menus/` directory. See [#"Open With" dialog window empty](PCManFM.md#open-with-dialog-window-empty).

See these threads for more information: [\[4\]](https://bbs.archlinux.org/viewtopic.php?pid=1110903), and especially this post from the Linux Mint forums: [\[5\]](https://forums.linuxmint.com/viewtopic.php?f=175&t=53986#p501920)

### No icons

> **The factual accuracy of this article or section is disputed.** **Reason:** Should we be suggesting editing the global gtk configuration for a file manager? (Discuss in [Talk:PCManFM](https://wiki.archlinux.org/title/Talk:PCManFM))

> **This article or section needs expansion.** **Reason:** Software also supports gtk3, although only gtk2 referenced here (Discuss in [Talk:PCManFM](https://wiki.archlinux.org/title/Talk:PCManFM))

If you are using a [window manager](Window_manager.md) instead of a [desktop environment](Desktop_environment.md) and you have no icons for folders and files, specify a GTK icon theme.

If you have e.g. [oxygen-icons](https://archlinux.org/packages/?name=oxygen-icons) installed, edit `~/.gtkrc-2.0` **or** `/etc/gtk-2.0/gtkrc` and add the following line:

```
gtk-icon-theme-name = "oxygen"
```

> **Note:** All instances of PCManFM have to be restarted for changes to apply!

Else, use an different one (*gnome*, *hicolor*, and *locolor* do not work). To list all installed icon themes:

```
$ ls ~/.icons/ /usr/share/icons/
```

If none of them is suitable, install one. To list all installable icon packages:

```
$ pacman -Ss icon-theme
```

> **Tip:** For an alternative GUI solution, install [lxappearance](https://archlinux.org/packages/?name=lxappearance) and apply an icon theme from there.

### No "Previous/Next Folder" functionality with mouse buttons

A method to fix this is with [Xbindkeys](Xbindkeys.md).

Install [xbindkeys](https://archlinux.org/packages/?name=xbindkeys), [xvkbd](https://aur.archlinux.org/packages/xvkbd/) (AUR) and edit `~/.xbindkeysrc` to contain the following:

`~/.xbindkeysrc`
```
# Sample .xbindkeysrc for a G9x mouse.
"/usr/bin/xvkbd -text '\[Alt_L]\[Left]'"
 b:8
"/usr/bin/xvkbd -text '\[Alt_L]\[Right]'"
 b:9
```

Actual button codes can be obtained with package [xorg-xev](https://archlinux.org/packages/?name=xorg-xev).

Add:

```
xbindkeys &
```

to your `~/.xinitrc` to execute *xbindkeys* on log-in.

### --desktop parameter not working or crashing X-server

Make sure you have ownership and write permissions on `~/.config/pcmanfm`.

Setting the wallpaper either by using the `--desktop-pref` parameter or editing `~/.config/pcmanfm/default/pcmanfm.config` solves the problem.

### Terminal emulator advanced configuration not saved

> **The factual accuracy of this article or section is disputed.** **Reason:** Why would the libfm configuration file not have the "right permissions" by default? (Discuss in [Talk:PCManFM](https://wiki.archlinux.org/title/Talk:PCManFM))

Make sure you have the right permissions on the libfm configuration file:

```
$ chmod -R 750 ~/.config/libfm
$ chmod 640 ~/.config/libfm/libfm.conf
```

### Make PCManFM remember your preferred Sort Files settings

You can use *View > Sort Files* to change the order in which PCManFM lists the files, but PCManFM will not remember that the next time you start it. To make it remember, go to *Edit > Preferences* and close. That will write your current sort_type and sort_by values into `~/.config/pcmanfm/LXDE/pcmanfm.conf`.

### "Not authorized" error when attempting to mount drive

Make this [polkit](Polkit.md) rule in `/etc/polkit-1/rules.d/00-mount-internal.rules`:

`/etc/polkit-1/rules.d/00-mount-internal.rules`
```
polkit.addRule(function(action, subject) {
   if ((action.id == "org.freedesktop.udisks2.filesystem-mount-system" &&
      subject.local && subject.active && subject.isInGroup("storage")))
      {
         return polkit.Result.YES;
      }
});
```

And add yourself to the storage [user group](Users_and_groups.md#group-management).

### Operation not supported

Check first if you forgot to install the optional dependency [gvfs](https://archlinux.org/packages/?name=gvfs), otherwise see the article on [Session permissions](General_troubleshooting.md#session-permissions).

### Passwords are forgotten on system restart

Install a keyring application like [GNOME/Keyring](GNOME/Keyring.md), [KDE Wallet](KDE_Wallet.md) or [lxqt_wallet](https://aur.archlinux.org/packages/lxqt_wallet/) (AUR) for network shares or an [SSH agent](SSH_keys.md#ssh-agents) if appropriate.

### Empty Network place in PCManFM

Install [gvfs-dnssd](https://archlinux.org/packages/?name=gvfs-dnssd) and [gvfs-wsdd](https://archlinux.org/packages/?name=gvfs-wsdd).

Also check that `avahi-daemon.service` is [enabled](Help/Reading.md#control-of-systemd-units) and [started](Help/Reading.md#control-of-systemd-units).
