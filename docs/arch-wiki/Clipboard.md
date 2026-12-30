---
title: "Clipboard"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Clipboard"
license: "GFDL-1.3-or-later"
aliases: ["PRIMARY", "SECONDARY"]
categories: ["X server", "Lists of software"]
revision: 882941
updated: "2026-08-07"
---

# Clipboard

**Related articles**

- [Copying text from a terminal](Copying_text_from_a_terminal.md)
- [Firefox#Middle-click behavior](Firefox/troubleshooting.md#middle-click-behavior)
- [GTK#Disable mouse paste](GTK.md#disable-mouse-paste)
- [Vim#Clipboard](Vim.md#clipboard)

> **This article or section needs expansion.** **Reason:** Describe clipboards for [Wayland](Wayland.md) and Xwayland. Some references: [\[1\]](https://wiki.gnome.org/Initiatives/Wayland/PrimarySelection), [\[2\]](https://github.com/swaywm/sway/issues/1012), [\[3\]](https://bugreports.qt.io/browse/QTBUG-66008), [\[4\]](https://gitlab.gnome.org/GNOME/gsettings-desktop-schemas/-/merge_requests/119). (Discuss in [Talk:Clipboard](https://wiki.archlinux.org/title/Talk:Clipboard))

According to [Wikipedia](https://en.wikipedia.org/wiki/Clipboard_%28computing%29):

The clipboard is a facility used for short-term data storage and/or data transfer between documents or applications, via [copy and paste](https://en.wikipedia.org/wiki/copy_and_paste) operations.

In both [Xorg](Xorg.md) and [Wayland](Wayland.md), the clipboard content is maintained by the program that copied it. If the program closes, the copied content becomes unavailable. To persist clipboard content, use a [clipboard manager](Clipboard.md#managers) that maintains its own copy of the clipboard content.

## History

In X10 ([1985](https://en.wikipedia.org/wiki/X_Window_System#Release_history)), [cut buffers](https://en.wikipedia.org/wiki/X_Window_selection#Cut_buffers) were introduced. These were limited buffers that stored arbitrary text and were used by most applications. However, they were inefficient and implementation of them varied, so selections were introduced. Cut buffers are long deprecated, and although some applications (such as [xterm](Xterm.md)) may have legacy support for them, it is both not likely and not recommended that they be used.

## Selections

[Freedesktop.org](Category/Freedesktop.org.md) describes the two main [selections](https://en.wikipedia.org/wiki/X_Window_selection#Selections) as follows:[\[5\]](https://specifications.freedesktop.org/clipboard-spec/latest/)

- **PRIMARY**: Used for the currently selected text, even if it is not explicitly copied, and for middle-mouse-click pasting. In some cases, pasting is also possible with a keyboard shortcut.
- **CLIPBOARD**: Used for explicit copy/paste commands involving keyboard shortcuts or menu items. Hence, it behaves like the single-clipboard system on Windows. Unlike PRIMARY, it can also handle [multiple data formats](https://stackoverflow.com/questions/3571179/how-does-x11-clipboard-handle-multiple-data-formats).

The majority of programs for [Xorg](Xorg.md), including [Qt](Qt.md) and [GTK](GTK.md) applications, follow this behavior. While [ICCCM](https://tronche.com/gui/x/icccm/) also defines a SECONDARY selection, it does not have a consensually agreed upon purpose. Despite the naming, all three selections are basically "clipboards". Rather than the old "cut buffers" system where arbitrary applications could modify data stored in the cut buffers, only one application may control or "own" a selection at one time. This prevents inconsistencies in the operation of the selections.

See the [Keyboard shortcuts](Keyboard_shortcuts.md) page which lists the default shortcuts in many programs.

It is also important to realize that according to the selection protocols, nothing is copied [until it is pasted](https://unix.stackexchange.com/questions/213840/how-to-toggle-or-turn-off-text-selection-being-sent-to-the-clipboard/213843#213843). For example, if you select some word in a terminal window, close the terminal and then want to paste it somewhere else, it will not work because the terminal is gone and the text has not been copied anywhere. If you want the word to be preserved after closing terminal window, consider installing a [clipboard manager](Clipboard.md#managers).

## Tools

This section lists command-line tools for X11 to manipulate the clipboards.

- **sselp** — Simple selection printer. Prints the selection to stdout.
  <https://tools.suckless.org/x/sselp> || [sselp](https://aur.archlinux.org/packages/sselp/) (AUR)

- **xclip** — A lightweight, command-line based interface to the clipboard.
  <https://github.com/astrand/xclip> || [xclip](https://archlinux.org/packages/?name=xclip)

- **xsel** — Command-line program for getting and setting the contents of the selection.
  <http://www.vergenet.net/~conrad/software/xsel/> || [xsel](https://archlinux.org/packages/?name=xsel)

Command-line tools for Wayland include:

- **wl-clip-persist** — Keep Wayland clipboard even after programs close
  <https://github.com/Linus789/wl-clip-persist> || [wl-clip-persist](https://archlinux.org/packages/?name=wl-clip-persist)

- **wl-clipboard** — A simple copy/paste tool for [Wayland](Wayland.md) compositors.
  <https://github.com/bugaevc/wl-clipboard> || [wl-clipboard](https://archlinux.org/packages/?name=wl-clipboard)

## Managers

This section lists clipboard managers which provide additional features such as clipboard persistence, history or synchronization between the PRIMARY and CLIPBOARD selections.

- **Anamnesis** — Clipboard manager that stores all the clipboard history and offers an interface to do a full-text search. It has both a command line and GUI mode available.
  <https://anamnesis.sourceforge.net/> || [anamnesis](https://aur.archlinux.org/packages/anamnesis/) (AUR)

- **Autocutsel** — Command line and daemon interfaces to synchronize PRIMARY, `CLIPBOARD` and cut buffer selections.
  <https://www.nongnu.org/autocutsel/> || [autocutsel](https://aur.archlinux.org/packages/autocutsel/) (AUR)

- **Clipboard** — Easy-to-use clipboard manager for terminals with multiple different clipboards, persistent clipboards, and regex selection.
  <https://github.com/Slackadays/Clipboard> || [clipboard](https://aur.archlinux.org/packages/clipboard/) (AUR)

- **Clipboard Indicator** — Clipboard manager extension for GNOME Shell. Adds a clipboard indicator to the top panel, and caches clipboard history.
  <https://github.com/Tudmotu/gnome-shell-extension-clipboard-indicator> || [gnome-shell-extension-clipboard-indicator-git](https://aur.archlinux.org/packages/gnome-shell-extension-clipboard-indicator-git/) (AUR)

- **Clipcat** — Clipboard manager written in Rust which allows user to select clipboard history from application launchers such as [dmenu](Dmenu.md), [rofi](Rofi.md).
  <https://github.com/xrelkd/clipcat> || [clipcat](https://archlinux.org/packages/?name=clipcat)

- **cliphist** — wayland clipboard manager with support for multimedia.
  <https://github.com/sentriz/cliphist> || [cliphist](https://archlinux.org/packages/?name=cliphist)

- **Clipman** — Clipboard manager plugin for the Xfce4 panel. It keeps the clipboard contents around while it is usually lost when you close an application. It is able to handle text and images, and has a feature to execute actions on specific text selections by matching them against regular expressions.
  <https://goodies.xfce.org/projects/panel-plugins/xfce4-clipman-plugin> || [xfce4-clipman-plugin](https://archlinux.org/packages/?name=xfce4-clipman-plugin)

- **Clipmenu** — Dmenu based clipboard manager
  <https://github.com/cdown/clipmenu/> || [clipmenu](https://archlinux.org/packages/?name=clipmenu)

- **Clipmon** — A lightweight clipboard manager for Wayland. Intended as a monitoring tool that will send a notification when an application pastes from the clipboard on its own (this feature is a work in progress).
  <https://git.sr.ht/~whynothugo/clipmon> || [clipmon-git](https://aur.archlinux.org/packages/clipmon-git/) (AUR)

- **Cursor Clip** — GTK4 Wayland Clipboard Manager written in Rust with dynamic positioning. Features a Windows 11–style clipboard history, adapted to native GNOME design.
  <https://github.com/Sirulex/cursor-clip> || [cursor-clip-git](https://aur.archlinux.org/packages/cursor-clip-git/) (AUR)

- **clipse** — A configurable, TUI-based clipboard manager application written in Go with minimal dependency.
  <https://github.com/savedra1/clipse> || [clipse](https://aur.archlinux.org/packages/clipse/) (AUR)

- **clipsim** — Simple and fast X clipboard manager written in C.
  <https://github.com/lucas-mior/clipsim> || [clipsim-git](https://aur.archlinux.org/packages/clipsim-git/) (AUR)

- **Clipster** — A lightweight, command-line-driven clipboard manager, written in Python.
  <https://github.com/mrichar1/clipster> || [clipster](https://aur.archlinux.org/packages/clipster/) (AUR)

- **Clipton** — Clipboard manager with a Rofi frontend.
  <https://github.com/madprops/clipton> || [clipton-git](https://aur.archlinux.org/packages/clipton-git/) (AUR)

- **clipvault** — Wayland clipboard manager, inspired by cliphist
  <https://github.com/rolv-apneseth/clipvault>. || [clipvault](https://aur.archlinux.org/packages/clipvault/) (AUR)

- **CopyQ** — Clever Qt clipboard manager with searchable and editable history, custom actions on items and command line support.
  <https://github.com/hluk/CopyQ> || [copyq](https://archlinux.org/packages/?name=copyq)

- **Gnome Clipboard History** — Gnome Clipboard History is a clipboard manager GNOME extension that saves what you've copied into an easily accessible, searchable history panel.
  <https://github.com/SUPERCILEX/gnome-clipboard-history> || [gnome-shell-extension-clipboard-history](https://aur.archlinux.org/packages/gnome-shell-extension-clipboard-history/) (AUR)

- **GPaste** — Clipboard management system that aims at being a new generation Parcellite, with a modular structure split in a couple of libraries and a daemon for adaptability. Offers a GNOME Shell extension and a CLI interface.
  <https://github.com/Keruspe/GPaste> || [gpaste](https://archlinux.org/packages/?name=gpaste)

- **[Greenclip](Greenclip.md)** — Simple clipboard manager to be integrated with rofi
  <https://github.com/erebe/greenclip> || [rofi-greenclip](https://aur.archlinux.org/packages/rofi-greenclip/) (AUR)

- **[Klipper](https://en.wikipedia.org/wiki/Klipper)** — Full featured clipboard manager for the KDE desktop.
  <https://userbase.kde.org/Klipper> || [plasma-workspace](https://archlinux.org/packages/?name=plasma-workspace)

- **Parcellite** — Lightweight yet feature-rich clipboard manager. It has both a command line and GUI mode available.
  <https://parcellite.sourceforge.net/> || [parcellite](https://archlinux.org/packages/?name=parcellite)

- **Qlipper** — Lightweight and cross-platform clipboard history applet based on Qt.
  <https://github.com/pvanek/qlipper/> || [qlipper](https://aur.archlinux.org/packages/qlipper/) (AUR)

- **xclipboard** — Official X clipboard command-line client.
  <https://www.x.org/releases/X11R7.5/doc/man/man1/xclipboard.1.html> || [xorg-xclipboard](https://archlinux.org/packages/?name=xorg-xclipboard)

- **xcmenu** — Clipboard synchronizer developed for window manager users.
  <https://github.com/dindon-sournois/xcmenu> || [xcmenu-git](https://aur.archlinux.org/packages/xcmenu-git/) (AUR)

## Tips and tricks

### Disabling middle-click paste

The following disables the middle-click pasting behavior by automatically clearing PRIMARY, without disabling the middle-click button or altering its other functionalities (like opening in a new tab or scrolling).

#### Globally using sxhkd

Using [sxhkd](Sxhkd.md), add the following to the [configuration file](Sxhkd.md#configuration):

```
~button2
    ;echo -n | xclip -in
```

The command makes use of [xclip](https://archlinux.org/packages/?name=xclip). See [sxhkd#Usage](Sxhkd.md#usage) for configuring sxhkd to autostart.

#### Globally using xsel

Run the script

```
#!/bin/sh
while true; do
    xsel --follow --input --nodetach </dev/null
done
```

#### Application-specific

- [GTK](GTK.md) — See [GTK#Disable mouse paste](GTK.md#disable-mouse-paste)
- [Firefox](Firefox.md) — See [Firefox#Middle-click behavior](Firefox/troubleshooting.md#middle-click-behavior)
- [LibreOffice](LibreOffice.md) — Can be disabled from Tools > Options > LibreOffice > View > Mouse

### Synchronization on Wayland

Clipboards on Wayland can be synchronized with [wl-clipboard](https://archlinux.org/packages/?name=wl-clipboard) using `wl-paste --primary --watch wl-copy`. See [Copying text from a terminal](Copying_text_from_a_terminal.md) for more examples.

### Using cliphist with Sway

This example uses [cliphist](https://archlinux.org/packages/?name=cliphist) with [Sway](Sway.md) and [wofi](https://archlinux.org/packages/?name=wofi):

`~/.config/sway/config`
```
exec wl-paste --watch cliphist store
bindsym Mod1+p exec cliphist list | wofi -S dmenu | cliphist decode | wl-copy
```

## See also

- [Cut-and-paste in X](https://specifications.freedesktop.org/clipboard-spec/latest/)
- [X Selections, Cut Buffers, and Kill Rings.](https://www.jwz.org/doc/x-cut-and-paste.html)
- [X11: How does “the” clipboard work?](https://www.uninformativ.de/blog/postings/2017-04-02/0/POSTING-en.html)
- [Wayland's Primary selection protocol](https://wayland.app/protocols/primary-selection-unstable-v1)
