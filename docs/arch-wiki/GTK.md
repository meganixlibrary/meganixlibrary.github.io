---
title: "GTK"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/GTK"
license: "GFDL-1.3-or-later"
categories: ["Widget toolkits"]
revision: 888790
updated: "2026-10-26"
---

# GTK

**Related articles**

- [Qt](Qt.md)
- [Uniform look for Qt and GTK applications](Uniform_look_for_Qt_and_GTK_applications.md)

From the [GTK website](https://www.gtk.org/):

GTK, or the GIMP Toolkit, is a multi-platform toolkit for creating graphical user interfaces. Offering a complete set of widgets, GTK is suitable for projects ranging from small one-off tools to complete application suites.

GTK was initially made by the [GNU Project](GNU.md) for [GIMP](GIMP.md), but it is now a very popular toolkit with bindings for many languages. This article will explore the tools used to configure the GTK theme, style, icon, font and font size, and also detail manual configuration.

## Installation

> **Note:** gtk versions before 3 have reached end of life and are unmaintained.

Multiple versions of GTK are currently available. They can be [installed](Help/Reading.md#installation-of-packages) with the following packages:

- **GTK 4.x** is available with the [gtk4](https://archlinux.org/packages/?name=gtk4) package.
- **GTK 3.x** is available with the [gtk3](https://archlinux.org/packages/?name=gtk3) package.
- **GTK 2.x** is available with the [gtk2](https://aur.archlinux.org/packages/gtk2/) (AUR) package.
- **GTK 1.x** is available with the [gtk](https://aur.archlinux.org/packages/gtk/) (AUR) package.

## Themes

### GTK 3 and GTK 4

In GTK 3 and GTK 4, the default theme is Adwaita, but HighContrast and HighContrastInverse themes are also included.

To apply a specific theme, set the `gtk-theme` property in the `org.gnome.desktop.interface` namespace via a dconf editor:

```
$ gsettings set org.gnome.desktop.interface gtk-theme Adwaita
```

> **Note:** For libadwaita-based GTK 4 applications, the chosen GTK theme needs [special support](https://github.com/jnsh/arc-theme/issues/61#issuecomment-922380704) and you are required to force a GTK theme with the `GTK_THEME` [environment variable](Environment_variables.md), or use a patched version of libadwaita: [libadwaita-without-adwaita-git](https://aur.archlinux.org/packages/libadwaita-without-adwaita-git/) (AUR).

If you are not using a dconf property, you can use `GTK_THEME` to apply a GTK 3 and GTK 4 themes. For example to launch GNOME Calculator with the dark variant of Adwaita:

```
$ GTK_THEME=Adwaita:dark gnome-calculator
```

> **Tip:** To apply the GTK theme to a single application via its desktop shortcuts (or launchers) see [Desktop entries#Modify environment variables](Desktop_entries.md#modify-environment-variables).

> **Note:** If not using the according [XDG Desktop Portal](XDG_Desktop_Portal.md), you might have to set the [environment variable](Environment_variables.md) `ADW_DISABLE_PORTAL=1` for theme set via GSettings to be picked up. See <https://gitlab.gnome.org/GNOME/libadwaita/-/commit/e715fae6a509db006a805af816f9d163f81011ef>

### GTK 2

In GTK 2, the default theme is Raleigh, but Arch Linux has a custom configuration file at `/usr/share/gtk-2.0/gtkrc`, which sets the default theme to Adwaita. However, this requires [gnome-themes-extra-gtk2](https://aur.archlinux.org/packages/gnome-themes-extra-gtk2/) (AUR) package to be installed on the system to work correctly, otherwise GTK-2 applications will continue to appear in Raleigh theme.

To change the GTK 2 theme, use `GTK2_RC_FILES`. For example to launch [GIMP](GIMP.md) with the theme Raleigh:

```
$ GTK2_RC_FILES=/usr/share/themes/Raleigh/gtk-2.0/gtkrc gimp
```

> **Tip:** `gtkrc` can also be a custom file in your home directory created by any of the [#Configuration tools](GTK.md#configuration-tools). See [#Examples](GTK.md#examples).

More themes can be installed from the official repositories or the [AUR](https://wiki.archlinux.org/title/Arch_User_Repository). Manually extracted themes go in `~/.themes/` or `~/.local/share/themes/` directory.

### Themes supporting GTK 2 and GTK 3

- **Adapta** — An adaptive GTK theme based on Material Design Guidelines. Includes: Adapta, Adapta-Eta, Adapta-Nokto, Adapta-Nokto-Eta
  <https://github.com/tista500/Adapta> || [adapta-gtk-theme](https://archlinux.org/packages/?name=adapta-gtk-theme)

- **Arc** — A flat theme with a modern look and transparent elements. Includes: Arc, Arc-Dark, Arc-Darker
  <https://github.com/jnsh/arc-theme> || with transparency: [arc-gtk-theme](https://aur.archlinux.org/packages/arc-gtk-theme/) (AUR), without transparency: [arc-solid-gtk-theme](https://aur.archlinux.org/packages/arc-solid-gtk-theme/) (AUR)

- **Bluebird** — Blue Desktop Suite for Xfce.
  <https://github.com/shimmerproject/Bluebird> || [xfce-theme-bluebird](https://aur.archlinux.org/packages/xfce-theme-bluebird/) (AUR)

- **Breeze** — GTK version of KDE's default widget theme. Includes: Breeze, Breeze-Dark
  <https://invent.kde.org/plasma/breeze-gtk> || [breeze-gtk](https://archlinux.org/packages/?name=breeze-gtk)

- **Deepin** — Default theme for the Deepin desktop. Includes: deepin, deepin-dark
  <https://github.com/linuxdeepin/deepin-gtk-theme> || [deepin-gtk-theme](https://archlinux.org/packages/?name=deepin-gtk-theme)

- **GNOME Extra Themes** — Extra themes for the GNOME desktop. Includes: Adwaita, Adwaita-dark, HighContrast
  <https://gitlab.gnome.org/GNOME/gnome-themes-extra> || GTK3: [gnome-themes-extra](https://archlinux.org/packages/?name=gnome-themes-extra), GTK2: [gnome-themes-extra-gtk2](https://aur.archlinux.org/packages/gnome-themes-extra-gtk2/) (AUR)

- **Greybird** — A grey and blue Xfce theme, used by default in Xubuntu 12.04.
  <https://github.com/shimmerproject/Greybird> || [greybird-gtk-theme](https://aur.archlinux.org/packages/greybird-gtk-theme/) (AUR)

- **Materia** — A Material Design-like flat theme for GTK3, GTK2, and GNOME-Shell.
  <https://github.com/nana-4/materia-theme> || [materia-gtk-theme](https://archlinux.org/packages/?name=materia-gtk-theme)

- **MATE Themes** — Default themes for the MATE desktop. Includes: BlackMATE, Blue-Submarine, BlueMenta, ContrastHighInverse, Green-Submarine, GreenLaguna, Menta, TraditionalGreen, TraditionalOk
  <https://github.com/mate-desktop/mate-themes> || [mate-themes](https://archlinux.org/packages/?name=mate-themes)

- **Numix** — A flat and light theme with a modern look (GNOME, Openbox, Unity, Xfce). Includes: Numix
  <https://github.com/numixproject/numix-gtk-theme> || [numix-gtk-theme-git](https://aur.archlinux.org/packages/numix-gtk-theme-git/) (AUR)

- **Vertex** — Theme for GTK 3, GTK 2, Gnome-Shell and Cinnamon.
  <https://github.com/horst3180/vertex-theme> || [vertex-themes](https://aur.archlinux.org/packages/vertex-themes/) (AUR)

- **Zuki** — Themes for GTK, gnome-shell and more.
  <https://github.com/lassekongo83/zuki-themes> || [zuki-themes](https://aur.archlinux.org/packages/zuki-themes/) (AUR)

There are a number of additional GTK themes in the AUR, example: [search for gtk-theme](https://aur.archlinux.org/packages?K=gtk-theme).

### GTK and Qt

If you have GTK and Qt (KDE) applications on your desktop then you know that their looks do not blend well. If you wish to make your GTK styles match your Qt styles please read [Uniform look for Qt and GTK applications](Uniform_look_for_Qt_and_GTK_applications.md).

## Configuration tools

Most major [desktop environments](Desktop_environment.md) provide tools to configure the GTK theme, icons, font and font size, and manage these settings via [XSettings](https://specifications.freedesktop.org/xsettings-spec/latest/):

- If you use [Cinnamon](Cinnamon.md), use Themes tool (*cinnamon-settings themes*): go to *System Settings > Themes*.
- If you use [Enlightenment](Enlightenment.md): go to *Settings > All > Look > Application Theme*.
- If you use [GNOME](GNOME.md), use GNOME Tweaks (*gnome-tweaks*): install [gnome-tweaks](https://archlinux.org/packages/?name=gnome-tweaks).
- If you use [KDE](KDE.md), install [kde-gtk-config](https://archlinux.org/packages/?name=kde-gtk-config). After installation, the GTK theme can be seleted in *System Settings > Colors & Themes > Application Style > Configure GNOME/GTK Application Style*.
- If you use [LXQt](LXQt.md), use the Appearance Settings tool (*lxqt-config-appearance*): go to *Settings > Appearance > GTK Style*.
- If you use [MATE](MATE.md), use the Appearance Preferences tool (*mate-appearance-properties*): go to *System > Settings > Appearance*.
- If you use [Xfce](Xfce.md), use the Appearance tool: go to *Settings > Appearance*.

Other GUI tools generally overwrite the [configuration files](GTK.md#configuration).

**Both GTK 2 and GTK 3 are supported:**

- **nwg-look** — GTK3 settings editor adapted to work in the wlroots environment.
  <https://github.com/nwg-piotr/nwg-look> || [nwg-look](https://archlinux.org/packages/?name=nwg-look)

  After installation, `nwg-look` can be found in *Preferences > GTK Settings*.

- **LXAppearance** — Desktop independent GTK 3 style configuration tool from the LXDE project (it does not require other parts of the LXDE desktop).
  <https://github.com/lxde/lxappearance> || [lxappearance](https://archlinux.org/packages/?name=lxappearance)

- **Oo-mox** — Graphical application for generating different color variations of Numix and Flat-Plat themes (GTK 2 and 3), Archdroid and Gnome-Colors icon themes. Also allows generating pre-scaled GTK 2 themes for HiDPI displays.
  <https://github.com/actionless/oomox> || [themix-full-git](https://aur.archlinux.org/packages/themix-full-git/) (AUR)

**Only GTK 2 is supported:**

- **GTK Change Theme** — Little program that lets you change your GTK 2.0 theme (considered a better alternative to *switch2*).
  <http://plasmasturm.org/code/gtk-chtheme/> || [gtk-chtheme](https://aur.archlinux.org/packages/gtk-chtheme/) (AUR)

- **GTK Preference Tool** — GTK theme selector and font switcher.
  <https://sourceforge.net/projects/gtk-win/> (unmaintained) || [gtk2_prefs](https://aur.archlinux.org/packages/gtk2_prefs/) (AUR)

- **GTK Theme Switch** — Simple GTK theme switcher.
  <http://muhri.net/nav.php3?node=gts> || [gtk-theme-switch2](https://aur.archlinux.org/packages/gtk-theme-switch2/) (AUR)

## Configuration

GTK settings can be specified manually in configuration files, but desktop environments and applications can override these settings. Depending on GTK version, these files are located at:

- GTK 2 user specific: `$GTK2_RC_FILES`, `~/.gtkrc-2.0`
- GTK 2 system wide: `/etc/gtk-2.0/gtkrc`
- GTK 3 user specific: `$XDG_CONFIG_HOME/gtk-3.0/settings.ini`, or `$HOME/.config/gtk-3.0/settings.ini` if `$XDG_CONFIG_HOME` is not set
- GTK 3 system wide: `/etc/gtk-3.0/settings.ini`

> **Note:**
> - See the [GTK4](https://docs.gtk.org/gtk4/class.Settings.html#properties) and [GTK3](https://docs.gtk.org/gtk3/class.Settings.html#properties) *GtkSettings* properties (and [GTK 2 properties](https://ghostarchive.org/archive/p2BmM)) in the GTK programming reference manual for the full list of currently supported GTK configuration options.
> - Some of the settings described below (such as `gtk-icon-sizes`) are deprecated and ignored since GTK 3.10.
> - If you edit your GTK configuration files, only newly started applications will display the changes.

### Basic theme configuration

To manually change the GTK theme, icons, font and font size, add the following to the configuration files, for example:

- GTK 2:

`~/.gtkrc-2.0`
```
gtk-icon-theme-name = "Adwaita"
gtk-theme-name = "Adwaita"
gtk-font-name = "DejaVu Sans 11"
```

- GTK 3:

`$XDG_CONFIG_HOME/gtk-3.0/settings.ini`
```
[Settings]
gtk-icon-theme-name = Adwaita
gtk-theme-name = Adwaita
gtk-font-name = DejaVu Sans 11
```

If the theme is not applied for GTK 3, use `gsettings` in addition:

```
$ gsettings set org.gnome.desktop.interface gtk-theme theme_name
```

Similarly, if the icon theme is not applied for GTK 3 , use `gsettings`:

```
$ gsettings set org.gnome.desktop.interface icon-theme icon_theme_name
```

For downloading and installing icons manually, see [Icons](Icons.md).

> **Note:** `gtk-icon-theme-name` and `gtk-theme-name` are the names of their directories, *not* the name property in their `index.theme`.

### Dark theme variant

Some GTK 3 themes contain a dark theme variant, but it is only used by default when the application requests it explicitly. To use dark theme variant with all GTK 3 applications, set:

```
gtk-application-prefer-dark-theme = true
```

For GTK 4, use:

```
$ gsettings set org.gnome.desktop.interface color-scheme prefer-dark
```

### Keyboard shortcuts

Keyboard shortcuts (otherwise known as *accelerators* in GTK) may be changed by hovering the mouse over the respective menu item, and pressing the desired key combination. To enable this feature, set:

```
gtk-can-change-accels = 1
```

#### Emacs key bindings

To have Emacs-like key bindings in GTK applications add the following:

`~/.gtkrc-2.0`
```
gtk-key-theme-name = "Emacs"
```

`~/.config/gtk-3.0/settings.ini`
```
[Settings]
gtk-key-theme-name = Emacs
```

For GTK3 also run:

```
$ gsettings set org.gnome.desktop.interface gtk-key-theme "Emacs"
```

XFCE has a similar setting:

```
$ xfconf-query -c xsettings -p /Gtk/KeyThemeName -s Emacs
```

#### Declaring keybinds

The configuration files e.g. in `/usr/share/themes/Emacs/` determine what the Emacs bindings are, and can be changed.

`/usr/share/themes/Emacs/gtk-2.0-key/gtkrc`
```
binding "gtk-emacs-text-entry"
{
  bind "<ctrl>b" { "move-cursor" (logical-positions, -1, 0) }
  ...
}
```

`/usr/share/themes/Emacs/gtk-3.0/gtk-keys.css`
```
@binding-set gtk-emacs-text-entry
{
  bind "<ctrl>b" { "move-cursor" (logical-positions, -1, 0) };
  ...
}
```

Copying sections to the users `~/.gtkrc-2.0` and `~/.themes/your-new-key-theme/gtk-3.0/gtk-keys.css` for GTK 2 and 3 respectively, allows for changes on a per user basis.

### GNOME menu delay

This setting controls the delay between pointing the mouse at a menu and that menu opening. This delay is measured in milliseconds.

```
gtk-menu-popup-delay = 0
```

### Reduce widget sizes

If you have a small screen or you just do not like big icons and widgets, you can resize things easily.

To have icons without text in toolbars ([valid values](https://developer.gnome.org/gtk3/stable/gtk3-Standard-Enumerations.html#GtkToolbarStyle)), use

```
gtk-toolbar-style = GTK_TOOLBAR_ICONS
```

To use smaller icons, use a line like this:

```
gtk-icon-sizes = "panel-menu=16,16:panel=16,16:gtk-menu=16,16:gtk-large-toolbar=16,16\
:gtk-small-toolbar=16,16:gtk-button=16,16"
```

Or to remove icons from buttons completely:

```
gtk-button-images = 0
```

You can also remove icons from menus:

```
gtk-menu-images = 0
```

See also [\[1\]](https://martin.ankerl.com/2008/10/11/how-to-make-a-compact-gnome-theme/) and [\[2\]](https://www.gnome-look.org/p/1079374).

### Hide CSD buttons

To remove the client-side decorations (CSD)[\[3\]](https://blogs.gnome.org/tbernard/2018/01/26/csd-initiative/) minimize and maximize buttons from *gtk3* windows:

```
gtk-decoration-layout=menu:close
```

See [GTK docs](https://docs.gtk.org/gtk3/property.Settings.gtk-decoration-layout.html).

### Disable mouse paste

To turn off pasting from the clipboard ([PRIMARY selection](Clipboard.md#selections)) when the middle mouse button is clicked:

```
gtk-enable-primary-paste=false
```

### File-chooser start-up location

Open the file-chooser within the **current working directory** and not the **recent** location. Normally the **current working directory** is the *Home* directory.

**GTK 3**

Change [setting](GNOME.md#configuration) with the following command:

```
$ gsettings set org.gtk.Settings.FileChooser startup-mode cwd
```

**GTK 2**

Add the following to `~/.config/gtk-2.0/gtkfilechooser.ini`:

```
StartupMode=cwd
```

### Legacy scrolling behavior

> **Note:** This setting is not obeyed by all GTK applications.

> **Tip:** Legacy scrolling behaviour can be achieved reliably simply by using right click instead of left click.

Prior to GTK 3.6, clicking on either side of the slider in the scrollbar would move the scrollbar in the direction of the click by approximately one page. Since GTK 3.6, the slider will move directly to the position of the click. This behaviour can be reverted in some applications by creating the file with the content below:

`~/.config/gtk-3.0/settings.ini`
```
[Settings]
gtk-primary-button-warps-slider = false
```

### Disable overlay scrollbars

Since GTK 3.15, overlay scrollbars are enabled by default, meaning that scrollbars will be shown only on mouseover in GTK 3 applications. This behavior can be reverted by setting the following environment variable: `GTK_OVERLAY_SCROLLING=0`. See [Environment variables#Graphical environment](Environment_variables.md#graphical-environment).

Alternatively, overlay scrollbars can be disabled in the GTK 3 settings since GTK 3.24.9. To do so, the value of gtk-overlay-scrolling has to be set to false in the \[Settings\] section of the settings file:

`~/.config/gtk-3.0/settings.ini`
```
[Settings]
gtk-overlay-scrolling = false
```

GTK 4 will no longer support `GTK_OVERLAY_SCROLLING`. It has already been [dropped](https://github.com/GNOME/gtk/commit/e49615184a9d85bb0bb4e289b3ee8252adee3813#diff-3cf94c6e1eb009e20985034bc2210bfd) from master. As of GTK 4, the overlay nature of the scrollbars is part of the toolkit. The blanket toggle has been removed to prevent developers from breaking applications that have not been tested with both combinations. To allow application developers to decide what their applications should look like, the toolkit instead provides a mechanism to opt-out or add a setting for users. The function [gtk_scrolled_window_set_overlay_scrolling()](https://developer.gnome.org/gtk3/stable/GtkScrolledWindow.html#gtk-scrolled-window-set-overlay-scrolling) can be used to enable/disable overlay scrolling on a *per-application* basis. Application developers can optionally use [GSettings](https://blog.gtk.org/2017/05/01/first-steps-with-gsettings/) to have a user setting bound to the property.

#### Remove overlay scroll indicators

The positions of the overlay scrollbars are indicated by thin dashed lines in the application window. These dashed lines will be present even when overlay scrolling is disabled using the environment variable discussed in the section above. To remove the indicator lines, create the following file:

`~/.config/gtk-3.0/gtk.css`
```
/* Remove dotted lines from GTK 3 applications */
undershoot.top, undershoot.right, undershoot.bottom, undershoot.left { background-image: none; }
```

### Disable sounds

```
gtk-enable-event-sounds=0
gtk-enable-input-feedback-sounds=0
```

### Examples

GTK example configurations:

> **Note:** May be ignored by some [desktop environments](Desktop_environment.md) (e.g. [GNOME](GNOME.md)).

`~/.gtkrc-2.0`
```
gtk-theme-name="Arc-Dark"
gtk-icon-theme-name="breeze-dark"
gtk-font-name="Sans 11"
gtk-cursor-theme-name="Breeze_Amber"
gtk-cursor-theme-size=0
gtk-toolbar-style=GTK_TOOLBAR_BOTH_HORIZ
gtk-toolbar-icon-size=GTK_ICON_SIZE_SMALL_TOOLBAR
gtk-button-images=0
gtk-menu-images=0
gtk-enable-event-sounds=0
gtk-enable-input-feedback-sounds=0
gtk-xft-antialias=1
gtk-xft-hinting=1
gtk-xft-hintstyle="hintslight"
gtk-xft-rgba="rgb"
```

`~/.config/gtk-3.0/settings.ini`
```
[Settings]
gtk-theme-name=Arc-Dark
gtk-icon-theme-name=breeze-dark
gtk-font-name=Sans 11
gtk-cursor-theme-name=Breeze_Amber
gtk-cursor-theme-size=0
gtk-toolbar-style=GTK_TOOLBAR_BOTH_HORIZ
gtk-toolbar-icon-size=GTK_ICON_SIZE_SMALL_TOOLBAR
gtk-button-images=0
gtk-menu-images=0
gtk-enable-event-sounds=0
gtk-enable-input-feedback-sounds=0
gtk-xft-antialias=1
gtk-xft-hinting=1
gtk-xft-hintstyle=hintslight
gtk-xft-rgba=rgb
# gtk-decoration-layout=menu:close
# gtk-application-prefer-dark-theme=1
```

## GDK backends

GDK (the underlying abstraction layer of GTK) supports multiple backends to display GTK applications.

### Wayland backend

The GDK [Wayland](Wayland.md) backend is supported only by [gtk3](https://archlinux.org/packages/?name=gtk3) or newer and is the default backend when using [Wayland](Wayland.md) display server.

Applications that use versions of GTK prior to [gtk3](https://archlinux.org/packages/?name=gtk3) do not have Wayland support, and need to use Xwayland in order to run on a Wayland session using the *X11* backend.

When using the [Wayland](Wayland.md) backend, some variables are not sourced from `settings.ini`. Any key that is present in the GSettings schema `org.gnome.desktop.interface` are read from there instead of `settings.ini`.

An example of such variables are `gtk-color-scheme` and `icon-theme`, which must have their keys set with GSettings in order to theme GTK Applications under [Wayland](Wayland.md). Alternatively, if only the theme needs to be customized, the environment variable `GTK_THEME` can be set.

See [the relevant article on the sway wiki](https://github.com/swaywm/sway/wiki/GTK-3-settings-on-Wayland) for more details on this.

### Xorg backend

If [Xorg](Xorg.md) display server is in use, the backend defaults to *x11* automatically.

It is possible to force GTK3 applications running on a wayland session to use the *X11* backend through Xwayland by setting the environment variable `GDK_BACKEND=x11`.

### Broadway backend

The GDK Broadway backend provides support for displaying GTK applications in a web browser, using HTML5 and web sockets. [\[4\]](https://docs.gtk.org/gtk3/broadway.html)

When using *broadwayd*, specify the display number to use, prefixed with a colon, similar to X. The default display number is 0 (zero).

```
$ display_number=:5
```

Start it.

```
$ broadwayd $display_number 
```

Port used by default

```
port = 8080 + $display_number
```

Point your browser to <http://127.0.0.1:port>

To Start applications

```
$ GDK_BACKEND=broadway BROADWAY_DISPLAY=$display_number <<application>>
```

Alternatively can set address and port

```
$ broadwayd --port $port_number --address $address $display_number
```

## Troubleshooting

### Different themes between GTK 2 and GTK 3 applications

In general, if a selected theme has support for both GTK 2 and GTK 3, the theme will be applied to all GTK 2 and GTK 3 applications. If a selected theme has support for only GTK 2, it will be used for GTK 2 applications and the default GTK theme will be used for GTK 3 applications. If the selected theme has support for only GTK 3, it will be used for GTK 3 applications and the default GTK theme will be used for GTK 2 applications. Thus for application theme consistency, it is best to use a theme which has support for both GTK 2 and GTK 3.

You could find what themes installed on your system have both an GTK 2 and GTK 3 version by using this command (does not work with names containing spaces):

```
find $(find ~/.themes /usr/share/themes/ -wholename "*/gtk-3.0" | sed -e "s/^\(.*\)\/gtk-3.0$/\1/") -wholename "*/gtk-2.0" | sed -e "s/.*\/\(.*\)\/gtk-2.0/\1"/
```

### Theme not applied to root applications

As user theme files (`$XDG_CONFIG_HOME/gtk-3.0/settings.ini`, `~/.gtkrc-2.0`) are not read by other accounts, the selected theme will not apply to [X applications running as root](Privilege_elevation_for_graphical_applications.md). Possible solutions include:

- Create symlinks, e.g

```
# ln -s $HOME/.gtkrc-2.0 /etc/gtk-2.0/gtkrc
# ln -s $HOME/.config/gtk-3.0/settings.ini /etc/gtk-3.0/settings.ini
```

- Configure system-wide theme files: `/etc/gtk-3.0/settings.ini` (GTK 3) or `/etc/gtk-2.0/gtkrc` (GTK 2)
- Adjust the theme as root

```
# lxappearance
```

- Use a settings daemon (this is what most desktop environments do). A desktop-agnostic variant using [XSettings](https://specifications.freedesktop.org/xsettings-spec/latest/) is available with [xsettingsd-git](https://aur.archlinux.org/packages/xsettingsd-git/) (AUR).

### Client-side decorations

GTK 3.12 introduced [client-side decorations](https://blogs.gnome.org/mclasen/2013/12/05/client-side-decorations-in-themes/), which move the title-bar away from the window manager. This may present issues such as [double title-bars](https://redmine.audacious-media-player.org/boards/1/topics/1135), no title-bar at all, [double shadows](https://github.com/chjj/compton/issues/189) with compositing enabled, or being unable to move a frozen application.

To remove the shadow and gap around windows (for example in combination with a tiling window manager), create the following file:

`~/.config/gtk-3.0/gtk.css`
```
.window-frame, .window-frame:backdrop {
 box-shadow: 0 0 0 black;
 border-style: none;
 margin: 0;
 border-radius: 0;
}

.titlebar {
 border-radius: 0;
}

.window-frame.csd.popup {
  box-shadow: 0 1px 2px rgba(0, 0, 0, 0.2), 0 0 0 1px rgba(0, 0, 0, 0.13);
}

.header-bar {
  background-image: none;
  background-color: #ededed;
  box-shadow: none;
}
/* You may want to use this if you do not like the double title.
GtkLabel.title {
    opacity: 0;
}*/
```

Note that if visual problems persist, you may want to use the GTK Inspector to find the offending elements as explained here [\[5\]](https://github.com/numixproject/numix-gtk-theme/issues/206#issuecomment-817660426).

To adjust the buttons in the header bar, use the `gtk-decoration-layout` setting. [\[6\]](https://developer.gnome.org/gtk3/stable/GtkSettings.html#GtkSettings--gtk-decoration-layout) The below examples removes all buttons:

`~/.config/gtk-3.0/settings.ini`
```
gtk-decoration-layout=menu:
```

To remove client-side decorations altogether, you can use [gtk3-classic](https://aur.archlinux.org/packages/gtk3-classic/) (AUR) which contains a patch that disables them by default. To enable client-side decorations, set the `GTK_CSD` [environment variable](Environment_variables.md) with any value.

Alternatively, you can use [gtk-nocsd-git](https://aur.archlinux.org/packages/gtk-nocsd-git/) (AUR), see [README](https://codeberg.org/MorsMortium/GTK-NoCSD/src/branch/main/README.md) for GTK3 and GTK4.

### cedilla ç/Ç instead of ć/Ć

See [\[7\]](https://bugs.launchpad.net/ubuntu/+source/ibus/+bug/518056), and [\[8\]](https://bugs.launchpad.net/ubuntu/+source/ibus/+bug/518056/comments/37) for a workaround using Xcompose (US international layout).

### Suppress warning about accessibility bus

If you do not use any [Gnome Accessibility](https://wiki.gnome.org/Accessibility) features, you may receive warnings like:

```
WARNING **: Couldn't connect to accessibility bus:
```

To suppress these warnings, execute programs with `NO_AT_BRIDGE=1` or set that as a global [environment variable](Environment_variables.md).

### Titlebar background color mismatch

If you are using a [window manager](Window_manager.md) which uses a window decoration theme that mimics the GTK theme background color, you may find that the titlebar color no longer completely matches the application color in some GTK 3 applications. As a workaround, create the following file:

`~/.config/gtk-3.0/gtk.css`
```
/* Always use background color */
GtkWindow {
    background-color: @theme_bg_color;
}

/* Fix tooltip background override */
.tooltip {
    background-color: rgba(0, 0, 0, 0.8);
}

.tooltip * {
    background-color: transparent;
}

/* Fix Nautilus desktop window background override */
NautilusWindow {
     background-color: transparent; 
}
```

### Wrong focus events with tiling window managers

> **Note:** This disables smooth scrolling and touchscreen support for GTK3 applications. [\[9\]](https://bugzilla.gnome.org/show_bug.cgi?id=677329#c14)

[Define](Environment_variables.md#defining-variables) `GDK_CORE_DEVICE_EVENTS=1` to use GTK2 style input, instead of xinput2. [\[10\]](https://bugzilla.gnome.org/show_bug.cgi?id=677329#c10)

### Thumbnail support for GTK file dialog

Install [gtk2-ng-git](https://aur.archlinux.org/packages/gtk2-ng-git/) (AUR) and [gtk3-patched-filechooser-icon-view](https://aur.archlinux.org/packages/gtk3-patched-filechooser-icon-view/) (AUR) to have the option to view files as thumbnails instead of list in the GTK file chooser.

### Button and menu icons

> **The factual accuracy of this article or section is disputed.** **Reason:** Explain what the issue is. GNOME ignores `settings.ini` if GDM is used. (Discuss in [Talk:GTK](https://wiki.archlinux.org/title/Talk:GTK))

For some applications in GNOME's Wayland session, your `~/.config/gtk-3.0/settings.ini` file is misconfigured. This can happen if you try other GTK based desktop environments. These are the offending values:

`~/.config/gtk-3.0/settings.ini`
```
[Settings]
gtk-button-images=1
gtk-menu-images=1
```

Simply set them to 0 or remove the whole file to use GNOME defaults.

### GTK 3 without polkit

GTK3 depends on polkit through colord, which is required for printing. However printing works fine without polkit installed; at least with a monochrome printer and package versions gtk3-print-backends=3.22.19-2 and colord=1.4.1-1.

### Some GTK 2 themes only change the UI color palette

Depending on the theme of choice's support for GTK 2, UI controls may still have the default Raleigh appearance, possibly with a different color palette. This is due to these themes requiring the GTK 2 Murrine engine, which is missing (GTK 2 programs should complain about it on their standard error output). Install the [gtk-engine-murrine](https://aur.archlinux.org/packages/gtk-engine-murrine/) (AUR) package.

### Patching GTK file chooser to use regular type ahead

GTK file chooser uses the same type-ahead-find feature as [GNOME/Files](GNOME/Files.md). This can be very jarring and does not fit in very well with other desktop environments.

Some applications support [XDG Desktop Portal](XDG_Desktop_Portal.md) which allows application to use the native file chooser. If that does not work you can restore type-ahead functionality by using a patched GTK, for example [gtk3-classic](https://aur.archlinux.org/packages/gtk3-classic/) (AUR).

### Text in GTK 4 applications is blurry or renders incorrectly

GTK 4 switched to grayscale antialiasing without hinting when rendering fonts. A setting is available that will restore some of the GTK 3 behavior [\[11\]](https://gitlab.gnome.org/GNOME/gtk/-/issues/3787#note_1260756). It is on by default for non-HiDPI screens ([as of August, 2023](https://gitlab.gnome.org/GNOME/gtk/-/issues/3787#note_1817867)), which should produce good results for most users. Subpixel antialiasing is not available.

`~/.config/gtk-4.0/settings.ini`
```
[Settings]
gtk-hint-font-metrics=1
```

### GTK 4 applications are slow

> **This article or section is out of date.** **Reason:** The old OpenGL renderer has been removed in GTK 4.18 and `gl` results in the modern OpenGL renderer being used. (Discuss in [Talk:GTK#GSK_RENDERER=gl is obsolete](https://wiki.archlinux.org/title/Talk:GTK#GSK_RENDERER=gl_is_obsolete))

Because GTK switched to a new GPU renderer ngl (and vulkan in later versions), whose performance are worse than the old gl renderer([#6438](https://gitlab.gnome.org/GNOME/gtk/-/issues/6438) and possibly more issues), GTK 4 applications may feel sluggish and consume more resources than before.

This can be reverted by setting the [environment variables](Environment_variables.md) below:

```
GSK_RENDERER=gl
```

### GTK4 applications using the dGPU on NVIDIA Optimus setups

Recent GTK4 versions have switched to the vulkan renderer; this is problematic for users with an NVIDIA dGPU, as [these will be used by default](https://gitlab.gnome.org/GNOME/gtk/-/issues/6689#note_2229572) now due to GTK selecting the first usable GPU when enumerating devices and NVIDIA usually presenting the dGPU as the first one. The most reliable solution for the time being is to revert to one of the OpenGL-based renderers; this can be done by setting the `GSK_RENDERER=ngl` [environment variable](Environment_variables.md) (or `GSK_RENDERER=gl` for the old GL backend, which [may perform better](GTK.md#gtk-4-applications-are-slow)).

Alternatively, set the `GDK_VULKAN_DEVICE=device_index` [environment variable](Environment_variables.md); run a GTK application with `GDK_VULKAN_DEVICE=list` set first to find the correct device index. This has the downside of still waking up the dGPU on application start/shutdown and is more likely to break in some way if using a MUX switch to switch to the dGPU-only mode.

Finally, NVIDIA driver can be told to put the dGPU last in Vulkan device enumeration with `__NV_PRIME_RENDER_OFFLOAD=1 __VK_LAYER_NV_optimus=non_NVIDIA_only` [environment variables](Environment_variables.md). While it works, it is a very bad idea to set this globally, as it will make all OpenGL applications use the dGPU (`__VK_LAYER_NV_optimus=non_NVIDIA_only` is only respected if `__NV_PRIME_RENDER_OFFLOAD=1` is set, and the latter causes OpenGL applications to use the dGPU).

### Preview and image corruption issues on older AMD graphics cards

Users of pre-[RDNA](https://en.wikipedia.org/wiki/RDNA_%28microarchitecture%29) AMD graphics cards may experience some images and previews being generated glitched ([#7559](https://gitlab.gnome.org/GNOME/gtk/-/issues/7559)).

As a workaround, set the `GDK_DISABLE=dmabuf` [environment variable](Environment_variables.md) [\[12\]](https://gitlab.gnome.org/GNOME/gtk/-/issues/7559#note_2446559).

## See also

- [The official GTK website](https://www.gtk.org/)
- [Wikipedia article about GTK](https://en.wikipedia.org/wiki/GTK)
