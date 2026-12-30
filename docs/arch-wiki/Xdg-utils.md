---
title: "xdg-utils"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Xdg-utils"
license: "GFDL-1.3-or-later"
categories: ["Freedesktop.org"]
revision: 860687
updated: "2026-01-10"
---

# xdg-utils

[xdg-utils](https://www.freedesktop.org/wiki/Software/xdg-utils/) provides the official utilities for managing [XDG MIME Applications](XDG_MIME_Applications.md).

- [xdg-desktop-menu(1)](https://man.archlinux.org/man/xdg-desktop-menu.1) - Install desktop menu items
- [xdg-desktop-icon(1)](https://man.archlinux.org/man/xdg-desktop-icon.1) - copies [desktop entries](Desktop_entries.md) to the user's desktop
- [xdg-email(1)](https://man.archlinux.org/man/xdg-email.1) - Compose a new email in the user's preferred email client, potentially with subject and other info filled in
- [xdg-icon-resource(1)](https://man.archlinux.org/man/xdg-icon-resource.1) - Install icon resources
- [xdg-mime(1)](https://man.archlinux.org/man/xdg-mime.1) - Query and install MIME types and associations
- [xdg-open(1)](https://man.archlinux.org/man/xdg-open.1) - Open a file or URI in the user's preferred application
- [xdg-screensaver(1)](https://man.archlinux.org/man/xdg-screensaver.1) - Enable, disable, or suspend the screensaver
- [xdg-settings(1)](https://man.archlinux.org/man/xdg-settings.1) - Get or set the default web browser and URL handlers

## Installation

[Install](Help/Reading.md#installation-of-packages) the [xdg-utils](https://archlinux.org/packages/?name=xdg-utils) package.

## Usage

### Environment variables

> **Note:** A normally functioning desktop environment should automatically set these variables. This section is only necessary for understanding how *xdg-utils* works, i.e. for troubleshooting purposes.

*xdg-utils* attempts to integrate with your [desktop environment](Desktop_environment.md) by invoking the specialized programs it provides, where applicable. The evaluation of the current environment is as follows [\[1\]](https://gitlab.freedesktop.org/xdg/xdg-utils/-/blob/d11b33ec7f24cfb1546f6b459611d440013bdc72/scripts/xdg-utils-common.in#L270-L364):

- If the standardized [XDG_CURRENT_DESKTOP](Environment_variables.md#examples) environment variable is set to a recognized desktop environment, the corresponding value is used.
- If any classic fallbacks or environment-specific variables, such as KDE's `KDE_FULL_SESSION`, are present, then the corresponding value is used.
- If the legacy [DESKTOP_SESSION](Environment_variables.md#examples) environment variable is set to a recognized desktop environment, the corresponding value is used.

During this process, if any match is found, the [DE](Environment_variables.md#examples) variable is internally overwritten with the detected desktop environment's normalized value. Hence, `DE` is both a legacy environment variable, and an internal state variable for *xdg-utils*. As an example, if `XDG_CURRENT_DESKTOP` is `KDE`, *xdg-utils* will internally set `DE` to `kde`. If no match is found, then any pre-existing `DE` value will be used, in such a way that `XDG_CURRENT_DESKTOP=KDE` is equivalent to `XDG_CURRENT_DESKTOP` being unset, and having `DE=kde`. This implementation detail is worth noting because it has the consequence that **a pre-set `DE` is ignored if a desktop environment is otherwise detected**.

Values of the variables that *xdg-utils* recognizes are:

| Desktop Environment | `XDG_CURRENT_DESKTOP` | `DE` | `DESKTOP_SESSION` |
|---|---|---|---|
| – | `X-Generic`¹ | `generic` | – |
| [Cinnamon](Cinnamon.md) | `Cinnamon`, `X-Cinnamon` | `cinnamon` | – |
| [Deepin](Deepin_Desktop_Environment.md) | `Deepin`, `DEEPIN`, `deepin`¹ | `deepin` | – |
| [Enlightenment](Enlightenment.md) | `ENLIGHTENMENT`¹ | `enlightenment` | – |
| [GNOME](GNOME.md) | `GNOME`² | `gnome` | `gnome` |
| [GNOME Flashback](GNOME/Flashback.md) | `GNOME-Flashback`, `GNOME-Flashback:GNOME`² | `gnome` | `gnome` |
| [KDE Plasma](KDE/installation.md#plasma) | `KDE` | `kde` | – |
| [LXDE](LXDE.md) | `LXDE` | `lxde` | `LXDE` |
| [LXQt](LXQt.md) | `LXQt` | `lxqt` | – |
| [MATE](MATE.md) | `MATE` | `mate` | `mate` |
| [Xfce](Xfce.md) | `XFCE` | `xfce` | `xfce`, `xfce4`, `Xfce Session` |

1. This is not an environment [registered with freedesktop.org](https://specifications.freedesktop.org/menu-spec/latest/onlyshowin-registry.html).
2. GNOME variations, including the *GNOME Classic* mode, are all regarded as the same by *xdg-utils*.

Note that this is only a list of what the scripts provided by [xdg-utils](https://archlinux.org/packages/?name=xdg-utils) are capable of *detecting*. The scripts will still perform generic, environment-agnostic actions under the following conditions:

- The generic routine was asked for, via `XDG_CURRENT_DESKTOP=X-Generic` or `DE=generic`.
- Environment detection failed. All relevant environment variables were unrecognized or unset, and the classic fallbacks did not reveal anything.
- Environment-specific actions were performed, but failed, e.g. due to a missing program.

### xdg-mime

[xdg-mime(1)](https://man.archlinux.org/man/xdg-mime.1) is a script for directly querying and modifying default MIME applications. It is used within other scripts, such as *xdg-open*, and is also a useful troubleshooting tool.

Determine a file's MIME type:

`$ xdg-mime query filetype photo.jpeg`
```
image/jpeg
```

Determine the default application for a MIME type:

`$ xdg-mime query default image/jpeg`
```
gimp.desktop
```

Change the default application for a MIME type:

```
$ xdg-mime default feh.desktop image/jpeg
```

To set a file manager as the default file manager (for ex -Thunar) type:

```
$ xdg-mime default thunar.desktop inode/directory
```

Debug default application for MIME type:

`$ env XDG_UTILS_DEBUG_LEVEL=10 xdg-mime query default text/html`
```
Checking /home/user/.config/mimeapps.list
Checking /home/user/.local/share/applications/defaults.list and /home/user/.local/share/applications/mimeinfo.cache
Checking /usr/local/share/applications/defaults.list and /usr/local/share/applications/mimeinfo.cache
Checking /usr/share/applications/defaults.list and /usr/share/applications/mimeinfo.cache
qutebrowser.desktop
```

When it is necessary to determine the MIME type of a file, *xdg-mime* attempts to use the right program for the desktop environment:

| Desktop Environment | Program | Package |
|---|---|---|
| [Cinnamon](Cinnamon.md) | `gio` | [glib2](https://archlinux.org/packages/?name=glib2) |
| [GNOME](GNOME.md) | `gio` | [glib2](https://archlinux.org/packages/?name=glib2) |
| [GNOME Flashback](GNOME/Flashback.md) | `gio` | [glib2](https://archlinux.org/packages/?name=glib2) |
| [LXDE](LXDE.md) | `gio` | [glib2](https://archlinux.org/packages/?name=glib2) |
| [MATE](MATE.md) | `gio` | [glib2](https://archlinux.org/packages/?name=glib2) |
| [Xfce](Xfce.md) | `gio` | [glib2](https://archlinux.org/packages/?name=glib2) |
| [Deepin](Deepin_Desktop_Environment.md) | – | – |
| [Enlightenment](Enlightenment.md) | – | – |
| [LXQt](LXQt.md) | – | – |
| [KDE Plasma](KDE/installation.md#plasma) | `kmimetypefinder` | [kde-cli-tools](https://archlinux.org/packages/?name=kde-cli-tools) |

In the generic case, *xdg-mime* will:

- Delegate to [mimetype](Default_applications.md#perl-file-mimeinfo) if present. Requires the [perl-file-mimeinfo](https://archlinux.org/packages/?name=perl-file-mimeinfo) package to be [installed](Help/Reading.md#installation-of-packages).
- Delegate to [file](https://archlinux.org/packages/?name=file) if present.

### xdg-open

[xdg-open(1)](https://man.archlinux.org/man/xdg-open.1) is a [resource opener](Default_applications.md#resource-openers) used by many applications, implementing the XDG MIME Applications standard while integrating with the system's desktop environment as much as possible.

If a desktop environment was detected, its provided handler will be invoked [\[2\]](https://gitlab.freedesktop.org/xdg/xdg-utils/-/blob/master/scripts/xdg-open.in):

| Desktop Environment | Program | Package |
|---|---|---|
| [Cinnamon](Cinnamon.md) | `gio` | [glib2](https://archlinux.org/packages/?name=glib2) |
| [GNOME](GNOME.md) | `gio` | [glib2](https://archlinux.org/packages/?name=glib2) |
| [GNOME Flashback](GNOME/Flashback.md) | `gio` | [glib2](https://archlinux.org/packages/?name=glib2) |
| [MATE](MATE.md) | `gio` | [glib2](https://archlinux.org/packages/?name=glib2) |
| [Deepin](Deepin_Desktop_Environment.md) | `dde-open` | [deepin-api](https://archlinux.org/packages/?name=deepin-api) |
| [Enlightenment](Enlightenment.md) | `enlightenment_open` | [enlightenment](https://archlinux.org/packages/?name=enlightenment) |
| [KDE Plasma](KDE/installation.md#plasma) | `kde-open`¹ | [kde-cli-tools](https://archlinux.org/packages/?name=kde-cli-tools) |
| [LXDE](LXDE.md) | `pcmanfm` | [pcmanfm](https://archlinux.org/packages/?name=pcmanfm) |
| [LXQt](LXQt.md) | – | – |
| [Xfce](Xfce.md) | `exo-open`² | [exo](https://archlinux.org/packages/?name=exo) |

1. If `KDE_SESSION_VERSION` is unset, then `kfmclient` from [konqueror](https://archlinux.org/packages/?name=konqueror) will be used instead. KDE Plasma should set this variable under any condition, though.
2. `gio` from [glib2](https://archlinux.org/packages/?name=glib2) will also be tried.

In the generic case, *xdg-open* will:

- Query [#xdg-mime](Xdg-utils.md#xdg-mime) for the default desktop entry associated with the resource, parse the desktop entry, and execute its command.
- Delegate to [run-mailcap](Default_applications.md#run-mailcap) if present. Requires the [run-mailcap](https://aur.archlinux.org/packages/run-mailcap/) (AUR) package to be [installed](Help/Reading.md#installation-of-packages).
- Delegate to [mimeopen](Default_applications.md#perl-file-mimeinfo) if present. Requires the [perl-file-mimeinfo](https://archlinux.org/packages/?name=perl-file-mimeinfo) package to be [installed](Help/Reading.md#installation-of-packages).

> **Tip:** To see which backend *xdg-open* will use, set `XDG_UTILS_DEBUG_LEVEL=3`.

Since *xdg-mime* relies on [perl-file-mimeinfo](https://archlinux.org/packages/?name=perl-file-mimeinfo) package to implement the [XDG MIME Applications](XDG_MIME_Applications.md) standard, if you are not using a desktop environment, you should either [install](Help/Reading.md#installation-of-packages) [perl-file-mimeinfo](https://archlinux.org/packages/?name=perl-file-mimeinfo), or consider a different [resource opener](Default_applications.md#resource-openers).

### xdg-settings

See [xdg-settings(1)](https://man.archlinux.org/man/xdg-settings.1).

Shortcut to open all web MIME types with a single application:

```
$ xdg-settings set default-web-browser firefox.desktop
```

Shortcut for setting the default application for a URL scheme:

```
$ xdg-settings set default-url-scheme-handler irc xchat.desktop
```

## Tips and tricks

### URL scheme handlers

To set the default application for a URL scheme you may also need to change the default application for the `x-scheme-handler/*` MIME types:

```
$ xdg-mime default firefox.desktop x-scheme-handler/https x-scheme-handler/http
```
