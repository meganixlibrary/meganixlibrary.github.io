---
title: "Electron"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Electron"
license: "GFDL-1.3-or-later"
categories: ["Frameworks"]
revision: 887554
updated: "2026-10-12"
---

# Electron

**Related articles**

- [Node.js](Node.js.md)
- [Electron package guidelines](https://wiki.archlinux.org/title/Electron_package_guidelines)

[Electron](https://www.electronjs.org/) is an application developed by GitHub to build cross platform desktop apps using web technologies. They are rendered using the Chromium browser engine and back end is using the Node.js runtime environment.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [electron](https://archlinux.org/packages/?name=electron) package for the latest version.

Some applications require older electron versions. You can install previous versions in parallel with latest. The corresponding packages are suffixed with version number, for example [electron30](https://aur.archlinux.org/packages/electron30/) (AUR).

## Tips and tricks

### Configuration files

The `electron` command reads command-line flags from `$XDG_CONFIG_HOME/electronXX-flags.conf` files, where *XX* is the Electron version, or falls back to `$XDG_CONFIG_HOME/electron-flags.conf` if the former is not present. ([`$XDG_CONFIG_HOME`](XDG_Base_Directory/specification.md#user-directories) defaults to `~/.config` if not set.)

> **Note:**
> - These configuration files are only read by the Arch-provided [electron](https://archlinux.org/packages/?name=electron); they do not work for packages that bundle their own build of Electron such as [slack-desktop](https://aur.archlinux.org/packages/slack-desktop/) (AUR). Sometimes alternatives exist such as [slack-electron](https://aur.archlinux.org/packages/slack-electron/) (AUR).
> - Some applications like [vesktop](https://aur.archlinux.org/packages/vesktop/) (AUR) may support setting per-application flags. For such applications, you can create a per-application flags file at `~/.config/application_name-flags.conf` where `application_name` is the name of the app you want to set flags for. For example, to set flags for [spotify](https://aur.archlinux.org/packages/spotify/) (AUR), add them inside `~/.config/spotify-flags.conf`.

Lines starting with a hash `#` are treated as comments and ignored, but other lines are passed as CLI arguments to the actual Electron binary, one per line (lines are not split on whitespace!), before the options passed to the `electron` command itself.

This can be useful, for example, to [#Enable Wayland](Electron.md#enable-wayland) globally.

Example:

`~/.config/electron-flags.conf`
```
--enable-features=WaylandWindowDecorations,AllowQt
# --ozone-platform-hint=wayland (removed in Electron 38)
--ozone-platform=wayland
# GTK4 works better on Wayland.
--gtk-version=4
```

### Determine the version of Electron an application uses

If installed through your package manager, you can [query the package's dependencies](https://wiki.archlinux.org/title/Pacman/Tips_and_tricks#Dependencies_of_a_package) to see if it depends on e.g. [electron38](https://aur.archlinux.org/packages/electron38/) (AUR), meaning it uses Electron 38. (If it depends on [electron](https://archlinux.org/packages/?name=electron): this package is designed to always provide the latest version of Electron; to learn which version this currently is, query that package's dependencies.)

It is also possible to determine the version of Electron from a running application by using its developer tools; see [\[1\]](https://stackoverflow.com/q/50345957).

### Secret Service API

Electron provides the [safestorage](https://www.electronjs.org/docs/latest/api/safe-storage#safestoragegetselectedstoragebackend-linux) API to interact with a keyring compatible with the [FreeDesktop.org's Secret Service API](https://specifications.freedesktop.org/secret-service-spec/latest/description.html). Example of supported keyrings are [GNOME/Keyring](GNOME/Keyring.md) through [GNOME libsecret](https://wiki.gnome.org/Projects/Libsecret), [KDE Wallet](KDE_Wallet.md) and [KeePass](KeePass.md).

The backend can be chosen on the command-line with the `--password-store` flag when running an Electron application. As an example, running `electron-desktop` (built with Electron) to interact with `libsecret` or KeePass:

```
$ electron-desktop --password-store="gnome-libsecret"
```

### Turn any website to application

Sometimes you need to use a specific web site, but use it as an application. With [webapp-manager](https://archlinux.org/packages/?name=webapp-manager) you can turn any website to an electron application.

> **Warning:** [nativefier](https://github.com/nativefier/nativefier) is deprecated and is not a recommended way to do this anymore! See [issue #1577](https://github.com/nativefier/nativefier/issues/1577).

### Enable Wayland

See [Wayland#Electron](Wayland.md#electron).

### Force X11

To force the app to run on the X11 (X Wayland) display server back-end instead of defaulting to native Wayland, use `--ozone-platform=X11` command line flag.

## Troubleshooting

Since Electron is based on [Chromium](Chromium.md), [Chromium#Troubleshooting](Chromium.md#troubleshooting) may help
