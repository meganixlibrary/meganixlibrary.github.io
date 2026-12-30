---
title: "Copying text from a terminal"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Copying_text_from_a_terminal"
license: "GFDL-1.3-or-later"
categories: ["Terminal emulators"]
revision: 872681
updated: "2026-05-01"
---

# Copying text from a terminal

Most mature terminal emulators permit users to copy or save their contents.

## General approach

In graphical terminal emulators, contents are typically selectable by mouse, and can then be copied using the context menu, *Edit* menu or a key combination such as `Ctrl+Shift+c`.

### Terminals without CLIPBOARD selection

#### Xorg

Some emulators do not support the [CLIPBOARD selection](Clipboard.md#selections) natively, and copy data to the PRIMARY selection. For them [xclip](https://archlinux.org/packages/?name=xclip) may be used:

```
$ xclip -o | xclip -selection clipboard -i
```

The above command reads data from the PRIMARY selection and writes it to CLIPBOARD selection.

Other [clipboard managers](Clipboard.md#managers) such as [autocutsel](https://aur.archlinux.org/packages/autocutsel/) (AUR) provide automatic synchronization between selection buffers.

#### Wayland

Utilities like [wl-clipboard](https://archlinux.org/packages/?name=wl-clipboard) and [clipboard](https://aur.archlinux.org/packages/clipboard/) (AUR) can copy data to the Wayland clipboard:

```
$ command 2>&1 | wl-copy --type 'text/plain;charset=utf-8'
```

### Intercepting commands output

Use [tee](Core_utilities.md#nonessentials) to intercept the output of a command.

```
$ command 2>&1 | tee output-file
```

After the `command` is executed, `output-file` will contain its output, while having displayed the output at the same time.

### Accessing Linux terminal backlog

The backlog of a native terminal named `/dev/ttyN` may be accessed via `/dev/vcsN`. Hence, if one is working in `/dev/tty1`, the following snippet will let store the backlog in a file `output-file`:

```
# cat /dev/vcs1 > output-file
```

## Comparison of common emulators

> **The factual accuracy of this article or section is disputed.** **Reason:** Some "No" entries in this table may be wrong. (Discuss in [Talk:Copying text from a terminal#A cheatsheet for common emulators: "No" entries factual accuracy](https://wiki.archlinux.org/title/Talk:Copying_text_from_a_terminal#A_cheatsheet_for_common_emulators:_%22No%22_entries_factual_accuracy))

Unless the "Key combination" column states otherwise, the key combination is `Ctrl+Shift+c`.

| Emulator | Select to PRIMARY | CLIPBOARD | CLIPBOARD | CLIPBOARD | CLIPBOARD | CLIPBOARD |
|---|---|---|---|---|---|---|
| **Emulator** | **Select to PRIMARY** | **Key combination** | **Context menu** | **Window menu** | **Select** |  |
| [Alacritty](Alacritty.md) | Yes | Yes | No | No | No |  |
| [aterm](https://aur.archlinux.org/packages/aterm/) (AUR) | Yes | No | No | No | No |  |
| [eterm](https://aur.archlinux.org/packages/eterm/) (AUR) | Yes | No | No | No | No |  |
| [foot](Foot.md) | Yes | Yes | No | No | Optional |  |
| [germinal](https://aur.archlinux.org/packages/germinal/) (AUR) | Yes | Yes | Yes | No | No |  |
| [Guake](Guake.md) | Yes | Yes | Yes | No | No |  |
| [Konsole](Konsole.md) | Yes | Yes | Yes | Yes | Optional |  |
| [lilyterm-git](https://aur.archlinux.org/packages/lilyterm-git/) (AUR) | Yes | Yes `Ctrl+Delete` | Yes | No | No |  |
| [lxterminal](https://archlinux.org/packages/?name=lxterminal) | Yes | Yes | Yes | Yes | No |  |
| [mate-terminal](https://archlinux.org/packages/?name=mate-terminal) | Yes | Yes | Yes | Yes | No |  |
| [mlterm](https://aur.archlinux.org/packages/mlterm/) (AUR) | Yes | Yes | No | No | Yes |  |
| [pantheon-terminal](https://archlinux.org/packages/?name=pantheon-terminal) | Yes | Yes | Yes | No | No |  |
| [PuTTY](PuTTY.md) | Yes | No | No | No | No |  |
| [qterminal](https://archlinux.org/packages/?name=qterminal) | Yes | Yes | Yes | Yes | No |  |
| [roxterm](https://aur.archlinux.org/packages/roxterm/) (AUR) | Yes | Yes | Yes | Yes | No |  |
| [rxvt-unicode](Rxvt-unicode.md) | Yes | Yes `Ctrl+Alt+c` | No | No | Optional |  |
| [sakura](https://archlinux.org/packages/?name=sakura) | Yes | Yes | Yes | Yes | No |  |
| [st](St.md) | Yes | Yes | No | No | No |  |
| [Terminator](Terminator.md) | Yes | Yes | Yes | No | No |  |
| [terminology](https://archlinux.org/packages/?name=terminology) | Yes | Yes | Yes | No | No |  |
| [Termite](Termite.md) | Yes | Yes | No | No | No |  |
| [Tilda](List_of_applications/Utilities/terminal.md#vte-based) | Yes | Yes | Yes | No | No |  |
| [xfce4-terminal](https://archlinux.org/packages/?name=xfce4-terminal) | Yes | Yes | Yes | Yes | No |  |
| [xterm](Xterm.md) | Yes | Optional[\[1\]](https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=588785) | No | No | Yes |  |
| [Yakuake](Yakuake.md) | Yes | Yes | Yes | No | Optional |  |

## Special cases

### putty

The [xclip approach](Copying_text_from_a_terminal.md#terminals-without-clipboard-selection) works for *putty*: one just has to remember that the *xclip* invocation should be done on the local computer (in another terminal), not on the remote machine to which *putty* is connected.

### urxvt

Selecting text to CLIPBOARD requires the `selection-to-clipboard` perl extension. See [rxvt-unicode#Clipboard](Rxvt-unicode.md#clipboard) for details.

### xterm

Access to the CLIPBOARD selection in *xterm* requires [additional steps](Xterm.md#primary-or-clipboard).

### mlterm

In addition to `Ctrl+Shift+c`, you can use `Ctrl+Insert` if you do not want to kill processes accidentally.
