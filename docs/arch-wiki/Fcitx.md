---
title: "Fcitx"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Fcitx"
license: "GFDL-1.3-or-later"
categories: ["Input methods"]
revision: 869571
updated: "2026-03-21"
---

# Fcitx

**Related articles**

- [Fcitx5](Fcitx5.md)
- [IBus](IBus.md)
- [SCIM](Smart_Common_Input_Method.md)
- [uim](Uim.md)

[Fcitx](https://en.wikipedia.org/wiki/Fcitx) is a lightweight [input method](Input_method.md) framework aimed at providing environment independent language support for Linux. It supports a lot of different languages and also provides many useful non-CJK features.

> **Warning:** Fcitx is now in maintenance mode. It is recommended to use [Fcitx5](Fcitx5.md) instead[\[1\]](https://fcitx-im.org/wiki/Upgrade_from_Fcitx_4).

## Installation

[Install](Help/Reading.md#installation-of-packages) the [fcitx](https://aur.archlinux.org/packages/fcitx/) (AUR) package.

### Input method engines

Fcitx provides built-in input methods for Chinese [Pinyin](https://en.wikipedia.org/wiki/Pinyin) and table-based input (for example [Wubi](https://en.wikipedia.org/wiki/Wubi_method)).

Depending on the language you wish to type, other input method engines are available:

#### Chinese

- [fcitx-baidupinyin](https://aur.archlinux.org/packages/fcitx-baidupinyin/) (AUR), fcitx wrapper for Baidu Pinyin IM engine.
- [fcitx-chewing](https://aur.archlinux.org/packages/fcitx-chewing/) (AUR) is a popular Zhuyin input engine for Traditional Chinese based on [libchewing](https://archlinux.org/packages/?name=libchewing).
- [fcitx-cloudpinyin](https://aur.archlinux.org/packages/fcitx-cloudpinyin/) (AUR) uses internet sources to provide input candidates. The selected cloud result will be added to local dictionary. It support all fcitx pinyin input method except [fcitx-rime](https://aur.archlinux.org/packages/fcitx-rime/) (AUR).
- [fcitx-googlepinyin](https://aur.archlinux.org/packages/fcitx-googlepinyin/) (AUR), Googlepinyin wrapper for fcitx.
- [fcitx-rime](https://aur.archlinux.org/packages/fcitx-rime/) (AUR), based on schemas from the [Rime IME](Rime.md) project.
- [fcitx-sogoupinyin](https://aur.archlinux.org/packages/fcitx-sogoupinyin/) (AUR), [Sogou input method](https://pinyin.sogou.com/linux/) supporting Jianpin, fuzzy sound, cloud input, English input, and mixed skin.
- [fcitx-sunpinyin](https://aur.archlinux.org/packages/fcitx-sunpinyin/) (AUR), based on [sunpinyin](https://archlinux.org/packages/?name=sunpinyin). It strikes a good balance between speed and accuracy.

#### Japanese

- [fcitx-anthy](https://aur.archlinux.org/packages/fcitx-anthy/) (AUR), a popular Japanese input engine. However, it is not actively developed anymore.
- [fcitx-mozc](https://aur.archlinux.org/packages/fcitx-mozc/) (AUR), based on [Mozc](Mozc.md), the Open Source Edition of Google Japanese Input.
- [fcitx-kkc](https://aur.archlinux.org/packages/fcitx-kkc/) (AUR), a Japanese Kana Kanji input engine, based on [libkkc](https://archlinux.org/packages/?name=libkkc).
- [fcitx-skk](https://aur.archlinux.org/packages/fcitx-skk/) (AUR), a Japanese Kana Kanji input engine, based on [libskk](https://archlinux.org/packages/?name=libskk).

#### Other languages

- [fcitx-hangul](https://aur.archlinux.org/packages/fcitx-hangul/) (AUR), for typing Korean hangul, based on [libhangul](https://archlinux.org/packages/?name=libhangul).
- [fcitx-m17n](https://aur.archlinux.org/packages/fcitx-m17n/) (AUR), for other languages provided by [M17n](https://www.nongnu.org/m17n/).
- [fcitx-sayura](https://aur.archlinux.org/packages/fcitx-sayura/) (AUR), for typing Sinhalese.
- [fcitx-unikey](https://aur.archlinux.org/packages/fcitx-unikey/) (AUR), for typing Vietnamese characters.

### Input method module

To obtain a better experience in Qt programs, install [fcitx-qt4](https://aur.archlinux.org/packages/fcitx-qt4/) (AUR), [fcitx-qt5](https://aur.archlinux.org/packages/fcitx-qt5/) (AUR) or [fcitx-qt6](https://aur.archlinux.org/packages/fcitx-qt6/) (AUR) input method modules as your need. Without these modules, the input method may work on most applications but you may experience input method hang up, preview window screen location error or no preview error.

Applications below do not use GTK/Qt input module:

- Applications use Tk, motif or xlib
- Emacs, Opera, OpenOffice, LibreOffice, Wine, Java, Xterm, urxvt, WPS

### Others

- [fcitx-ui-light](https://aur.archlinux.org/packages/fcitx-ui-light/) (AUR), light UI for fcitx.
- [fcitx-table-extra](https://aur.archlinux.org/packages/fcitx-table-extra/) (AUR) adds [Cangjie](https://en.wikipedia.org/wiki/Cangjie_input_method), [Zhengma](https://en.wikipedia.org/wiki/Zhengma_method), [Boshiamy](https://en.wikipedia.org/wiki/Boshiamy_method) support.
- [fcitx-table-other](https://aur.archlinux.org/packages/fcitx-table-other/) (AUR), tables for Latex, Emoji and others.
- [#GUI configuration tools](Fcitx.md#gui-configuration-tools)

Others packages (including git version) are also available in the [AUR](https://wiki.archlinux.org/title/Arch_User_Repository). All components of fcitx will requires fcitx to restart after install.

## Usage

> **Note:** You need to have [Chinese, Japanese, Korean or Vietnamese font](Fonts.md#chinese-japanese-korean-vietnamese) installed to be able to enter the corresponding characters.

### Desktop Environment Autostart

If you are using any XDG compatible desktop environment such as [KDE](KDE.md), [GNOME](GNOME.md), [Xfce](Xfce.md), [LXDE](LXDE.md), after you re-login, the autostart should work out of the box. If not, run the *fcitx* executable. To see if fcitx is working correctly, open an application and press `Ctrl+Space` (the default shortcut for switching the input method) to invoke fcitx and input some words.

If fcitx failed to start with your desktop automatically or if you want to change the parameters to start fcitx, configure [autostart](Autostarting.md#on-xorg-startup) or edit the `fcitx-autostart.desktop` file in your `~/.config/autostart/` directory (copy it from `/etc/xdg/autostart/` if it does not exist yet).

When other input methods with xim support are also running, fcitx may fail to start due to an xim error. Ensure that no other input methods are running before you start fcitx.

Also please set the following environment variables to prefer IM modules for GTK/Qt applications.

For [i3](I3.md) and [Sway](Sway.md) users, add `exec --no-startup-id fcitx -d` in your configuration file. [fcitx5](Fcitx5.md) users should add `exec --no-startup-id fcitx5 -d` instead.

### Set environment variables for IM modules

Set the following [environment variables](Environment_variables.md#graphical-environment) to register the input method modules.

```
GTK_IM_MODULE=fcitx
QT_IM_MODULE=fcitx
XMODIFIERS=@im=fcitx
```

Without these variables, applications may fallback to XIM protocol, except for Qt5 applications which do not have XIM support and require an IM module in place.

If *fcitx* process does not start automatically, you might need to add `fcitx &` in your `~/.xinitrc`. If `fcitx &` does not start, type `sleep 2` after it.

> **Note:**
> - Avoid `.bashrc` for this, see [GregsWiki:DotFiles](https://mywiki.wooledge.org/DotFiles).
> - If all Qt applications have problem with fcitx, run *qtconfig* (*qtconfig-qt4*), and go to the third tab, make sure *fcitx* is in the *Default Input Method* combo-box.

### XIM

Optionally, you can use the [X Input Method](https://en.wikipedia.org/wiki/X_Input_Method) (XIM) in your GTK and/or Qt programs without installing the above modules in which case you need to change the corresponding lines above as following:

```
GTK_IM_MODULE=xim
QT_IM_MODULE=xim
```

If you change it in `~/.xprofile` or `~/.xinitrc`, add `export`.

> **Warning:** Using XIM can sometimes cause problems including not being able to input, no cursor following, word selection window issue, application freeze on input method restart. For these XIM related problems, Fcitx cannot provide any fix or support. This is the same with any other input method framework, so please use the GTK and Qt input method modules instead of xim whenever possible

> **Note:**
> - Gtk2 uses `/usr/lib/gtk-2.0/2.10.0/immodules.cache` as immodule cache file since 2.24.20. If you have set `GTM_IM_MODULE_FILE` environment variable or do not use install script of official packages to update the cache, please change/clear the environment variable and use `/usr/bin/gtk-query-immodules-2.0 --update-cache` to update immodule cache.
> - Qt5 applications no longer support XIM protocol as Qt4 did, and rely on IM modules entirely for communicating with fcitx.

## Configuration

### GUI configuration tools

fcitx provides a [KDE](KDE.md) configuration module ([kcm-fcitx](https://aur.archlinux.org/packages/kcm-fcitx/) (AUR)) and a GTK3 configuration tool ([fcitx-configtool](https://aur.archlinux.org/packages/fcitx-configtool/) (AUR)).

Run *fcitx-config-gtk3* after [fcitx-configtool](https://aur.archlinux.org/packages/fcitx-configtool/) (AUR) is installed. Unset *Only Show Current Language* if you want to enable an input method for a different language.

Stop fcitx manually before changing configuration, or the change may be lost.

In order to enable spell checking, press `Ctrl+Alt+h` when fcitx is on an input method provided by fcitx-keyboard.

### Input methods configuration

You can add/remove input methods in the GUI tools. Note that the search is case sensitive.

The first set input method is the inactive state, while all the rest will be active states. You generally want the inactive state to be one of the *Keyboard* options (e.g. "Keyboard - English (US)"). These options just input based on the keyboard layout in the name.

Under *Global Config*, the *Trigger Input Method* shortcut will only switch between the inactive and last used active state. The *Scroll between Input Methods* will by default only scroll between different active states, but can also be set to include the inactive state in the advanced settings. Furthermore, the *Scroll between Input Methods* shortcut has to be pressed in order, e.g. `ALT_SHIFT` will only activate if `alt` is pressed before `shift`.

Configuration settings for IME's can be found by setting the keyboard to the desired IME and right-clicking the tray icon.

### Change default UI

Fcitx support kimpanel protocol to provide better desktop integration.

- Gnome-Shell: You can install kimpanel from extensions.gnome.org or [gnome-shell-extension-kimpanel-git](https://aur.archlinux.org/packages/gnome-shell-extension-kimpanel-git/) (AUR), which provides a similar user experience as ibus-gjs.

### Extend pinyin dictionary

Pinyin dictionary is located at `~/.config/fcitx/pinyin`. File `pybase.mb` is for single characters and file `pyphrase.mb` defines pinyin phrases. To extend them, put your file into `/usr/share/fcitx/pinyin` and restart fcitx.

### Skins

You can download skins and extract them to one of the following directories, you can create the directory if it does not exist:

- `/usr/share/fcitx/skin` for global settings
- `~/.config/fcitx/skin` for user settings

### Cloud Pinyin configuration

After installing the [fcitx-cloudpinyin](https://aur.archlinux.org/packages/fcitx-cloudpinyin/) (AUR) input method, restart fcitx. If you could not find it in configuration GUI, enable advanced settings. The cloud query result will be added to current input method dictionary automatically.

If your network prevents you from accessing Google, change Cloud Pinyin source to Baidu.

The query result from cloud will list as secondary candidate by default and it is configurable. If the result already exists, only one item is shown.

> **Note:** Set query result as first candidate is not recommend because the dictionary order will be changed if query returns an empty result

## Tips and tricks

### Shortcut keys

Some commonly used default shortcut keys:

- `Ctrl+Space` - activates the input method
- `Left Shift` - temporarily switches to English
- `Ctrl+Shift` - switch between input methods
- `-`/`=` - page forward/backward
- `Shift+Space` - Full-width, half-width switching

> **Note:** You can modify these shortcut keys in the global configuration of the configuration interface.

### Vim

If you often use Fcitx under Vim, you can install the [vim-fcitx](https://aur.archlinux.org/packages/vim-fcitx/) (AUR) plugin, or add the following code to `~/.vimrc`. When exiting insert mode, Fcitx is automatically closed, otherwise the reverse:

```
"##### auto fcitx  ###########
let g:input_toggle = 1
function! Fcitx2en()
   let s:input_status = system("fcitx-remote")
   if s:input_status == 2
      let g:input_toggle = 1
      let l:a = system("fcitx-remote -c")
   endif
endfunction

function! Fcitx2zh()
   let s:input_status = system("fcitx-remote")
   if s:input_status != 2 && g:input_toggle == 1
      let l:a = system("fcitx-remote -o")
      let g:input_toggle = 0
   endif
endfunction

set ttimeoutlen=150
"Exit insert mode
autocmd InsertLeave * call Fcitx2en()
"Enter insert mode
autocmd InsertEnter * call Fcitx2zh()
"##### auto fcitx end ######
```

> **Note:** Due to calling external programs, this will significantly slow down the mapping that will repeatedly enter and exit insert mode. It is recommended to rewrite the relevant mapping, and use Vim with Python support in conjunction with fcitx.vim to improve efficiency.

### Special symbols

Create `~/.config/fcitx/data/pySym.mb`, the content of the file is as follows:

```
 #The first line with "#" is a comment
 #Format: coding symbol
 #Code can only be lowercase letters, after pinyin analysis, the longest is 10 (such as py is 2, pinyin is also 2)
 #Mathematics symbols
 sxfh ＋
 sxfh －
 sxfh ＜
 sxfh ＝
 sxfh ＞
 sxfh ±
 sxfh ×
 sxfh ÷
 sxfh ∈
 sxfh ∏
 sxfh ∑
 sxfh ∕
 sxfh √
 sxfh ∝
```

Enter a code directly to match the corresponding special symbol.

> **Note:** The encoding can only be expressed with twenty-six lowercase letters; starting with v is invalid.

### Clipboard Access

You can use fcitx to input text in your clipboard (as well as a short clipboard history and primary selection). The default trigger key is `Ctrl-;`. You can change the trigger key as well as other options in the Clipboard addon configure page.

> **Note:** This is NOT a clipboard manager, it does not hold the selection or change its content as what a clipboard manager is supposed to do. It can only be used to input from the clipboard.

> **Warning:** Some clients do not support multi-line input, so you may see the multi-line clipboard content pasted as a single line using fcitx-clipboard. This is either a bug or feature of the program being used and it is not something fcitx is able to help with.

### fcitx-remote

*fcitx-remote* is a commandline tool that can be used to control the fcitx state. It is installed with the [fcitx](https://aur.archlinux.org/packages/fcitx/) (AUR) package.

One option worth elaborating upon here is `fcitx-remote -s imname`, which switches to the input method identified by `imname`. The correct `imname` for an in use input method can be found by executing *fcitx-diagnose*, and looking under the "## Input Methods:" section.

### Input special character

See [Fcitx5#Input special characters](Fcitx5.md#input-special-characters), this content also applies to Fcitx.

## Troubleshooting

### Disable or change *Extra key for trigger input method* \[sic\]

This setting is under the *Global Config* tab and defaults to *SHIFT Both*, meaning that pressing *either* shift key will immediately change input methods. Although it should only apply when a shift key is pressed individually, it tends to randomly interrupt typing capital letters, selecting text with the keyboard, etc. while using standard keyboard input.

In addition, this setting may revert to default without warning at any time. To ensure fcitx's configuration cannot be modified, you must make the file immutable: `chattr +i ~/.config/fcitx/config` (as the root user).

### Diagnose the problem

If you have problems using fcitx (eg. `Ctrl+Space` fails to work in all applications), then the first thing you should try is to diagnose using `fcitx-diagnose`. The output of `fcitx-diagnose` should contain the clue to most common problems. Providing the output of it will also help when you consult other people (eg. in IRC or forums).

### Emacs

If your `LC_CTYPE` is English, you may not be able to use input method in emacs due to an old emacs bug. You can set your `LC_CTYPE` to something else such as `zh_CN.UTF-8` before emacs starts to get rid of this problem.

Note that the corresponding [locale](Locale.md) should be [generated](Locale.md#generating-locales) on your your system.

The default fontset will use \`-\*-\*-\*-r-normal--14-\*-\*-\*-\*-\*-\*-\*' as basefont (in `src/xfns.c`), if you do not have one matched (like terminus or 75dpi things, you can look the output of \`xlsfonts'), XIM can not be activated. According to [FAQ](https://fcitx-im.org/wiki/FAQ#Emacs) and [Fonts](Fonts.md#bitmap), it is likely that [xorg-fonts-misc-otb](https://aur.archlinux.org/packages/xorg-fonts-misc-otb/) (AUR) is the one that should be installed since [xorg-fonts-misc](https://archlinux.org/packages/?name=xorg-fonts-misc) no longer provides the required fontset.

#### Emacs Daemon

If you are using [emacs daemon/client mode](Emacs.md#as-a-daemon), `LC_CTYPE` should be set when starting the daemon. For example, by running emacs daemon with `LC_CTYPE=zh_CN.UTF-8 emacs --daemon`.

If starting emacs daemon from [systemd](Systemd.md), [set](Systemd.md#editing-provided-units) `Environment="LC_CTYPE=zh_CN.UTF-8" "XMODIFIERS=@im=fcitx"` in the unit file.

(`XMODIFIERS` may need to be set explicitly here as systemd does not load `.xprofile`. Check the `initial-environment` variable in emacs to verify both variables are set correctly.)

### Ctrl+Space fail to work in GTK programs

This problem sometimes happens especially when the locale is set as English. Please make sure your `GTK_IM_MODULE` is set correctly.

See also [FAQ](https://fcitx-im.org/wiki/FAQ#When_use_Ctrl_.2B_Space.2C_Fcitx_cannot_be_triggered_on)

If you have set the `*_IM_MODULE` environment variables to fcitx but cannot activate fcitx, please check if you have installed the corresponding input method modules.

Some programs can only use xim, if you are using these programs, please make sure your `XMODIFIERS` is set properly and be aware of the problems you may have. These programs include all programs that are not using GTK or Qt (e.g. programs that use tk, motif, or xlib directly), emacs, opera, openoffice, libreoffice.

If you cannot enable fcitx in *gnome-terminal* under Gnome and the above way does not work, try:

```
$ gsettings set org.gnome.settings-daemon.plugins.xsettings overrides "{'Gtk/IMModule':<'fcitx'>}"
```

### Buildin Chinese Pinyin Default NOT ACTIVE

If your locale is `en_US.UTF-8`, fcitx did NOT enable the buildin Chinese Pinyin input method by default. There is only `fcitx-keyboard-us` input method enabled. You can get a notice by `fcitx-diagnose` command like this:

```
   ## Input Methods:
       1.  Found 1 enabled input methods:
               fcitx-keyboard-us
       2.  Default input methods:
           **You only have one input method enabled, please add a keyboard input method as the first one and your main input method as the second one.**
```

Then you should add `Pinyin` or `Shuangpin` input method to actived input methods by the GUI configure tool.

### fcitx and KDE

For some reasons, [KDE](KDE.md) does not handle keyboard layouts properly. For example, if you switch from US (English) to LT (Lithuanian), all numbers on the keyboard should produce Lithuanian letters, but they still produce numbers as the output. This can be fixed by these steps:

1. Turn off *fcitx* if it is running in the background.
2. Disable stuff related to KDE:
   1. At *System settings > Input devices > Layouts (tab)* make sure that *Configure layouts* is unchecked.
   2. At *System settings > Input devices > Advanced (tab)* make sure that *Configure keyboard options* is unchecked.
3. Start *fcitx* to start it. You can close the terminal - *fcitx* will still be running in the background.
4. Set up your needed layouts (right click on the system tray icon, then *Configure*).
5. Right click on the system tray icon, then *Exit*

At this point you should have working layouts, native KDE layouts switch icon should appear and you can switch them by mouse scroll or click on it.

### Input method switched to English unintentionally

For instance, in XMind, when the user presses `Enter` to create a node, input method is always switched to English, and has to be switched back to Chinese manually.

To fix this issue, open the fcitx GUI configuration tool (provided by [fcitx-configtool](https://aur.archlinux.org/packages/fcitx-configtool/) (AUR)), switch to tab *Global Config*, in dropdown menu *Share State Among Window*, select *PerProgram* or *All*.

### xmodmap settings being overwritten

fcitx controls keyboard layout, so your [xmodmap](Xmodmap.md) settings will be overwritten. Since 4.2.7, Fcitx will try to load `~/.Xmodmap` if it exists.

For more details on how you can save your xmodmap changes see [FAQ](https://fcitx-im.org/wiki/FAQ#xmodmap_settings_being_overwritten)

#### Fcitx and setxkbmap

If you are using *setxkbmap* for another language, then (as per above) fcitx can overwrite them and even prevent from switching to that language in certain applications (e.g. QuteBrowser).

If you would like to prevent that and manage your [xmodmap](Xmodmap.md) layouts independently from fcitx then follow these steps:

1. Open the fcitx GUI configuration tool (provided by [fcitx-configtool](https://aur.archlinux.org/packages/fcitx-configtool/) (AUR))
2. Switch to tab *Addon*
3. Select *Advanced*
4. Search for *xkb*#
5. Select *X Keyboards Integration*
6. Click *Configure*
7. Unselect *Allow to Override System XKB Settings*
8. Click *OK*

### Fcitx preedit box is too small with HiDPI

See [HiDPI#Fcitx](HiDPI.md#fcitx)

## See also

- [Fcitx GitLab](https://gitlab.com/fcitx/fcitx)
- [Fcitx Wiki](https://fcitx-im.org/)
