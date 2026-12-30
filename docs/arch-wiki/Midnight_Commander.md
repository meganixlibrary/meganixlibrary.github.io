---
title: "Midnight Commander"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Midnight_Commander"
license: "GFDL-1.3-or-later"
aliases: ["Mc"]
categories: ["File managers", "Console applications"]
revision: 862481
updated: "2026-01-23"
---

# Midnight Commander

**Related articles**

- [File manager functionality](File_manager_functionality.md)
- [lf](Lf.md)
- [nnn](Nnn.md)
- [ranger](Ranger.md)
- [Vifm](Vifm.md)

[Midnight Commander](https://midnight-commander.org/) is a visual shell for [Unix-like](https://en.wikipedia.org/wiki/Unix-like) systems. It is an [orthodox](https://en.wikipedia.org/wiki/Category:Orthodox_file_managers) (two-pane) file manager, supporting standard file operations, virtual filesystems, panelizing of external commands, and user menus. It also includes an internal viewer [mcview(1)](https://man.archlinux.org/man/mcview.1), editor [mcedit(1)](https://man.archlinux.org/man/mcedit.1), and visual diff tool [mcdiff(1)](https://man.archlinux.org/man/mcdiff.1).

As it is based on versatile text interfaces — [ncurses or S-Lang](https://invisible-island.net/ncurses/ncurses-slang.html) — it works on a [regular console](Linux_console.md), inside an [X Window terminal](List_of_applications/Utilities/terminal.md#terminal-emulators), over [Secure Shell](Secure_Shell.md) (SSH) connections, and all kinds of remote shells.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [mc](https://archlinux.org/packages/?name=mc) package.

### Skins

Midnight Commander comes with multiple skins by default. You can set the skin in *Options > Appearance*.

Additional third-party skins can be installed separately:

- **mc-solarized-git** — Solarized color scheme for Midnight Commander.
  <https://github.com/nkulikov/mc-solarized-skin> || [mc-solarized-git](https://aur.archlinux.org/packages/mc-solarized-git/) (AUR)

- **mc-skin-modarin-debian** — Thin versions of the *modarin* theme.
  <https://launchpad.net/debian/+source/mc/3:4.8.13-3> || [mc-skin-modarin-debian](https://aur.archlinux.org/packages/mc-skin-modarin-debian/) (AUR)

See also [mc(1) § Skins](https://man.archlinux.org/man/mc.1#Skins).

## Configuration

Most of the Midnight Commander settings can be changed from the menus. However, a small number of settings such as clipboard commands, codeset detection and parameters for external editors can only be changed from `~/.config/mc/ini`. See [mc(1) § Special Settings](https://man.archlinux.org/man/mc.1#Special_Settings) and following for a complete description of options.

Additionally, the following environment variables are respected: `MC_SKIN`, `MC_KEYMAP`, `MC_XDG_OPEN`, `MC_COLOR_TABLE`, `MC_DATADIR`, `MC_PROFILE_ROOT` (was `MC_HOME` prior to [v4.8.19](https://github.com/MidnightCommander/mc/blob/151b08b412c164311ce0d2d92ce3c19d2866c008/doc/NEWS#L5)), `KEYBOARD_KEY_TIMEOUT_US`, `PAGER`, `EDITOR`, `VIEWER`.

See also [mc(1) § FILES](https://man.archlinux.org/man/mc.1#FILES).

### extfs

*extfs* allows to easily create new virtual filesystems for Midnight Commander. See `/usr/lib/mc/extfs.d/README` for details.

## Usage

### Interface

In prominent view are two vertical panes. Either can list directory contents, show a plain text preview, file details, or a directory tree (see [mc(1) § Directory Tree](https://man.archlinux.org/man/mc.1#Directory_Tree)). File operations are accessible through the function keys or the mouse. More options are visible in a dynamic user menu (`F2`) and option menu (`F9`). Keys above `F12` (`F13` up to `F20`) are accessible through `Shift`. Menu and dialog options have one letter highlighted - pressing this letter (or `Alt+Letter` inside a text entry) directly activates the respective option.

Below, a command line is visible, connected to a subshell. This shell is generally of the same type Midnight Commander was launched from, and may be switched to at will (`Ctrl+o`), see [mc(1) § The subshell support](https://man.archlinux.org/man/mc.1#The_subshell_support). On this command line, *cd* is interpreted by Midnight Commander, and not passed to the shell for execution. As such, special completion (such as from [Zsh](Zsh.md)) is unavailable. Files in the pane interact with the command line; for example, `Alt+Enter` copies the name of a (selected) file to the command line.

Keybindings are generally similar to [GNU Emacs](Emacs.md). A more strict emacs keymap can be enabled (see [mc(1) § Redefine hotkey bindings](https://man.archlinux.org/man/mc.1#Redefine_hotkey_bindings)). New users may however use [Lynx](List_of_applications/Internet/web-browsers.md)-like (arrow) keybindings (enabled in *Options > Panel options*) and mouse clicks for navigation.

Mouse support for Linux virtual consoles can be enabled with [General purpose mouse](General_purpose_mouse.md).

### Modules

These can be called via the Midnight Commander interface (with *Use internal* enabled in *Options > Configuration*), or separately as [symbolic links](https://en.wikipedia.org/wiki/Symbolic_links) to the *mc* binary.

- [mcedit(1)](https://man.archlinux.org/man/mcedit.1) — Text and binary file editor, with regex replace, syntax highlighting, macros and shell piping
- [mcview(1)](https://man.archlinux.org/man/mcview.1) — Text and hex viewer with goto marks and regex search
- [mcdiff(1)](https://man.archlinux.org/man/mcdiff.1) — Compares and edits two files in-place (`Ctrl+x` `d`)

Per Midnight Commander instance, multiple modules can be run concurrently and you can switch between them using `` Alt+` ``, see [mc(1) § Screen selector](https://man.archlinux.org/man/mc.1#Screen_selector). External editors may be used instead, and parameters configured accordingly.

## Tips and tricks

### Start from the menu

Midnight Commander (and likewise, [mcedit(1)](https://man.archlinux.org/man/mcedit.1) and its other subcommands) can be run from the [app launcher](List_of_applications/Other/desktop-environments.md#application-launchers) with the correct [desktop entry](Desktop_entries.md). For example:

```
[Desktop Entry]
Type=Application
Version=1.5
Name=Midnight Commander
Comment=Visual file manager
Exec=mc %f
Icon=MidnightCommander
MimeType=inode/directory
Terminal=true
Categories=ConsoleOnly;FileManager;Utility;
```

With many [terminal emulators](List_of_applications/Utilities/terminal.md#terminal-emulators) gaining [D-Bus](D-Bus.md) activation capabilities, it is also possible to [create a D-Bus service](https://web.archive.org/web/20220927203408if_/https://svestka.biz/posts/mc-as-standalone-application/) to trigger them to open a new tab/pane and invoke `mc` there, with a [Systemd](Systemd.md) unit acting as the listener for the trigger.

### Trash support

Midnight Commander does [not support](https://midnight-commander.org/ticket/3072) a trash can by default.

#### Using libtrash

Install the [libtrash](https://aur.archlinux.org/packages/libtrash/) (AUR) package, and create an *mc* alias in the initialization file of your shell (e.g., `~/.bashrc` or `~/.zshrc`):

```
alias mc='LD_PRELOAD=/usr/lib/libtrash.so mc'
```

To apply the changes, reopen your shell session or `source` the shell initialization file.

Default settings are defined in `/etc/libtrash.conf.sys`; the default trash directory is `~/Trash/`. You can overwrite these settings per-user in `~/.libtrash`, for example:

`~/.libtrash`
```
TRASH_CAN = .Trash
INTERCEPT_RENAME = NO
IGNORE_EXTENSIONS= o;exe;com
UNCOVER_DIRS=/dev
```

Now files deleted by Midnight Commander will be moved to the `~/.Trash/` directory.

> **Warning:**
> - Applications launched from Midnight Commander inherit `LD_PRELOAD`, which may cause problems with some applications. [\[1\]](https://pages.stern.nyu.edu/~marriaga/software/libtrash/)
> - With `GLOBAL_PROTECTION = YES` set (default), files deleted outside the home directory are moved to the trash, even if they are on a different partition. Depending on the file, this may cause a significant delay.

See also [this thread on the GNOME mailing list](https://mail.gnome.org/archives/mc/2010-March/msg00041.html).

### mcedit syntax highlighting

The [mcedit(1) § SYNTAX HIGHLIGHTING](https://man.archlinux.org/man/mcedit.1#SYNTAX_HIGHLIGHTING) section [lacks](https://midnight-commander.org/ticket/4543) some essential information from the [corresponding section](https://github.com/paulsheer/cooledit/blob/216a795a675efbaaf49e3ad3cbd324df3d6b84c3/man/cooledit.1#L477) of `man 1 cooledit`. Read both *mcedit* and [cooledit](https://github.com/paulsheer/cooledit) manual pages, or apply the [patch](https://github.com/MidnightCommander/trac-archive/blob/master/attachments/ticket/4543/merge_cooledit_syntax_highlighting.patch).

## Troubleshooting

### Exit to the current directory

On exit, the shell returns to the directory Midnight Commander was started from, instead of the last active directory. A wrapper script is included, which can be used by adding this line to your `~/.bashrc` or `~/.zshrc`:

```
alias mc=". /usr/lib/mc/mc-wrapper.sh"
```

For the [fish](Fish.md) shell use this wrapper: [mc.fish](https://gist.github.com/MeganerdNL/3b965572427514a3548e23159d8e4c7e). Place it to `~/.config/fish/functions/mc.fish` or execute the content inside `fish` shell and than run

```
funcsave mc 
```

Another simple workaround is to use the subshell (`Ctrl+o`). This may however interfere with other terminal applications.

### Garbled screen

Press `Ctrl+l` to redraw the display. This only redraws, but does not refresh (`Ctrl+r`) the file list.

### Opening files

Midnight Commander reads the `MC_XDG_OPEN` [environment variable](Environment_variables.md) to open files, which defaults to [xdg-open](Xdg-utils.md#xdg-open) [when](https://github.com/MidnightCommander/mc/blob/master/misc/ext.d/misc.sh.in) unset.

If Midnight Commander is blocked until the resulting process ends, or the process exits together with mc, use `nohup &`:

`~/bin/nohup-open`
```
#!/bin/bash
nohup xdg-open "$@" &
```

And set `MC_XDG_OPEN` accordingly:

```
$ export MC_XDG_OPEN=~/bin/nohup-open
```

> **Tip:** When [#Using libtrash](Midnight_Commander.md#using-libtrash), add `unset LD_PRELOAD` before *xdg-open* in the script.

### Find file shows no results

If the *Find file* dialog (accessible with `Alt+?`, or `Esc+?`, or the *F9 (menu) > Command > Find file*) shows no results, check the current directory for *symbolic links*. *Find file* does not follow *symbolic links*, so use bind mounts (see [mount(8)](https://man.archlinux.org/man/mount.8)) instead, or the *External panelize* command.

### Broken shortcuts

With certain terminal definitions such as `screen-256color` or `xterm-termite`, shortcuts such as `Shift+F6` may not work or act as different combinations. To remedy this, assign the terminal sequences manually with the *Learn keys* dialog.

Settings will be stored in the `~/.config/mc/ini` file, for example for `screen-256color`:

> **Note:** The following example assumes `F13`–`F20` are bound to `Shift+F3`–`Shift+F10`.

```
[terminal:screen-256color]
f1=\\eOP
f2=\\eOQ
f3=\\eOR
f4=\\eOS
f5=\\e[15~
f6=\\e[17~
f7=\\e[18~
f8=\\e[19~
f9=\\e[20~
f10=\\e[21~
f11=\\e[23~
f12=\\e[24~
f13=\\e[1\;2R
f14=\\e[1\;2S
f15=\\e[15\;2~
f16=\\e[17\;2~
f17=\\e[18\;2~
f18=\\e[19\;2~
f19=\\e[20\;2~
f20=\\e[21\;2~
complete=\\e^i
backtab=\\e[Z
backspace=^?
```

### Xterm window title customization

*Xterm window title* format is [hardcoded](https://github.com/MidnightCommander/mc/blob/ce571933c9f642ff4ef2197a395da9aa2bb14120/src/filemanager/layout.c#L1567) to `mc [username@hostname]:current/path`, also see the [corresponding ticket](https://midnight-commander.org/ticket/1364).

[mc(1) § Screen selector](https://man.archlinux.org/man/mc.1#Screen_selector) (*Screen list*) file manager (*Panels:*) entry format is [hardcoded](https://github.com/MidnightCommander/mc/blob/ce571933c9f642ff4ef2197a395da9aa2bb14120/src/filemanager/filemanager.c#L439) too.

[mcdiff(1)](https://man.archlinux.org/man/mcdiff.1), [mcedit(1)](https://man.archlinux.org/man/mcedit.1) and [mcview(1)](https://man.archlinux.org/man/mcview.1) do [not](https://midnight-commander.org/ticket/4538) change *Xterm window title* at all.

## See also

- [Wikipedia:Midnight Commander](https://en.wikipedia.org/wiki/Midnight_Commander)
- [linuxcommand.org: more details and examples for the dynamic user menu (F2)](https://linuxcommand.org/lc3_adv_mc.php)
