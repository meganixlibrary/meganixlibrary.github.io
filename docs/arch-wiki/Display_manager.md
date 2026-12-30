---
title: "Display manager"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Display_manager"
license: "GFDL-1.3-or-later"
aliases: ["Display Manager", "Login manager"]
categories: ["Graphical user interfaces", "Lists of software"]
revision: 888081
updated: "2026-10-16"
---

# Display manager

**Related articles**

- [Start X at login](Xinit.md#autostart-x-at-login)

A [display manager](https://en.wikipedia.org/wiki/X_display_manager_%28program_type%29), or login manager, is typically a graphical user interface that is displayed at the end of the boot process in place of the default shell. There are various implementations of display managers, just as there are various types of [window managers](Window_manager.md) and [desktop environments](Desktop_environment.md). There is usually a certain amount of customization and themeability available with each one.

## List of display managers

### Console

- **[CDM](CDM.md)** — Login manager written in Bash.
  <https://github.com/evertiro/cdm> || [cdm](https://aur.archlinux.org/packages/cdm/) (AUR)

- **[Console TDM](Console_TDM.md)** — Extension for *xinit* written in pure Bash.
  <https://github.com/dopsi/console-tdm> || [console-tdm](https://aur.archlinux.org/packages/console-tdm/) (AUR)

- **emptty** — Simple CLI Display Manager on TTY with X and Wayland support written in Go.
  <https://github.com/tvrzna/emptty/> || [emptty](https://archlinux.org/packages/?name=emptty)

- **Lemurs** — TUI display manager for Linux, written in Rust. Supports X, Wayland and TTY shell sessions.
  <https://github.com/coastalwhite/lemurs> || [lemurs](https://archlinux.org/packages/?name=lemurs)

- **lidm** — A fully colorful customizable TUI display manager made in C.
  <https://github.com/javalsai/lidm> || [lidm](https://aur.archlinux.org/packages/lidm/) (AUR)

- **loginx** — A getty/login/xinit combination with a friendly curses UI.
  <https://sourceforge.net/projects/loginx/> || [loginx](https://aur.archlinux.org/packages/loginx/) (AUR)

- **[Ly](Ly.md)** — TUI (ncurses-like) display manager for Linux and BSD. Supports X and Wayland sessions.
  <https://codeberg.org/fairyglade/ly> || [ly](https://archlinux.org/packages/?name=ly)

- **nodm** — Display manager for automatic logins. Discontinued since 2017.
  <https://github.com/spanezz/nodm> || [nodm](https://archlinux.org/packages/?name=nodm)

- **tbsm** — A Bash session or application launcher. Supports X and Wayland sessions.
  <https://loh-tar.github.io/tbsm/> || [tbsm](https://aur.archlinux.org/packages/tbsm/) (AUR)

### Graphical

- **[atrium](Atrium.md)** — Wayland display manager designed around multiseat support.
  <https://github.com/kavau/atrium> || [atrium](https://aur.archlinux.org/packages/atrium/) (AUR)

- **[Entrance](Enlightenment.md#entrance)** — [Enlightenment](Enlightenment.md) display manager. Highly experimental. Development is currently semi-active.
  <https://github.com/wltjr/entrance> || [entrance-git](https://aur.archlinux.org/packages/entrance-git/) (AUR)

- **[GDM](GDM.md)** — [GNOME](GNOME.md) display manager.
  <https://wiki.gnome.org/Projects/GDM> || [gdm](https://archlinux.org/packages/?name=gdm)

- **[LightDM](LightDM.md)** — Cross-desktop display manager, can use various front-ends written in any toolkit.
  <https://github.com/ubuntu/lightdm/> || [lightdm](https://archlinux.org/packages/?name=lightdm)

- **[LXDM](LXDM.md)** — [LXDE](LXDE.md) display manager. Can be used independent of the LXDE desktop environment.
  <https://sourceforge.net/projects/lxdm/> || [lxdm](https://archlinux.org/packages/?name=lxdm)

- **[Plasma Login Manager](Plasma_Login_Manager.md)** — [KDE Plasma](KDE/installation.md#plasma) display manager; designed to be a successor to SDDM.
  <https://invent.kde.org/plasma/plasma-login-manager/> || [plasma-login-manager](https://archlinux.org/packages/?name=plasma-login-manager)

- **[SDDM](SDDM.md)** — QML-based display manager and successor to KDM; recommended for [LXQt](LXQt.md).
  <https://github.com/sddm/sddm> || [sddm](https://archlinux.org/packages/?name=sddm)

- **[SLiM](SLiM.md)** — Lightweight and elegant graphical login solution. Resurrected in 2022, not fully compatible with systemd.
  <https://slim-fork.sourceforge.io/> || [slim](https://archlinux.org/packages/?name=slim)

- **[XDM](XDM.md)** — X display manager with support for XDMCP, host chooser.
  [xdm(8)](https://man.archlinux.org/man/xdm.8) || [xorg-xdm](https://archlinux.org/packages/?name=xorg-xdm)

- **WDM** — WINGs Display Manager, hasn't been updated since 2012.
  <https://github.com/raorn/wdm> || [wdm-crm-git](https://aur.archlinux.org/packages/wdm-crm-git/) (AUR)

### Login daemons

- **[greetd](Greetd.md)** — Login daemon which supports both console and graphical greeters.
  <https://git.sr.ht/~kennylevinsen/greetd> || [greetd](https://archlinux.org/packages/?name=greetd)

## Loading the display manager

To enable graphical login at boot, [enable](Help/Reading.md#control-of-systemd-units) the appropriate systemd service:

- atrium — `atrium.service`
- GDM — `gdm.service`
- LightDM — `lightdm.service`
- LXDM — `lxdm.service`
- Plasma Login Manager — `plasmalogin.service`
- SDDM — `sddm.service`
- SLiM — `slim.service`
- XDM — `xdm.service`
  - If [xdm-archlinux](https://archlinux.org/packages/?name=xdm-archlinux) is installed, enable `xdm-archlinux.service` instead.

If the default target to boot into is `graphical.target` then this should work out of the box. If not, you might have to reset a custom `default.target` symlink to point to the default `graphical.target`. See [systemd#Change default target to boot into](Systemd.md#change-default-target-to-boot-into).

After enabling the display manager's service a symlink `display-manager.service` should be set in `/etc/systemd/system/`. You may need to use `--force` to override old symlinks.

`$ file /etc/systemd/system/display-manager.service`
```
/etc/systemd/system/display-manager.service: symbolic link to /usr/lib/systemd/system/sddm.service
```

### Using systemd-logind

In order to check the status of your user session, you can use *loginctl*. All [polkit](Polkit.md) actions like suspending the system or mounting external drives will work out of the box.

```
$ loginctl show-session $XDG_SESSION_ID
```

## Session configuration

Many display managers read available sessions from `/usr/share/xsessions/` directory. It contains standard [desktop entry files](https://specifications.freedesktop.org/desktop-entry-spec/latest/) for each desktop environment or window manager. Some display managers use a separate `/usr/share/wayland-sessions/` to list [Wayland](Wayland.md)-specific sessions.

To add/remove entries to your display manager's session list, create/remove the *.desktop* files in `/usr/share/xsessions/` as desired. A typical *.desktop* file will look something like:

```
[Desktop Entry]
Name=Openbox
Comment=Log in using the Openbox window manager (without a session manager)
Exec=/usr/bin/openbox-session
TryExec=/usr/bin/openbox-session
Icon=openbox.png
Type=Application
```

### Run ~/.xinitrc as a session

Installing [xinit-xsession](https://aur.archlinux.org/packages/xinit-xsession/) (AUR) will provide an option to run your [xinitrc](Xinit.md#xinitrc) as a session. Simply set `xinitrc` as the session in your display manager's settings and make sure that the `~/.xinitrc` file is executable.

### Starting applications without a window manager

You can also launch an application without any decoration, desktop, or window management. For example, to launch [google-chrome](https://aur.archlinux.org/packages/google-chrome/) (AUR), create a `web-browser.desktop` file in `/usr/share/xsessions/` like this:

```
[Desktop Entry]
Name=Web Browser
Comment=Use a web browser as your session
Exec=/usr/bin/google-chrome --auto-launch-at-startup
TryExec=/usr/bin/google-chrome --auto-launch-at-startup
Icon=google-chrome
Type=Application
```

In this case, once you login, the application set with `Exec` will be launched immediately. When you close the application, you will be taken back to the login manager (same as logging out of a normal desktop environment or window manager).

It is important to remember that most graphical applications are not intended to be launched this way and you might have manual tweaking to do or limitations to live with (there is no window manager, so do not expect to be able to move or resize *any* windows, including dialogs; nonetheless, you might be able to set the window geometry in the application's configuration files).

See also [xinitrc#Starting applications without a window manager](Xinit.md#starting-applications-without-a-window-manager).

## Tips and tricks

### Autostarting

Most display managers source `/etc/xprofile`, `~/.xprofile` and `/etc/X11/xinit/xinitrc.d/`. For more details, see [xprofile](Xprofile.md).

### Set language for user session

For display managers that use [AccountsService](https://freedesktop.org/wiki/Software/AccountsService/) the [locale](Locale.md) for the user session can be set by editing:

`/var/lib/AccountsService/users/$USER`
```
[User]
Language=your_locale
```

where *your_locale* is a value such as `en_GB.UTF-8`.

Alternatively, you can achieve this using [D-Bus](D-Bus.md):

```
$ busctl call org.freedesktop.Accounts /org/freedesktop/Accounts/User$UID org.freedesktop.Accounts.User SetLanguage s your_locale
```

GNOME and KDE users can also set languages in GNOME or KDE settings.

Log out and then back in again for the changes to take effect.

### Unlock Gnome Keyring / KDE KWallet automatically on autologin with LUKS

> **This article or section needs expansion.** **Reason:** Does this feature apply to [sd-encrypt](Dm-crypt/System_configuration.md#using-systemd-cryptsetup-generator) only? (Discuss in [Talk:Display manager](https://wiki.archlinux.org/title/Talk:Display_manager))

[pam_systemd_loadkey(8)](https://man.archlinux.org/man/pam_systemd_loadkey.8) can be used to unlock a GNOME/Kwallet keyring, if the user password matches the LUKS passphrase of the system. For this to work, you need to enable autologin in the display manager.

## See also

- [Login managers: An introduction](https://kl.wtf/posts/2022/03/12/login-managers-an-introduction.html#pluggable-authentication-modules) - Discusses implementation of a login manager
