---
title: "Terminator"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Terminator"
license: "GFDL-1.3-or-later"
categories: ["Terminal emulators"]
revision: 847906
updated: "2025-10-02"
---

# Terminator

[Terminator](https://gnome-terminator.org) is a [terminal emulator](https://en.wikipedia.org/wiki/Terminal_emulator) which supports tabs and multiple resizable terminal panels in one window. It is based on [GNOME Terminal](https://en.wikipedia.org/wiki/GNOME_Terminal).

## Installation

[Install](Help/Reading.md#installation-of-packages) the [terminator](https://archlinux.org/packages/?name=terminator) package.

## Configuration

See [terminator_config(5)](https://man.archlinux.org/man/terminator_config.5) or right click Terminator then click *Preferences*.

User-specific configurations can be found in `~/.config/terminator/config`.

### GTK customization

Terminator supports tabs. If their size is considered too big, GTK styling can be used in `~/.config/gtk-3.0/gtk.css` on 'notebook tab' and 'notebook tab button' to achieve the desired height and/or width.

> **Note:** This affects all GTK applications.

## Key commands

`F11` Toggle fullscreen

`Ctrl+Shift+o` Split terminals h**o**rizontally

`Ctrl+Shift+e` Split terminals v**e**rtically

`Ctrl+Shift+w` Close current Panel

`Ctrl+Shift+t` Open new tab

`Alt+Up` Move to the terminal above the current one

`Alt+Down` Move to the terminal below the current one

`Alt+Left` Move to the terminal left of the current one

`Alt+Right` Move to the terminal right of the current one

## Managing profiles

It is possible to start terminator with a random profile every time. To avoid unexpected behavior, you should start with a clean `[profiles]` section. You can copy the one from [this file](https://pastebin.com/gGvYH6zD). It contains many well-known color schemes. Copy its contents to your `config` file, which is located in `~/.config/terminator/`. Then, `sed` your list of profiles to a destination of your choice.

```
$ sed -n -e '/background_color/{x;1!s/.*\[\[\(.*\)\]\]/\1/p;g;D;}' -e h $HOME/.config/terminator/config > $HOME/.config/terminator/profiles
```

When you add more profiles in the future and would like to have them included in the startup pool, you will have to reissue the command above. You can create an [alias](Bash.md#aliases).

You must now modify Terminator's desktop file so that it selects a random profile from this list at startup.

```
$ cp /usr/share/applications/terminator.desktop ~/.local/share/applications
```

Find the `Exec` line and comment it out with `#`. Add your own `Exec` line as follows.

`~/.local/share/applications/terminator.desktop`
```
# Exec=terminator
Exec=sh -c "terminator -p $( shuf -n 1 $HOME/.config/terminator/profiles )"
```

Save the file and restart your [desktop environment](Desktop_environment.md).

> **Tip:** Go to the terminator preferences and under the "keybindings" tab, take note of how to switch to the next profile. This way, if the profile Terminator has not started with your liking, you can quickly change it.

## See also

- [Terminator](https://gnome-terminator.org) - Official site
- <https://github.com/gnome-terminator/terminator> - GitHub
