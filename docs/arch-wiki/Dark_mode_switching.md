---
title: "Dark mode switching"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Dark_mode_switching"
license: "GFDL-1.3-or-later"
categories: ["Eye candy", "Accessibility"]
revision: 886857
updated: "2026-10-04"
---

# Dark mode switching

Switching between light and dark modes/themes is nice to have. It allows you to switch to dark mode on sunset or toggle modes with a keyboard shortcut.

The switch between themes can apply to currently running programs, probably requiring a daemon, or only to newly launched ones. This article focuses on switching at runtime, so toggling during use affects currently running programs.

Switching between light and dark mode requires support from applications or application toolkits like [GTK](GTK.md) and [Qt](Qt.md).

If you don't need live theme switching, to quickly set a dark theme system-wide [Install](Help/Reading.md#installation-of-packages) [gnome-themes-extra](https://archlinux.org/packages/?name=gnome-themes-extra), [gnome-themes-extra-gtk2](https://aur.archlinux.org/packages/gnome-themes-extra-gtk2/) (AUR), [adwaita-qt5-git](https://aur.archlinux.org/packages/adwaita-qt5-git/) (AUR) and [adwaita-qt6-git](https://aur.archlinux.org/packages/adwaita-qt6-git/) (AUR) and [Export](Environment_variables.md) `GTK_THEME=Adwaita:dark`, `GTK2_RC_FILES=/usr/share/themes/Adwaita-dark/gtk-2.0/gtkrc` and `QT_STYLE_OVERRIDE=Adwaita-Dark`.

## Tools

- **[darkman](https://gitlab.com/WhyNotHugo/darkman/)** — darkman is a tool that allows automating transitioning to dark mode at sundown, and back to light mode at sunrise. It allows placing drop-in scripts to be run automatically at those times. It also exposes an [XDG Desktop Portal](XDG_Desktop_Portal.md) backend with the current value.
  <https://gitlab.com/WhyNotHugo/darkman/> || [darkman](https://archlinux.org/packages/?name=darkman)

- **[Yin-Yang](https://github.com/oskarsh/Yin-Yang)** — Yin-Yang is a similar tool, which can be also run manually (not only on sunset/sunrise). Currently it supports Plasma, GNOME & Budgie DE, as well as few of the most used miscellaneous applications (Firefox, VSCode etc.). Running custom scripts is also supported.
  <https://github.com/oskarsh/Yin-Yang> || [yin-yang](https://aur.archlinux.org/packages/yin-yang/) (AUR)

- **[Blueblack](https://github.com/smitropoulos/blueblack)** — Blueblack is an alternative to darkman with no dependencies to geoclue. Provide your own location instead and get scripts ran on sunrise and sunset automatically.
  <https://github.com/smitropoulos/blueblack> || [blueblack](https://aur.archlinux.org/packages/blueblack/) (AUR)

## Toolkits

### GTK

To change the light/dark mode, you have to change the used theme.

Most themes do have a dark variant and those have by convention the suffix `-dark`. For example the default [GTK](GTK.md) theme `Adwaita` has the variant `Adwaita-dark`.

To permanently change to the dark variant, see [GTK#Dark theme variant](GTK.md#dark-theme-variant)

To switch themes instantly for running programs, either a daemon providing the [xsettings spec](https://www.freedesktop.org/wiki/Specifications/xsettings-spec/) or gsettings is required. For desktops running with [Xorg](Xorg.md), an xsettings daemon is needed. For desktops running with [Wayland](Wayland.md), gsettings is queried. To query gsettings configuration, GTK requires the `Settings` [XDG Desktop Portal](XDG_Desktop_Portal.md), provided by [xdg-desktop-portal-gtk](https://archlinux.org/packages/?name=xdg-desktop-portal-gtk), to be running.

#### xsettings daemon

xsettings is queried for [Xorg](Xorg.md) sessions.

The xsettings daemon from [Xfce](Xfce.md) is [xfsettingsd](https://docs.xfce.org/xfce/xfce4-settings/xfsettingsd), which is provided by the [xfce4-settings](https://archlinux.org/packages/?name=xfce4-settings) package.

To query current GTK theme:

```
$ xfconf-query -c xsettings -p /Net/ThemeName
```

To set GTK theme:

```
$ xfconf-query -c xsettings -p /Net/ThemeName -s "new-theme"
```

Changes to this entry are instant and affect all GTK applications.

#### gsettings

gsettings is queried for [Wayland](Wayland.md) sessions. For this to work, you need [xdg-desktop-portal-gtk](XDG_Desktop_Portal.md) running.

To query the current GTK theme:

```
$ gsettings get org.gnome.desktop.interface gtk-theme
```

To set the GTK theme:

```
$ gsettings set org.gnome.desktop.interface gtk-theme "new-theme"
```

Alternatively, if your theme does not apply the dark scheme to Gtk4 applications, you can request the dark variant of the default theme:

```
$ gsettings set org.gnome.desktop.interface color-scheme 'prefer-dark'
```

or light variant:

```
$ gsettings set org.gnome.desktop.interface color-scheme 'prefer-light'
```

Changes to this entry are instant and affect all GTK applications.

Note that not all GTK themes support both light and dark variants. Notably, if you are using KDE, the Breeze GTK theme does *not* support it. You can switch to Adwaita theme by running the command below.

##### KDE

If you are using KDE and want to switch dark and light modes on the fly (even at the cost of different themes for Qt and GTK apps), you can switch the GTK theme to one that supports both dark and light variant - like the default Adwaita theme. You can switch to the Adwaita theme by running:

```
$ gsettings set org.gnome.desktop.interface gtk-theme 'Adwaita'
```

and if you want to revert to KDE default theme, run:

```
$ gsettings set org.gnome.desktop.interface gtk-theme 'Breeze'
```

Doing this will allow you to switch theme even on already running apps using the color-scheme command above. It will also respect the KDE dark/light setting, that can be switched on in KDE Settings.

### Qt

[Qt](Qt.md) has theme support similar to GTK.

One method to theme Qt applications is [using GTK for styling](Uniform_look_for_Qt_and_GTK_applications.md#qgtkstyle). Changes to the GTK theme then affect Qt applications as well.

Another method is using a native Qt theme, e.g. [adwaita-qt5-git](https://aur.archlinux.org/packages/adwaita-qt5-git/) (AUR). To switch between themes, you can follow [Qt#Configuration of Qt 5/6 applications under environments other than KDE Plasma](Qt.md#configuration-of-qt-56-applications-under-environments-other-than-kde-plasma).

### XDG Desktop Portal

Various programs, even some made with [GTK](GTK.md) or [Qt](Qt.md), query [XDG Desktop Portal](XDG_Desktop_Portal.md) for the user's preferred color scheme. Refer to that page for details, and to documentation of your desktop portal(s) of preference for configuration.

To query the current color scheme:

```
$ dbus-send --print-reply --dest=org.freedesktop.portal.Desktop /org/freedesktop/portal/desktop org.freedesktop.portal.Settings.Read string:"org.freedesktop.appearance" string:"color-scheme"
```

```
method return time=1788435629.414109 sender=:1.14 -> destination=:1.82 serial=278 reply_serial=2
  variant       variant          uint32 1
```

The number at the end is the current value. Value 0 means "no preference", 1 means "prefer dark appearance", and 2 means "prefer light appearance". [\[1\]](https://flatpak.github.io/xdg-desktop-portal/docs/doc-org.freedesktop.portal.Settings.html)

## Applications

### Firefox

[Firefox](Firefox.md) automatically uses the current GTK theme mode and adapts the appearance of the browser accordingly. See [Firefox#Dark themes](Firefox/tips-and-tricks.md#dark-themes) for some more settings and caveats.

To change web content smartly, the [Dark Reader](https://addons.mozilla.org/firefox/addon/darkreader/) Add-On is recommended.

By setting `Automation` to `Use system color scheme`, Dark Reader activates automatically with dark GTK themes.

### Libreoffice

[LibreOffice](LibreOffice.md) automatically uses the current GTK theme mode. To manually set it, use:

```
Tools > Options > Preferences > View > Appearance > Mode: Dark.
```

### Thunderbird

[Thunderbird](Thunderbird.md) conforms with the current GTK Theme, but some changes are recommended.

See [Thunderbird#Theming tweaks](Thunderbird.md#theming-tweaks).

### Visual Studio Code

To change the theme in [Visual Studio Code](Visual_Studio_Code.md), [this script](https://github.com/sandygk/woof-configs/blob/master/bin/set_theme_vscode) may help.

It also supports [automatic theme switching based on the system theme](https://code.visualstudio.com/docs/configure/themes#_automatically-switch-based-on-os-color-scheme). Configure the `settings.json` file to include `"window.autoDetectColorScheme": true,`.

The following settings can also be customized to set which light and dark themes are used when switching. By default, they are set to `"Default Modern Light` and `Default Modern Dark`, respectively:

```
"workbench.preferredLightColorTheme": "Default Modern Light",
"workbench.preferredDarkColorTheme": "Default Modern Dark",
```

If `window.autoDetectColorScheme` is set to `true`, it will take precedence over the `workbench.colorTheme` setting.

### IntelliJ

The [Auto Dark Mode](https://plugins.jetbrains.com/plugin/14076-auto-dark-mode) plugin will automatically switch themes based on the current GTK theme once installed.

### Alacritty

[Alacritty](Alacritty.md) has support for multiple custom color schemes. The configuration syntax and published color schemes can be found [here](https://github.com/alacritty/alacritty/wiki/Color-schemes).

To quickly change theme, you should declare a pointer to each color scheme, for example `&black`. Then you can switch to a color scheme by simply setting `colors: *black`. This change to the configuration file is instant and affects all currently running instances. If not, you may have to set `live_config_reload: true`.

The borders and title bar are themed with GTK. To abide by the GTK theme, you should set the setting `gtk_theme_variant` to the default `None`.

### Ghostty

[Ghostty](https://ghostty.org/) has support for Light and Dark Themes

To use it, add a line to the [configuration file](https://ghostty.org/docs/config) specifying the themes for dark and light mode:

```
theme = dark:catppuccin-frappe,light:catppuccin-latte
```

[Link to docs](https://ghostty.org/docs/features/theme#separate-light-and-dark-themes)

### Obsidian

[Obsidian](https://obsidian.md/) [automatically adapts its theme to the system theme by default](https://help.obsidian.md/appearance).

This can be set in:

```
Settings > Appearance > Base color scheme > Adapt to system
```

### Kitty

[Kitty](Kitty.md) provides a wizard to setup light and dark mode themes. From their [documentation](https://sw.kovidgoyal.net/kitty/kittens/themes/#change-color-themes-automatically-when-the-os-switches-between-light-and-dark):

run `kitten themes` as normal and at the final screen select the option to save your chosen theme as either light, dark, or no-preference. Repeat until you have chosen a theme for each of the three modes. Then, once you restart kitty, it will automatically use your chosen themes depending on the OS color scheme.
