---
title: "Bidirectional text"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Bidirectional_text"
license: "GFDL-1.3-or-later"
aliases: ["Bidi"]
categories: ["Input methods"]
revision: 857585
updated: "2025-12-20"
---

# Bidirectional text

From [Wikipedia:Bidirectional text](https://en.wikipedia.org/wiki/Bidirectional_text), is text that contains two text directionalities, right-to-left (RTL) and left-to-right (LTR).

## Concepts

- **Text direction**: while editing, setting text direction changes the interaction of the editor with the text. It affects text navigation, selection, and insertion.
- **Text alignment**: a stylized form of presenting text. E.g: English text can be aligned to the right despite being LTR language, but this does not change the direction of the text which is LTR.
- **Fake Bidi**

  a fake locale displaying completely reversed English sentences to mimic a RTL context. This helps who are not familiar with RTL language to visualize RTL issues. For example:
  ```
  This English sentence contains SDROW CIBARA EMOS and ends with English words.
  ```
- **Poor man's bidi mode**: automatic visual text order right-to-left input in normal terminal.
- **Logical navigation**: words are traversed as they are read.
- **Visual navigation**: words are traversed as they are displayed. [This GIF](https://imgur.com/a/lfQV88E) demonstrates the difference between the two.

Logical navigation is the correct way of navigation that programs should implement to fully support Bidi.

- **[Unicode support](https://en.wikipedia.org/wiki/Bidirectional_text#Unicode_bidi_support)**: In Unicode-supported text editors, text direction can be controlled by inserting special formatting characters in front of it: [Wikipedia:RLM](https://en.wikipedia.org/wiki/RLM) (U+200F), [Wikipedia:LRM](https://en.wikipedia.org/wiki/LRM) (U+200E), which is a workaround for text editors not supporting switching text direction.

- **[Bidirectional Algorithm](https://www.unicode.org/reports/tr9/)**: is the set of rules applied to display text in the correct order.

## Support

In order for a program to fully support Bidi text, it must have:

- **Text shaping (RTL shaping)**: correctly apply letter rendering and ligatures. See [Wikipedia:HarfBuzz](https://en.wikipedia.org/wiki/HarfBuzz) and [Wikipedia:Complex text layout](https://en.wikipedia.org/wiki/Complex_text_layout).
- **Unicode Bidirectional Algorithm (UBA)**: determine the directionality of text segments and apply the appropriate rendering rules.
- **Editing and input (Nav)**: the ability to force text direction and correct behavior of cursor movement, selection, deletion, and insertion (logical navigation).

Some implementations of UBA and letter-shaping:

- [fribidi](https://archlinux.org/packages/?name=fribidi) is an open source implementations of Bidi Algorithm.
- [python-bidi](https://aur.archlinux.org/packages/python-bidi/) (AUR) is a python library for related functions.
- [SheenBidi](https://github.com/Tehreer/SheenBidi): Improved Unicode Implementation in C.

### Browsers

| App | RTL | UBA | Nav | Notes |
|---|---|---|---|---|
| [chromium](Chromium.md) | Yes | [No](https://issues.chromium.org/u/3/issues/354513199) | [No](https://bugs.chromium.org/p/chromium/issues/detail?id=1357401) |  |
| [firefox](Firefox.md) | Yes | [No](https://bugzilla.mozilla.org/show_bug.cgi?id=1909120) | [No](https://bugzilla.mozilla.org/show_bug.cgi?id=1787660) |  |
| [qtwebbrowser](https://doc.qt.io/QtWebBrowser/) | Yes | Yes | [No](https://bugreports.qt.io/browse/QTWB-67) |  |
| [webkit](https://webkit.org/) | Yes | Yes | [No](https://bugs.webkit.org/show_bug.cgi?id=247334) |  |

### Editors

| App | RTL | UBA | Nav | Notes |
|---|---|---|---|---|
| [AbiWord](AbiWord.md) | [Yes](https://bugzilla.abisource.com/show_bug.cgi?id=11307) | No | No |  |
| [emacs](Emacs.md) | Yes | No | [No](https://www.mail-archive.com/emacs-bidi@gnu.org/msg00582.html) | With [extension](https://github.com/emacsmirror/bidi). See also: [emacs bidi editing](https://www.gnu.org/software/emacs/manual/html_node/emacs/Bidirectional-Editing.html). |
| [gedit](GNOME/Gedit.md) | Yes | Yes | [No](https://gitlab.gnome.org/GNOME/gedit/-/issues/468) | For Gedit \<= 2.1, workaround by [extension](https://github.com/behnam/gedit-bidiassist). |
| [ghostwriter](https://archlinux.org/packages/?name=ghostwriter) | Yes | Yes | [No](https://bugs.kde.org/show_bug.cgi?id=473812) | Qtwebbrowser-based |
| [kate](https://archlinux.org/packages/?name=kate) | Yes | Yes | [No](https://bugs.kde.org/show_bug.cgi?id=280645) |  |
| [LibreOffice](LibreOffice.md) | Yes | [No](https://bugs.documentfoundation.org/show_bug.cgi?id=162120) | Yes | See: [LibreOffice#Bidirectional support](LibreOffice.md#bidirectional-support) |
| [marktext](https://aur.archlinux.org/packages/marktext/) (AUR) | Yes | No | [No](https://github.com/marktext/marktext/issues/1919) | Blink-based |
| [neovim](Neovim.md) | No | [No](https://github.com/neovim/neovim/issues/553) | Yes | See [Vim#Bidirectional support](Vim.md#bidirectional-support) |
| [notepadqq](https://aur.archlinux.org/packages/notepadqq/) (AUR) | Yes | No | [No](https://github.com/notepadqq/notepadqq/issues/272) | Won't fix. |
| [texworks](https://archlinux.org/packages/?name=texworks) | Yes | Yes | [No](https://tug.org/pipermail/texworks/2009q1/000547.html) |  |
| [vim](Vim.md) | No | [No](https://github.com/vim/vim/issues/204) | Yes | see [Vim#Bidirectional support](Vim.md#bidirectional-support) |
| [featherpad](https://archlinux.org/packages/?name=featherpad) | Yes | Yes | [No](https://github.com/tsujan/FeatherPad/issues/780) |  |
| [Visual Studio Code](Visual_Studio_Code.md) | Yes | No | [No](https://github.com/microsoft/vscode/issues/11770) |  |
| [mousepad](https://archlinux.org/packages/?name=mousepad) | Yes | Yes | [No](https://gitlab.xfce.org/apps/mousepad/-/issues/290) |  |
| [pluma](https://archlinux.org/packages/?name=pluma) | Yes | Yes | [No](https://github.com/mate-desktop/pluma/issues/697) |  |
| [GTK](GTK.md) | Yes | Yes | [No](https://gitlab.gnome.org/GNOME/gtk/-/issues/173) |  |
| [xed](https://archlinux.org/packages/?name=xed) | Yes | Yes | [No](https://github.com/linuxmint/xed/issues/633) |  |

### Terminal

[VTE-based terminals](List_of_applications/Utilities/terminal.md#vte-based) support special escape sequences that changes Bidi behavior. For example, to enable UBA support for command output, use `echo '\e[?2501h'`. For reading more about Bidi escaping sequences see [\[1\]](https://terminal-wg.pages.freedesktop.org/bidi/recommendation/escape-sequences.html#other-output-modes).

| App | RTL | UBA | Nav | Notes |
|---|---|---|---|---|
| [alacritty](Alacritty.md) | No | [No](https://github.com/alacritty/alacritty/issues/663) | No | Tested with [alacritty](https://archlinux.org/packages/?name=alacritty) version 0.13.0-3, the 2024-01-03. Does not support RLO (U+202E). |
| [contour](https://archlinux.org/packages/?name=contour) | No | No | No | Tested with [contour](https://archlinux.org/packages/?name=contour) version 0.3.12, the 2024-01-03. Does not support RLO (U+202E). |
| [dvtm](https://archlinux.org/packages/?name=dvtm) | No | [No](https://github.com/martanne/dvtm/issues/99) | No |  |
| extraterm | No | No | No | Tested with [extraterm-bin](https://aur.archlinux.org/packages/extraterm-bin/) (AUR) version 0.74.0-1, the 2024-01-03. Does not support RLO (U+202E). |
| [kitty](Kitty.md) | Yes | [No](https://github.com/kovidgoyal/kitty/issues/2109) |  | Tested with [kitty](https://archlinux.org/packages/?name=kitty) version 0.31.0-1, the 2024-01-02. Does not support RLO (U+202E). |
| [konsole](Konsole.md) | Yes | [No](https://bugs.kde.org/show_bug.cgi?id=461303) |  | Tested with [konsole](https://archlinux.org/packages/?name=konsole) version 23.08.4-2, the 2024-01-02. |
| libvte | [Yes](https://gitlab.gnome.org/GNOME/vte/-/issues/53) | No |  | including [libvte-based](List_of_applications/Utilities/terminal.md#vte-based) like Gnome, sakura, xfce4, terminator... Minor issues: [1](https://bugs.launchpad.net/ubuntu/+source/gnome-terminal/+bug/2002290) |
| [mlterm](https://aur.archlinux.org/packages/mlterm/) (AUR) | Yes | [No](https://github.com/arakiken/mlterm/issues/54) |  | Tested with [mlterm](https://aur.archlinux.org/packages/mlterm/) (AUR) version 3.9.3-2, the 2024-01-03. |
| [neatvi-git](https://aur.archlinux.org/packages/neatvi-git/) (AUR) | [No](https://github.com/aligrudi/neatvi/issues/8) |  |  |  |
| pymux |  | [No](https://github.com/prompt-toolkit/pymux/issues/77) |  |  |
| [qterminal](https://archlinux.org/packages/?name=qterminal) | No | [No](https://github.com/lxqt/qterminal/issues/1006) |  | Tested with [qterminal](https://archlinux.org/packages/?name=qterminal) version 1.4.0-1, the 2024-01-02. Does not support RLO (U+202E). |
| [radare2](https://archlinux.org/packages/?name=radare2) |  | [No](https://github.com/radareorg/ideas/issues/19) |  |  |
| [Terminator](Terminator.md) | Yes | No |  | Tested with [terminator](https://archlinux.org/packages/?name=terminator) version 2.1.3-3, the 2024-01-02. |
| [tmux](Tmux.md) |  | [No](https://github.com/tmux/tmux/issues/1936) |  | Won't fix |
| [Urxvt](Rxvt-unicode.md) | No | No |  | Tested with [rxvt-unicode](https://archlinux.org/packages/?name=rxvt-unicode) version 9.31-4, the 2024-01-03. Does not support RLO (U+202E). |
| [wezterm](List_of_applications/Utilities/terminal.md#terminal-emulators) |  | [No](https://github.com/wez/wezterm/issues/784#issuecomment-1025346930) |  |  |
| [xst](https://aur.archlinux.org/packages/xst/) (AUR) |  | [No](https://github.com/gnotclub/xst/issues/55) |  |  |
| [less](Core_utilities.md#essentials) | – | [No](https://github.com/gwsw/less/issues/486) | – |  |

### Other

| App | RTL | UBA | Notes |
|---|---|---|---|
| electronjs |  | [No](https://github.com/electron/electron/issues/39662) |  |
| [groff](Groff.md) | No | [No](https://web.archive.org/web/20220831201034/https://lists.arabeyes.org/archives/doc/2005/December/msg00004.html) |  |
| [irssi](Irssi.md) |  | [No](https://github.com/irssi/irssi/issues/1133) |  |
| [latex](TeX_Live.md) | Yes | Yes | Using LuaTeX or XeLaTeX with polyglossia |
| [Pandoc](List_of_applications/Documents/document-converters.md) | Yes | [No](https://github.com/jgm/pandoc/issues/10014) |  |
| typst | Yes | [No](https://github.com/typst/typst/issues/5642) |  |
| [Wikipedia:HTML](https://en.wikipedia.org/wiki/HTML) | Yes | Yes |  |
| [wine](Wine.md) | Yes | [No](https://bugs.winehq.org/show_bug.cgi?id=609) |  |

## Troubleshooting

Verify [UTF-8 Encoding](Locale.md#troubleshooting) is properly configured first. Make sure you install the [fonts](Fonts.md) corresponding to your language: [Arabic](Localization/Arabic.md#fonts), [Persian](Fonts.md#persian), [Hebrew](Fonts.md#hebrew). For some terminals, ([bicon-git](https://aur.archlinux.org/packages/bicon-git/) (AUR)) is required to properly display RTL text.

## See also

### Internal links

- [Locale](Locale.md)
- [Localization](Localization.md)

### External links

- [freedesktop specification for Bidi support](https://www.freedesktop.org/wiki/Specifications/bidi-spec/): [terminal](https://terminal-wg.pages.freedesktop.org/bidi/).
- [Comprehensive guide of RTL styling in HTML](https://rtlstyling.com/posts/rtl-styling)
