---
title: "GNOME/Tips and tricks"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/GNOME/Tips_and_tricks"
license: "GFDL-1.3-or-later"
categories: ["GNOME"]
revision: 871080
updated: "2026-04-12"
---

# GNOME/Tips and tricks

## Keyboard

### Turn on NumLock on login

See [Activating numlock on bootup#GNOME](../Activating_numlock_on_bootup.md#gnome)

### Hotkey alternatives

A lot of hotkeys can be changed via GNOME Settings. For example, to re-enable the show desktop keybinding:

*Settings > Keyboard > Customize Shortcuts > Navigation > Hide all normal windows*

However, certain hotkeys cannot be changed directly via Settings. In order to change these keys, use *dconf-editor* or *gsettings*. An example of particular note is the hotkey `` Alt+` `` (the key above `Tab` on US keyboard layouts). In GNOME Shell it is pre-configured to cycle through windows of an application, however it is also a hotkey often used in the [Emacs](../Emacs.md) editor. It can be changed by using one of the aforementioned tools to modify the *switch-group* key found in `org.gnome.desktop.wm.keybindings`.

### XkbOptions keyboard options

Using the **dconf-editor**, navigate to the `xkb-options` key under the `org.gnome.desktop.input-sources` schema and add desired XkbOptions (e.g. *caps:swapescape*) to the list.

See `/usr/share/X11/xkb/rules/xorg` for all XkbOptions and `/usr/share/X11/xkb/symbols/*` for the respective descriptions.

### De-bind the Super key

By default, the `Super` key will open the GNOME Shell overview mode. You can unbind this key by running the command below:

```
$ gsettings set org.gnome.mutter overlay-key ''
```

### Modify Nautilus hotkeys

Since 3.15 it is not possible to use the **accel** file anymore, but it is possible to rebind keys by utilizing [nautilus-python](https://archlinux.org/packages/?name=nautilus-python). Install the package and add the following file:

`~/.local/share/nautilus-python/extensions/modify_keybindings.py`
```
import os, gi
gi.require_version('Nautilus', '3.0')
from gi.repository import GObject, Nautilus, Gtk, Gio, GLib

def rebind():
    app = Gtk.Application.get_default()
    # Search for open_accels and nautilus_application_set_accelerators in:
    #   https://github.com/GNOME/nautilus/blob/master/src/nautilus-files-view.c
    app.set_accels_for_action( "win.back", ["<alt>Left", "BackSpace"] )

    # if you want to figure out which hotkey belongs to which action try this:
    # print(f'Alt+Left is: {app.get_actions_for_accel("<alt>Left")}')

class BackspaceBack(GObject.GObject, Nautilus.LocationWidgetProvider):
    def __init__(self):
        pass

    def get_widget(self, uri, window):
        rebind()
        return None
```

Restart Nautilus:

```
$ nautilus -q; nautilus
```

## Disks

GNOME provides a disk utility to manipulate storage drive settings. These are some of its features:

- **Enable write cache** is a feature that most hard drives provide. Data is cached and allocated at chosen times to improve system performance. You most likely have this feature already enabled by default (not through disk utility). To check, use `hdparm -W /dev/sdX`.
  *Settings > Drive Settings > Write Cache > **On***

  > **Warning:** This performance boost comes with the possibility of data loss in case of a sudden power loss, take that into consideration before enabling write cache.

- **User Session Defaults** Enable to use your own options in `/etc/fstab`, and disable to automatically add default and recommended mount options to drives and partitions that are GPT-based.
  *Partition Settings > Edit Mount Options > Automatic Mount Options > **On***

  > **Warning:** This setting erases related [fstab](../Fstab.md) entries.

## Hiding applications from the menu

> **Tip:**
> - Desktop entries can be hidden by editing the *.desktop* files themselves. See [Desktop entries#Hide desktop entries](../Desktop_entries.md#hide-desktop-entries).
> - [Menulibre](https://aur.archlinux.org/packages/Menulibre/) (AUR) provides a menu editor without GNOME dependencies.

Use the *Main Menu* application (provided by the [alacarte](https://archlinux.org/packages/?name=alacarte) package) to hide any applications you do not wish to show in the menu.

## Screencast recording

GNOME features built-in screencast recording with the `Ctrl+Shift+Alt+r` key combination. A red circle is displayed in the right side of the top bar near the system status area, while the recording is in progress. After the recording is finished, a file named `Screencast from %d%u-%c.webm` is saved in the `Videos` directory.

> **Note:** The recording filename may be translated depending on your system's language.

In order to use the screencast feature, some [gst-plugin packages](https://archlinux.org/packages/?q=gst-plugin) need to be installed. For example, the [screencast pipeline](https://gitlab.gnome.org/GNOME/gnome-shell/-/blob/main/js/dbusServices/screencast/screencastService.js#L26) depends on the [vp8enc](https://gstreamer.freedesktop.org/documentation/vpx/vp8enc.html?gi-language=c#vp8enc-page) and [webmmux](https://gstreamer.freedesktop.org/documentation/matroska/webmmux.html?gi-language=c) elements from [gst-plugins-good](https://archlinux.org/packages/?name=gst-plugins-good). If you get an error about missing "pipewiresrc" module when trying to record, install [gst-plugin-pipewire](https://archlinux.org/packages/?name=gst-plugin-pipewire).

> **Tip:** Use [EasyScreenCast](https://github.com/EasyScreenCast/EasyScreenCast) for a convenient way to "configure various settings of the desktop recording" (including customizing the aforementioned [GStreamer](../GStreamer.md) pipeline). EasyScreenCast is also available as [gnome-shell-extension-easyscreencast](https://aur.archlinux.org/packages/gnome-shell-extension-easyscreencast/) (AUR).

The maximum screencast length is 30 seconds by default. This can be changed as follows:

```
$ gsettings set org.gnome.settings-daemon.plugins.media-keys max-screencast-length length_in_seconds
```

Set `length_in_seconds` to `0` for unlimited length (per the description of `max-screencast-length`).

## Screenshot

[gnome-screenshot](https://archlinux.org/packages/?name=gnome-screenshot) by default saves the image in the directory of the last save, which you can query:

```
$ gsettings get org.gnome.gnome-screenshot last-save-directory
```

Instead of using the above directory, you can set an auto save directory. e.g. for automatically saving screenshots to the `user`'s desktop directory:

```
$ gsettings set org.gnome.gnome-screenshot auto-save-directory file:///home/user/Desktop
```

Check the [gnome-screenshot(1)](https://man.archlinux.org/man/gnome-screenshot.1) man page for more options.

## Log out delay

To eliminate the default 60 second delay when logging out:

```
$ gsettings set org.gnome.SessionManager logout-prompt false
```

## Change animation speed

Gnome shell animation speed may be configured via a "slow down factor". Greater than 1.0 will slow down animations, between 0.0 & 1.0 speeds them up.

### Set slow down factor

To set temporarily open looking glass with **Alt-F2** enter `lg` then run, e.g. to speed up animations:

```
St.Settings.get().slow_down_factor = 0.4
```

Alternatively use [gnome-shell-extension-impatience-git](https://aur.archlinux.org/packages/gnome-shell-extension-impatience-git/) (AUR)

Slow down factor may be set permanently without an extension with environment variable `GNOME_SHELL_SLOWDOWN_FACTOR`, e.g.

`/etc/environment`
```
GNOME_SHELL_SLOWDOWN_FACTOR=0.4
```

### Disable animations

Animations may be disabled via the GUI by toggling *Settings > Accessibility > Seeing > Reduce Animation*.

## Retina (HiDPI) display support

GNOME introduced HiDPI support in version 3.10. If your display does not provide the correct screen size through EDID, this can lead to incorrectly scaled UI elements. As a workaround you can open *dconf-editor* and find the key `scaling-factor` in `org.gnome.desktop.interface`. Set it to `1` to get the standard scale.

Also see [HiDPI](../HiDPI.md).

## Passwords and keys (PGP Keys)

You can use the Passwords and Keys program [seahorse](https://archlinux.org/packages/?name=seahorse) to create a PGP key as it is a front end for [GnuPG](../GnuPG.md) and installs it as dependency. This may be useful in the future (for instance if to encrypt a file). Create a key as shown below (the process may take about 10 minutes):

*File > New > PGP Key > Name > Email > Defaults > Passphrase*.

## Terminal

### Change default terminal size

The default size of a new terminal can be adjusted in your profile's preferences. Select *Preferences* from the menu and select your profile under *Profiles* to access the settings to change the initial terminal size.

### New terminals adopt current directory

New terminals open in the `$HOME` directory by default. You can configure the terminal to [adopt the current working directory](https://unix.stackexchange.com/questions/93476/gnome-terminal-keep-track-of-directory-in-new-tab) by adding `source /etc/profile.d/vte.sh` to your shell configuration file.

### Pad the terminal

To pad the terminal (create a small, invisible border between the window edges and the terminal contents) create the file below:

`~/.config/gtk-3.0/gtk.css`
```
vte-terminal,
terminal-window {
    padding: 10px 10px 10px 10px;
    -vte-terminal-inner-border: 10px 10px 10px 10px;
}
```

### Disable blinking cursor

To disable the blinking cursor in GNOME 3.8 and above use:

```
$ gsettings set org.gnome.desktop.interface cursor-blink false
```

To disable the blinking cursor in Terminal only use:

```
$ gsettings set org.gnome.Terminal.Legacy.Profile:/org/gnome/terminal/legacy/profiles:/:$(gsettings get org.gnome.Terminal.ProfilesList default | tr -d \')/ cursor-blink-mode off
```

Note that `gnome-settings-daemon`, from the package of the same name, must be running for this and other settings changes to take effect in GNOME applications - see [GNOME#Configuration](../GNOME.md#configuration).

### Disable confirmation window when closing Terminal

The Terminal will always display a confirmation window when trying to close the window while one is logged in as root. To avoid this, execute the following:

```
$ gsettings set org.gnome.Terminal.Legacy.Settings confirm-close false
```

### Color palette

The Terminal has support to change its color palette to your liking. Simply, go to **Preferences**, select your profile and finally edit the color palette.

#### Terminal color scheme

Install the [gogh-git](https://aur.archlinux.org/packages/gogh-git/) (AUR) package, which provides a set of custom schemes made for the GNOME Terminal. After you [choose a scheme (or more than one)](https://gogh-co.github.io/Gogh/), run `gogh` and input the number(s) of the scheme(s) that you chose.

> **Warning:** Do not install all color schemes at once with gogh when prompted, as they would be very hard to remove. Install individual schemes by selection instead.

After installation, go to **Preferences** of the Terminal, go to the **Colors** tab and select the name of the color scheme you installed from the left side of the window. You will see a small arrow next to the name, click it and select **Set as default**.

From here, further configuration can be taken. You may easily change certain colors you do not like.

To remove a scheme, make another one your default if you had that scheme as your default. Then select its name and click **Delete**.

## Middle mouse button

### Emulation for two-button mice

> **This article or section is out of date.** **Reason:** The `org.gnome.settings-daemon.peripherals.mouse` key doesn't exist anymore in Gnome 4x, this apply only to GNOME 3 (Discuss in [Talk:GNOME/Tips and tricks](https://wiki.archlinux.org/title/Talk:GNOME/Tips_and_tricks))

By default, GNOME 3 disables middle mouse button emulation regardless of [Xorg](../Xorg.md) settings (**Emulate3Buttons**). To enable middle mouse button emulation use:

```
$ gsettings set org.gnome.settings-daemon.peripherals.mouse middle-button-enabled true
```

### Enable Middle-Click-Paste

Since GNOME 50.0 paste of text from the ([PRIMARY selection](../Clipboard.md#selections)) has been disabled by default. To turn it back on do:

```
$ gsettings set org.gnome.desktop.interface gtk-enable-primary-paste true
```

## Enable button and menu icons

Since GTK 3.10, the GSettings key 'menus-have-icons' has been deprecated. Icons in buttons and menus can still be enabled by setting the following overrides:

```
$ gsettings set org.gnome.settings-daemon.plugins.xsettings overrides "{'Gtk/ButtonImages': <1>, 'Gtk/MenuImages': <1>}"
```

## Use custom colours and gradients for desktop background

To use custom colours and gradients for your desktop background, you will first need to set either a transparent picture or else a non-existent picture as your desktop background. For instance, the command below will set a non-existent picture as the background.

```
$ gsettings set org.gnome.desktop.background picture-uri none
```

At this point, the desktop background should be a flat colour - the default colour setting is for a deep blue.

For a different flat colour you need only change the primary colour setting:

```
$ gsettings set org.gnome.desktop.background primary-color <my color>
```

where \<my color> is a hex value (such as *ffffff* for white).

For a colour gradient, you will also need to change secondary colour setting `org.gnome.desktop.background secondary-color` and select a shading type. For instance, if you want a horizontal gradient, execute the following:

```
$ gsettings set org.gnome.desktop.background color-shading-type horizontal
```

If you are using a transparent picture as your background, you can set the opacity by executing the following:

```
$ gsettings set org.gnome.desktop.background picture-opacity <value>
```

where value is a number between 1 and 100 (100 for maximum opacity).

## Transitioning backgrounds

GNOME can transition between different wallpapers at specific time intervals. This is done by creating an XML file specifying the pictures to be used and the time interval. For more information on creating such files, see the following [article](https://www.linuxjournal.com/content/create-custom-transitioning-background-your-gnome-228-desktop).

## Custom GNOME sessions

It is possible to create custom GNOME sessions which use the GNOME session manager but start different sets of components ([Openbox](../Openbox.md) with [tint2](../Tint2.md) instead of GNOME Shell for example).

Two files are required for a custom GNOME session: a session file in `/usr/share/gnome-session/sessions/` which defines the components to be started and a [desktop entry](../Desktop_entries.md) in `/usr/share/xsessions` which is read by the [display manager](../Display_manager.md). An example session file is provided below:

`/usr/share/gnome-session/sessions/gnome-openbox.session`
```
[GNOME Session]
Name=GNOME Openbox
RequiredComponents=openbox;tint2;gnome-settings-daemon;
```

And an example desktop file:

`/usr/share/xsessions/gnome-openbox.desktop`
```
[Desktop Entry]
Name=GNOME Openbox
Exec=gnome-session --session=gnome-openbox
```

> **Note:** GNOME Session calls upon the *.desktop* files of each of the components to be started. If a component you wish to start does not provide a *.desktop* file, you must create a suitable [desktop entry](../Desktop_entries.md) entry in a directory such as `/usr/local/share/applications`.

## Redirect certain URLs to specific web browsers

This shows how to use [Chromium](../Chromium.md) for certain types of URLs while maintaining [Firefox](../Firefox.md) as default browser for all other tasks.

Make sure [pcre](https://archlinux.org/packages/?name=pcre) is [installed](../Help/Reading.md#installation-of-packages), to use *pcregrep*.

Setup custom *xdg-open*:

`/usr/local/bin/xdg-open`
```
#!/bin/bash
DOMAIN_LIST_FILE=~/'domains.txt'
OTHER_BROWSER='/usr/bin/chromium-browser'
BROWSER_OPTIONS='' # Optional, for command line options passed to browser
XDG_OPEN='/usr/bin/xdg-open'
DEFAULT_BROWSER='/usr/bin/firefox'

if echo "$1" | pcregrep -q '^https?://'; then
    matching=0
    while read domain; do
	if echo "$1" | pcregrep -q "^https?://${domain}"; then
	    matching=1
	    break
	fi
    done < "$DOMAIN_LIST_FILE"

    if [[ $matching -eq 1 ]]; then
	"$OTHER_BROWSER" $BROWSER_OPTIONS ${*}
	exit 0
    fi

    "$DEFAULT_BROWSER" ${*}
    exit 0
else
    "$XDG_OPEN" ${*}
fi
```

Configure domains for redirect to *Chromium*:

`$HOME/domains.txt`
```
stackexchange.com
stackoverflow.com
superuser.com
www.youtube.com
github.com
```

Setup *xdg-open web* as desktop application:

`$HOME/.local/share/applications/xdg-open-web.desktop`
```
[Desktop Entry]
Version=1.0
Name=xdg-open web
GenericName=Web Browser
Exec=xdg-open %u
Terminal=false
Type=Application
MimeType=text/html;text/xml;application/xhtml+xml;application/vnd.mozilla.xul+xml;text/mml;x-scheme-handler/http;x-scheme-handler/https;
StartupNotify=true
Categories=Network;WebBrowser;
Keywords=web;browser;internet;
Actions=new-window;new-private-window;
```

```
$ update-desktop-database $HOME/.local/share/applications/
```

Set *xdg-open web* as default Web application in GNOME settings: Go to *GNOME Settings > Default Applications* and set *Web* to *xdg-open web*.

## Removing film holes/film strip from video thumbnails in Nautilus

Nautilus (Files) overlays the film holes/film strip effect on video thumbnails since Gnome 3.12. To remove or override this effect, the environment variable `G_RESOURCE_OVERLAYS` can be used to reference the path of a compiled resource (in this instance `filmholes.png`) and specify the path for the relevant overlay. This environment variable has only been available since GLib 2.50 and will have no effect on versions before this.

Extract `filmholes.png` from Nautilus:

```
$ gresource extract /usr/bin/nautilus /org/gnome/nautilus/icons/filmholes.png > filmholes.png
```

Edit `filmholes.png` using your preferred editor and remove the film effect from the image, leaving the transparency and dimensions intact, then overwriting the extracted image.

Copy or move the extracted image where desired, such as `/usr/share/icons/` and edit `~/.profile`, adding the following export, changing `/usr/share/icons/` as needed to the location you placed the file:

```
export G_RESOURCE_OVERLAYS=/org/gnome/nautilus/icons/filmholes.png=/usr/share/icons/filmholes.png
```

If [ffmpegthumbnailer](https://archlinux.org/packages/?name=ffmpegthumbnailer) has been installed as a dependency for another file manager that may generate thumbnails, the `Exec` line in `/usr/share/thumbnailers/ffmpegthumbnailer.thumbnailer` should be modified removing the `-f` flag.

To ensure that no thumbnails remain that may already have the film effect embedded, remove the thumbnail cache:

```
$ rm -r ~/.cache/thumbnails
```

Log out and back in to your session and you should no longer have the film holes/film strip effect on your thumbnails in Nautilus.

## GNOME Software integration with pacman

[packagekit](https://archlinux.org/packages/?name=packagekit) integration was previously available through a package named *gnome-software-packagekit-plugin* but has been [voluntarily disabled](https://gitlab.archlinux.org/archlinux/packaging/packages/gnome-software/-/commit/df4431b3707e05832e49b9b9c3164ac53e0e3a6f) and is [considered unsupported](https://github.com/archlinux/archinstall/issues/1321#issuecomment-1151343223).

Apps installed with pacman are shown in but can't be uninstalled from GNOME Software. To not show them set this option and restart GNOME Software:

```
$ echo GNOME_SOFTWARE_PLUGINS_BLOCKLIST=appstream > ~/.config/environment.d/gs-disable-appsteam.conf
$ gnome-software --quit
```

## Increase volume above and beyond 100%

You can allow over-amplification by running the command below:

```
$ gsettings set org.gnome.desktop.sound allow-volume-above-100-percent true
```

Alternatively, install the extension [volume mixer](https://extensions.gnome.org/extension/858/volume-mixer/). Then use the mouse to scroll above the volume icon in the top panel to increase the volume above and beyond 100%.

Or, open GNOME Tweaks and toggle *General > Over-Amplification*.

## Adjust volume in smaller steps

By default, pressing the keyboard's volume keys adjusts the volume by 6%. If smaller steps are desired, holding `Shift` while pressing the volume keys adjusts the volume in 2% steps.

Also, as of GNOME 3.36, it is now possible to directly adjust the volume step via a dconf setting. For example, to set the volume step to 2% execute the following:

```
$ gsettings set org.gnome.settings-daemon.plugins.media-keys volume-step 2
```

## Show volume sound percentage next to top panel icon

Install the extension [sound percentage](https://github.com/maoschanz/sound-percentage-gs-extension) to display the current output volume level next to the sound icon in the top panel.

## Launch on discrete GPU

Install [switcheroo-control](https://archlinux.org/packages/?name=switcheroo-control) or [switcheroo-control-git](https://aur.archlinux.org/packages/switcheroo-control-git/) (AUR) and [start/enable](../Help/Reading.md#control-of-systemd-units) `switcheroo-control.service`.

## Window list

If you like having a tasks list on the bottom but dislike the default black color of this extension, first copy its directory:

```
$ cp -r /usr/share/gnome-shell/extensions/window-list@gnome-shell-extensions.gcampax.github.com/ ~/.local/share/gnome-shell/extensions/
```

Then edit the CSS to your liking. For example, to make the window list transparent, edit `stylesheet.css` as follows:

```
.bottom-panel {
  background: transparent;
}
...
.window-button > StWidget,
.window-picker-toggle > StWidget {
  color: #bbb;
  background-color: transparent;
  ...
```

## Navigation

To mimic the behavior of Windows when switching between windows, first disable the default which restricts the window switching to those in the current workspace:

```
$ gsettings set org.gnome.shell.app-switcher current-workspace-only false
```

then, bind `Alt+Tab` and `Alt+Shift+Tab` to switch between windows, and not applications:

```
$ gsettings set org.gnome.desktop.wm.keybindings switch-windows "['<Alt>Tab']"
$ gsettings set org.gnome.desktop.wm.keybindings switch-windows-backward "['<Shift><Alt>Tab']"
```

additionally, one can rebind the switching between applications (this example uses `Super` instead of the default `Alt`):

```
$ gsettings set org.gnome.desktop.wm.keybindings switch-applications "['<Super>Tab']"
$ gsettings set org.gnome.desktop.wm.keybindings switch-applications-backward "['<Shift><Super>Tab']"
```

## Image Viewer

[Install](../Help/Reading.md#installation-of-packages) [libheif](https://archlinux.org/packages/?name=libheif) to add support for HEIC image file format install \`libheif\`. Image Viewer uses \`gdk-pixbuf2\` library which lists \`libheif\` as one of the optional dependencies.

## Dconf (gsettings) database stored as a text-based file

By default, dconf stores its configuration in a binary database blob located at `$XDG_CONFIG_HOME/dconf/user`. A *dconf profile* configuration may override this default if your home directories are stored in NFS, you keep dotfiles in version control, or other reasons. See [dconf(7) § PROFILES](https://man.archlinux.org/man/dconf.7#PROFILES) for details on creating and using profiles.

Before changing the system-wide default, dump each user's existing dconf database to a text-based *keyfile* named `user.txt`. It does not appear to be possible to use a different extension. Assuming the default for `XDG_CONFIG_HOME`, that may be done with this command:

```
$ dconf dump / > ~/.config/dconf/user.txt
```

Once done, create the default dconf profile as root.

`/etc/dconf/profile/user`
```
service-db:keyfile/user
```

Log out and back in again and verify that changing dconf settings alters the text-based `user.txt` but not the old binary `user` file before deleting the binary database.

This setting should incur some minimal extra resource usage. Dconf still uses a binary database in the temporary `XDG_RUNTIME_DIR` directory, but it must recreate it at desktop startup. It must also keep `user.txt` up to date, and monitor the text file for changes as well.
