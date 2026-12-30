---
title: "rxvt-unicode"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Rxvt-unicode"
license: "GFDL-1.3-or-later"
aliases: ["Rxvt", "URxvt", "Urxvt"]
categories: ["Terminal emulators"]
revision: 863975
updated: "2026-02-05"
---

# rxvt-unicode

**Related articles**

- [/Tips and tricks](Rxvt-unicode/Tips_and_tricks.md)
- [List of applications/Utilities#Terminal emulators](List_of_applications/Utilities/terminal.md#terminal-emulators)

[rxvt-unicode](http://software.schmorp.de/pkg/rxvt-unicode.html) *(urxvt)* is a [terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) forked from [rxvt](https://en.wikipedia.org/wiki/Rxvt), customizable with source-code [patches](Rxvt-unicode.md#installation), [#X resources](Rxvt-unicode.md#x-resources) and [#Perl extensions](Rxvt-unicode.md#perl-extensions).

## Installation

[Install](Help/Reading.md#installation-of-packages) one of the following:

- [rxvt-unicode](https://archlinux.org/packages/?name=rxvt-unicode),
- [rxvt-unicode-truecolor-wide-glyphs](https://aur.archlinux.org/packages/rxvt-unicode-truecolor-wide-glyphs/) (AUR) — improved font rendering, enhanced [glyph](https://en.wikipedia.org/wiki/Glyph) support, applied [True color](Color_output_in_console.md#true-color-support) support,

or search [Arch User Repository](https://wiki.archlinux.org/title/Arch_User_Repository) for opinionated [builds](https://aur.archlinux.org/packages?SeB=n&K=rxvt-unicode) with different patches and configuration options applied.

**Patches**

| File name | Description |
|---|---|
| `7-bit-queries.patch` | multiple-char sequence for 7-bit queries — is needed for correct work of color [Operating system command](https://en.wikipedia.org/wiki/C0_and_C1_control_codes#C1_controls) (OSC) sequences; merged upstream |
| `24-bit-color.patch` | True Color support |
| `256color.patch` | 256 *~/.Xresources* colors |
| `background-opacity.patch` | fixed opacity (*pixbuf-*related) |
| `clear.patch` | *Control-L* keeps all lines from the screen in the scrollback buffer (VTE-like behavior) |
| `enable-wide-glyphs.patch` | enhancing glyph support, required by `improve-font-rendering.patch` |
| `font-width-fix.patch` | decreasing space between symbols, incompatible with (replaced by) `improve-font-rendering.patch` |
| `improve-font-rendering.patch` | font rendering improvements |
| `line-spacing-fix.patch` | vertical spacing improvement, incompatible with (replaced by) `improve-font-rendering.patch` |
| `lines-rewrap.patch` | solves the [#Wrong shell prompt placement after upgrading to 9.31](Rxvt-unicode.md#wrong-shell-prompt-placement-after-upgrading-to-931) problem |
| `matcher-vi-bindings.patch` | add *vi-*style *(hjkl)* keys to *matcher* extension to mimic deprecated *ulr-select* behavior |
| `noinc.diff` | no increment resizing—is needed for better [Openbox](Openbox.md) user experience |
| [osc-110-112-reset.patch](https://patch-diff.githubusercontent.com/raw/exg/rxvt-unicode/pull/6.patch) | [xterm](Xterm.md) OSC [110](https://invisible-island.net/xterm/ctlseqs/ctlseqs.html#h4-Operating-System-Commands:OSC-Ps;Pt-ST:Ps-=-1-1-0.1073)—reset VT100 text foreground color, [111](https://invisible-island.net/xterm/ctlseqs/ctlseqs.html#h4-Operating-System-Commands:OSC-Ps;Pt-ST:Ps-=-1-1-1.1074)—reset VT100 text background color, [112](https://invisible-island.net/xterm/ctlseqs/ctlseqs.html#h4-Operating-System-Commands:OSC-Ps;Pt-ST:Ps-=-1-1-2.1075)—reset text cursor color; see also [#Non-permanent](Rxvt-unicode.md#non-permanent) |
| `popup-menu-hang.diff` | fixing *popup* Perl extension hanging |
| `rxvt-unicode-sixel.patch` | [Digital Equipment Corporation](https://en.wikipedia.org/wiki/Digital_Equipment_Corporation) (DEC) [Sixel](https://en.wikipedia.org/wiki/Sixel) support for expressing character bitmap image via DEC *Device Control String* (DCS) `P` *Sixel* `q` escape sequence—`ESC` `Pq` `…` `ESC\` |
| `rxvt-unicode-truecolor.patch` | the same as `24-bit-color.patch` |
| `secondaryWheel.patch` | scrolling in the secondary screen with the mouse wheel |
| `starttop.patch` | commenting out line 397 of `screen.C` — one of the approaches to the [#Wrong shell prompt placement after upgrading to 9.31](Rxvt-unicode.md#wrong-shell-prompt-placement-after-upgrading-to-931) problem |

**3rd party Perl extensions**

| File name,<br>link | Package | Description |
|---|---|---|
| [keyboard-select](https://github.com/xyb3rt/urxvt-perls/) | [urxvt-perls](https://archlinux.org/packages/?name=urxvt-perls) | use keyboard shortcuts to select and copy text |
| [resize-font](https://github.com/simmel/urxvt-resize-font/) | [urxvt-resize-font-git](https://aur.archlinux.org/packages/urxvt-resize-font-git/) (AUR) | use keyboard shortcuts to adjust the font size; fractional intervals—such as `0.5`—also supported |

## Configuration

### X resources

Rxvt-unicode is controlled by command-line arguments or [X resources](X_resources.md). Command-line arguments override, and take precedence over resource settings.

The first component of a resource is either the *class*—`URxvt`—or an *application (instance) name*. Application name can be specified with [urxvt(1) § name](https://man.archlinux.org/man/urxvt.1#name) command-line option and is set to `urxvt`—a binary [basename(1)](https://man.archlinux.org/man/basename.1)—by default. For a given instance, resources defined with an application name override, and take precedence over defined with the class name ones.

> **Tip:** Rxvt-unicode resource naming scheme [does not](https://unix.stackexchange.com/questions/388582/xresources-xdefaults-period-or-asterisk/388610#388610) heavily utilize nested components as *xterm* [does](https://unix.stackexchange.com/questions/216723/xterm-or-xterm-in-configuration-file/216865#216865). Valid sample of *loose binding* (asterisk, `*`) usage is provided in the [urxvt(7) § Terminal Configuration](https://man.archlinux.org/man/urxvt.7#Terminal_Configuration) section.

See [urxvt(1)](https://man.archlinux.org/man/urxvt.1) and [urxvt(7)](https://man.archlinux.org/man/urxvt.7) for available settings, X resources and values. Also `urxvt --help` prints all available resources to the *standard error.* Each resource can be used as a long command-line option.

Use [xrdb(1)](https://man.archlinux.org/man/xrdb.1)—provided by the [xorg-xrdb](https://archlinux.org/packages/?name=xorg-xrdb) package—to apply the configuration: `xrdb ~/.Xresources`.

> **Tip:** Depending on your environment, you might have to use `-merge` option.

> **Note:** The new configuration is applied to only new instances, not the existing ones.

### Fonts

Rxvt-unicode [does not utilize](Font_configuration.md#applications-without-fontconfig-support) [fontconfig library](https://www.freedesktop.org/wiki/Software/fontconfig/) for font substitution when a font or individual character is not present. I.e. you **must** provide all font names in the corresponding *resources*—set the *fontsets*—for all [glyphs](https://en.wikipedia.org/wiki/Glyph) you are interested in.

> **Note:**
> - Ability to use non-monospaced fonts—such as Nerd Font vs. Nerd Font *Mono*—hardly depends on your environment (see [#Spacing](Rxvt-unicode.md#spacing)) and the font itself.
> - If a glyph cannot be displayed or cannot be found it is substituted with an empty square.

Rxvt-unicode supports both [X FreeType](https://en.wikipedia.org/wiki/Xft) (Xft) and [X Logical Font Description](X_Logical_Font_Description.md) (XLFD); [urclock(1)](https://man.archlinux.org/man/urclock.1) supports XLFD [only](http://cvs.schmorp.de/rxvt-unicode/src/rclock.C?revision=1.13&view=markup#l596).

#### Permanent

`~/.Xresources`
```
URxvt.font:           xft:Input Mono:size=13:style=Regular,\
                      xft:Font Awesome 6 Free:style=Solid
URxvt.boldFont:       xft:Input Mono:size=13:style=Medium
URxvt.italicFont:     xft:Input Mono:size=13:style=Italic
URxvt.boldItalicFont: xft:Input Mono:size=13:style=Medium Italic
```

> **Note:** If there is a hyphen (`-`) in an Xft font name, it must be escaped with backslash (`\`) twice. It is different from the usage of `urxvt -fn` option and the result that *fc-list* returns, where backslash present only once.

#### Non-permanent

You can change the fonts of the current instance with [Operating System Command](https://en.wikipedia.org/wiki/ANSI_escape_code#Operating_System_Command_sequences) (OSC) sequences. Use *numeric (Ps)* parameters *710–713* followed by corresponding *text (Pt)* parameter, such as:

```
$ printf '\x1b\x5d710;%s\x1b\x5c' "xft:Terminus:pixelsize=22"
$ printf      '\e]711;%s\a'       "xft:Terminus:pixelsize=22:bold"
```

See also:

- [urxvt(1) § CHANGING FONTS](https://man.archlinux.org/man/urxvt.1#CHANGING_FONTS)
- [urxvt(7) § XTerm Operating System Commands](https://man.archlinux.org/man/urxvt.7#XTerm_Operating_System_Commands)
  > **Note:** Despite the manual page section name, some of OSC sequences presented in that section are [not recognized](https://invisible-island.net/xterm/ctlseqs/ctlseqs-contents.html#:~:text=Operating%20System%20Commands) by [xterm](Xterm.md).

To change font size of the current instance with keyboard shortcuts use `resize-font` Perl extension.

#### Spacing

You may need to tweak the horizontal distance between characters with `letterSpace` and/or the vertical distance between rows with [urxvt(1) § lineSpace:](https://man.archlinux.org/man/urxvt.1#lineSpace:). These needs depend on:

- using rendering improvement patches, like *enable-wide-glyphs.patch, improve-font-rendering.patch, font-width-fix.patch* or *line-spacing-fix.patch,*
- using languages with glyphs that are too different from English letters, like Arabian, Chinese, Hebrew, Japanese or Korean,
- your font and its size.

### Scrollback buffer

> **Tip:** The mouse wheel scrolls *five lines* by default, and *one line* while *Shift* is pressed. If you want to change these numbers — you have to edit the [source code](http://cvs.schmorp.de/rxvt-unicode/src/command.C?revision=1.604&view=markup#l2205).

#### Behavior on receiving new output

By default, when shell output appears, the scrollback view will automatically jump to the bottom of the buffer to display new output.

If you want to see previous output (e.g., compiler messages) while [*pseudo-TTY*](Linux_console.md#implementation) is still receiving new lines, and jump to the bottom of the scrollback buffer on key press, use the following options:

```
URxvt.scrollTtyOutput:   False
URxvt.scrollWithBuffer:  True
URxvt.scrollTtyKeypress: True
```

#### Secondary screen

When you scroll a pager in a *secondary screen* (e.g. using [less(1)](https://man.archlinux.org/man/less.1) without the `-X/--no-init` option), it may be a good idea to disable secondary screen scroll to be able to scroll in the pager *itself,* instead of the terminal's buffer.

This is default and unchangeable behavior in [Konsole](Konsole.md) and [*VTE-based*](List_of_applications/Utilities/terminal.md#vte-based) terminal emulators. To achieve the same behavior in *urxvt*, use the following:

```
URxvt.secondaryScroll: False
```

The above configuration works as expected, except when scrolling with a mouse wheel. When you scroll a pager in the *secondary screen* with the mouse wheel, and there has been something in the scrollback buffer — the *scrollback buffer* will be scrolled by the mouse wheel, instead of the pager *itself.*

To solve this issue, it is necessary to introduce [a new option](https://bbs.archlinux.org/viewtopic.php?id=132150) into *urxvt.* Use packages like [rxvt-unicode-better-wheel-scrolling-unicode3](https://aur.archlinux.org/packages/rxvt-unicode-better-wheel-scrolling-unicode3/) (AUR) or [rxvt-unicode-fontspacing-noinc-vteclear-secondarywheel](https://aur.archlinux.org/packages/rxvt-unicode-fontspacing-noinc-vteclear-secondarywheel/) (AUR) , or apply `secondaryWheel.patch`. After installing, set the following:

```
URxvt.secondaryWheel: True
```

> **Note:** Avoid using this option with the [urxvt-vtwheel](https://aur.archlinux.org/packages/urxvt-vtwheel/) (AUR) perl extension, as it will conflict.

#### Clearance

*Reset to Initial State (RIS)* `ESC 06/03` [*control function*](https://ecma-international.org/wp-content/uploads/ECMA-48_5th_edition_june_1991.pdf) empties the screen *and* the scrollback buffer. You can bind it to your desired keys like so:

```
URxvt.keysym.Meta-Control-l: command:\033c
```

#### Keeping the screen content on screen clearance

In *urxvt* pressing *Control-L* empties the screen, and the screen content is thrown away — you cannot see it in the scrollback buffer later. This behavior might seems controversial for users with *Konsole* or *VTE-based* terminal emulators experience, where *Control-L* keeps the screen content in the scrollback buffer.

To achieve such VTE-like behavior in *urxvt* you can use appropriate package like [rxvt-unicode-better-wheel-scrolling-unicode3](https://aur.archlinux.org/packages/rxvt-unicode-better-wheel-scrolling-unicode3/) (AUR) or [rxvt-unicode-fontspacing-noinc-vteclear-secondarywheel](https://aur.archlinux.org/packages/rxvt-unicode-fontspacing-noinc-vteclear-secondarywheel/) (AUR), or apply `clear.patch` in your preferred build.

#### Scrollbar

Scrollbar look and feel is controlled by a dozen of resources. Look at the manual around [urxvt(1) § scrollstyle:](https://man.archlinux.org/man/urxvt.1#scrollstyle:) and [urxvt(1) § scrollColor:](https://man.archlinux.org/man/urxvt.1#scrollColor:) resources, and see [urxvt(1) § THE SCROLLBAR](https://man.archlinux.org/man/urxvt.1#THE_SCROLLBAR) section.

You can also change visibility of scrollbar on the fly for the current instance with *DEC Private Modes* [urxvt(7) § Escape Sequences](https://man.archlinux.org/man/urxvt.7#Escape_Sequences) (`Pm = 30`). For example, you can bind scrollbar visibility toggling to a keyboard shortcut:

```
URxvt.keysym.Meta-Control-s: command:\033[?30t
```

#### Saving to a file

*Ctrl-Print* or *Shift-Print* saves the *scrollback buffer* content to a file with a setting like so:

```
URxvt.print-pipe: cat > ~/Downloads/URxvt_$(date '+%Y-%m-%d_%H:%M:%S').txt
```

- *Print* is usually the *Print Screen* key.
- *Print* alone saves the screen without the scrollback buffer.

### Clipboard

Rxvt-unicode [clipboard](Clipboard.md) behavior might seem controversy for people without *xterm* background. See [urxvt(1) § THE SELECTION: SELECTING AND PASTING TEXT](https://man.archlinux.org/man/urxvt.1#THE_SELECTION:_SELECTING_AND_PASTING_TEXT) for details.

You can use [urxvt-eval(1)](https://man.archlinux.org/man/urxvt-eval.1) with key bindings to setup copying to and pasting from *CLIPBOARD*:

```
URxvt.keysym.Control-Insert:    eval:selection_to_clipboard
URxvt.keysym.Shift-Insert:      eval:paste_clipboard
```

[urxvt-selection-to-clipboard(1)](https://man.archlinux.org/man/urxvt-selection-to-clipboard.1) can be used to synchronize *CLIPBOARD* with *PRIMARY selection*.

The [urxvt-confirm-paste(1)](https://man.archlinux.org/man/urxvt-confirm-paste.1) extension displays a confirmation dialog when a paste containing control characters (like newlines) is detected. It is part of the `default` set and is loaded automatically, see [urxvt(1) § perl-ext-common](https://man.archlinux.org/man/urxvt.1#perl-ext-common) and [#Disabling Perl extensions](Rxvt-unicode.md#disabling-perl-extensions) for more info.

## Perl extensions

We can enable [Perl](Perl.md) extensions by including the following line:

```
URxvt.perl-ext-common: extension_name_1,extension_name_2,...
```

> **Note:** There **should not** be any spacing between extension names.

See also:

- [urxvt(1) § perl-ext-common](https://man.archlinux.org/man/urxvt.1#perl-ext-common) — the resource description
- [urxvt-extensions(1)](https://man.archlinux.org/man/urxvt-extensions.1) — list of available (prepackaged) extensions, do not confuse with `default` extension set
- `$ man 1 urxvt-extension_name` — manual pages for specific prepackaged extensions
- [urxvtperl(3)](https://man.archlinux.org/man/urxvtperl.3) — embedded Perl interpreter manual

### Clickable URLs

You can make URLs in the terminal clickable using the matcher extension. For example, to open links in the default web browser with the left mouse button, add the following to `.Xresources`:

```
URxvt.perl-ext-common: default,matcher
URxvt.url-launcher: /usr/bin/xdg-open
URxvt.matcher.button: 1
```

Since rxvt-unicode 9.14, it is also possible to use matcher to open and list recent (currently limited to 10) URLs via keyboard:

> **This article or section is out of date.** **Reason:** `perl:STRING *DEPRECATED*`, see [urxvt(1) § perl:STRING](https://man.archlinux.org/man/urxvt.1#perl:STRING). (Discuss in [Talk:Rxvt-unicode](https://wiki.archlinux.org/title/Talk:Rxvt-unicode))

```
URxvt.keysym.C-Delete: perl:matcher:last
URxvt.keysym.M-Delete: perl:matcher:list
```

Matching links can be colored with a chosen foreground or background color (see [urxvt(1) § COLOURS AND GRAPHICS](https://man.archlinux.org/man/urxvt.1#COLOURS_AND_GRAPHICS)), for example blue:

```
URxvt.matcher.rend.0: Uline Bold fg4
```

Alternatively, use `colorUL` for a #RRGGBB color. This will however color all underlined text, instead of only link matches:

```
URxvt.colorUL: #4682B4
```

### Simple tabs

To add tabs to *urxvt*, add the following to your `~/.Xresources`:

```
URxvt.perl-ext-common: ...,tabbed,...
```

To control tabs use:

| Key | Description |
|---|---|
| `Shift+Down` | New tab |
| `Shift+Left` | Go to left tab |
| `Shift+Right` | Go to right tab |
| `Ctrl+Left` | Move tab to the left |
| `Ctrl+Right` | Move tab to the right |
| `Ctrl+d` | Close tab |

You can change the colors of tabs with the following:

```
URxvt.tabbed.tabbar-fg: 2
URxvt.tabbed.tabbar-bg: 0
URxvt.tabbed.tab-fg: 3
URxvt.tabbed.tab-bg: 0
```

In order to make the tabbar transparent set its value to -1

```
URxvt.tabbed.tabbar-bg: -1
```

If you need to rename the tab, you would probably want to install [urxvt-tabbedex](https://aur.archlinux.org/packages/urxvt-tabbedex/) (AUR) instead.

### Fullscreen

You can install the [AUR](https://wiki.archlinux.org/title/Arch_User_Repository) package [urxvt-fullscreen](https://aur.archlinux.org/packages/urxvt-fullscreen/) (AUR), and then set a key binding to put *urxvt* fullscreen.

> **This article or section is out of date.** **Reason:** `perl:STRING *DEPRECATED*`, see [urxvt(1) § perl:STRING](https://man.archlinux.org/man/urxvt.1#perl:STRING). (Discuss in [Talk:Rxvt-unicode](https://wiki.archlinux.org/title/Talk:Rxvt-unicode))

```
URxvt.perl-ext-common:  ...,fullscreen,...
URxvt.keysym.F11:       perl:fullscreen:switch
```

### Disabling Perl extensions

If you do not use the Perl extension features, you can improve the security and speed by disabling Perl extensions completely:

```
URxvt.perl-ext-common:
```

To selectively disable an extension, you need to prepend a hyphen before the extension name:

```
Urxvt.perl-ext-common: default,-extension
```

Alternatively, you can explicitly list every extension you need, effectively disabling all others:

```
URxvt.perl-ext-common: eval,searchable-scrollback,resize-font
```

## Troubleshooting

### Wrong shell prompt placement after upgrading to 9.31

Some window managers may have the problem that your prompt appears somewhere in the middle of the window. It may happens on start and/or on window resize. The root cause is update in *lines-rewrap* algorithm.

To solve the problem you should apply [lines-rewrap.patch](https://aur.archlinux.org/cgit/aur.git/tree/lines-rewrap.patch?h=rxvt-unicode-truecolor-wide-glyphs).

You can also play with *geometry*, but result is environment– and workflow–dependent, there is no "one size fits all" solution:

- Set the real geometry: `URxvt.geometry: 174x47`.
- Set unrealistic geometry: `URxvt.geometry: 400x400`.
- Set rows to ***-1***: `URxvt.geometry: 80x-1`.
  This may lead to inability to use some command line options, for example `urxvt --borderColor black -e mc` sometimes opens the terminal for a fraction of second with shell prompt placed *in the middle of the first row* instead of running [Midnight Commander](Midnight_Commander.md).

Ultimate solution is reverting changes in the source code:

- Comment out [one line](https://aur.archlinux.org/packages/rxvt-unicode-truecolor-wide-glyphs?O=10#comment-932862) in `screen.C` (also see `starttop.patch`).
- Fully revert algorithm changes: [FS#77062#comment216001](https://bugs.archlinux.org/task/77062#comment216001).

### Remote hosts

If you are logging into a remote host, you may encounter problems when running text-mode programs under rxvt-unicode. This can be fixed by installing [rxvt-unicode-terminfo](https://archlinux.org/packages/?name=rxvt-unicode-terminfo) on the remote host or by copying `/usr/share/terminfo/r/rxvt-unicode` from your local machine to your host at `~/.terminfo/r/rxvt-unicode`; same for `rxvt-unicode-256color`.

Some remote systems do not change title automatically unless you specify `TERM=xterm`. To fix the issue add this line to `.bashrc` on the remote machine:

```
PROMPT_COMMAND='echo -ne "\033]0;${USER}@${HOSTNAME}:${PWD}\007"'
```

Another fix you can try is to put following in your `.Xresources`:

```
URxvt.termName: rxvt
```

This is useful when connecting into remote hosts without admin privileges to install *terminfo* definition for rxvt-unicode.

### Using rxvt-unicode as gmrun terminal

Unlike some other terminals, *urxvt* expects the arguments to `-e` to be given separately, rather than grouped together with quotes. This causes trouble with *gmrun*, which assumes the opposite behavior. This can be worked around by putting an `eval` in front of *gmrun'*s `Terminal` variable in `.gmrunrc`:

```
Terminal = eval urxvt
TermExec = ${Terminal} -e
```

*gmrun* uses `/bin/sh` to execute commands, so the `eval` is understood here. The `eval` has the side-effect of "breaking up" the argument to `-e` in the same way that `$@` does in [Bash](Bash.md), making the command intelligible to *urxvt*.

### Key combinations do not work

See [Get Alt key to work in terminal](https://vim.wikia.com/wiki/Get_Alt_key_to_work_in_terminal?useskin=monobook).

### Very long lines cause slowdown

The `matcher` plugin may be the culprit here. It must match a regex against a line every time the line updates, and if you have a large `saveLines` value this can exacerbate the problem by allowing a very large maximum line length.

There are some simple workarounds:

- Reduce `saveLines`
- Disable the `matcher` plugin

If neither of those are palatable options, you can compromise by disabling URL matching past a certain cutoff point:

1. Copy `/usr/lib/urxvt/perl/matcher` to `~/.urxvt/ext/` (creating the directory if necessary)
2. Edit `~/.urxvt/ext/matcher`, and find the `my ($self, $row) = @_;` line in the `on_line_update` sub. It should be line 270.
3. After that line, insert the line `return () if $row < -100;`. This disables URL matching on any line that starts more than 100 rows behind the top of the terminal.

### No bold text in Midnight Commander

If started under rxvt-unicode with the default `TERM` setting, text that is usually bold in many other terminals will not appear so. The root of the issue is because *xterm* couples bright text color with the bold attribute—thus, bright colors will always appear as bold in *xterm*.

> **Note:** Rxvt-unicode does not have this limitation, which [S-Lang](https://en.wikipedia.org/wiki/S-Lang)—the library Midnight Commander uses for text display by default—honors. Because S-Lang can decouple the bold attribute from bright colors on rxvt-unicode, Midnight Commander would need to explicitly specify the bold attribute as appropriate, [which it does not](https://bugzilla.redhat.com/show_bug.cgi?id=474108#c3).

The solution is to configure Midnight Commander to explicitly use bold colors as desired, e.g. by editing the default skin as follows:

```
$ mkdir ~/.local/share/mc/skins
$ cp /usr/share/mc/skins/default.ini ~/.local/share/mc/skins/
$ sed -i -E 's/^(.* = (gray|brightred|brightgreen|yellow|brightblue|brightmagenta|brightcyan|white);.*)$/\0;bold/' ~/.local/share/mc/skins/default.ini
```

The above will create a copy of the *default* skin, but with all bright colors having an explicit bold attribute added.

## See also

- [Rxvt Unicode](https://www.youtube.com/playlist?list=PL5ze0DjYv5DYf93rdfDWBRKdwps_-oKnI) — video tutorial by Alex Booker
- [Browsable CVS](http://cvs.schmorp.de/rxvt-unicode/) — the source code
- [rxvt-unicode](https://github.com/mrdotx/dotfiles/blob/master/.config/X11/Xresources.d/rxvt-unicode) — `enable-wide-glyphs.patch` [developer](https://aur.archlinux.org/account/mrdotx)'s [dotfile](Dotfiles.md)
