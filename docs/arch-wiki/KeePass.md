---
title: "KeePass"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/KeePass"
license: "GFDL-1.3-or-later"
aliases: ["KeePassXC"]
categories: ["Password managers"]
revision: 888540
updated: "2026-10-22"
---

# KeePass

KeePass is an encrypted password database format. It is an alternative to online password managers and is supported on all major platforms.

There are two versions of the format: *KeePass 1.x (Classic)* and *KeePass 2.x*

## Installation

There are three major implementations of KeePass available in the official repositories:

- **[KeePass](https://en.wikipedia.org/wiki/KeePass)** — A cross-platform ([mono](Mono.md) based) password manager that has under [X11](Xorg.md) autotype and clipboard support when respectively [xdotool](https://archlinux.org/packages/?name=xdotool) and [xsel](https://archlinux.org/packages/?name=xsel) are installed. It lets you import [many formats](https://keepass.info/help/base/importexport.html) and has [many plugins](https://keepass.info/plugins.html).
  <https://keepass.info> || [keepass](https://archlinux.org/packages/?name=keepass)

- **[KeePassXC](https://en.wikipedia.org/wiki/KeePassXC)** — Fork of KeePassX that is actively maintained and has additional features like browser integration, support for SSH agent, secret service, Yubikey, finger-print reader, TOTP generator and KeeShare. Also provides a CLI through `keepassxc-cli`.
  <https://keepassxc.org> || [keepassxc](https://archlinux.org/packages/?name=keepassxc)

- **[secrets](https://archlinux.org/packages/?name=secrets)** — A modern GNOME password manager built on top of KeePass.
  <https://gitlab.gnome.org/World/secrets/> || [secrets](https://archlinux.org/packages/?name=secrets)

Other lesser-known alternatives can be found in the AUR:

- **keepassc** — A curses-based password manager compatible to KeePass v.1.x and KeePassX. It uses `xsel` for clipboard functions.
  <https://raymontag.github.io/keepassc/> || [keepassc](https://aur.archlinux.org/packages/keepassc/) (AUR)

- **kpcli** — A command line interface for KeePass database files `*.kdb` or `*.kdbx`.
  <https://sourceforge.net/projects/kpcli/> || [kpcli](https://aur.archlinux.org/packages/kpcli/) (AUR)

- **keepmenu** — Dmenu/Rofi frontend for Keepass database files.
  <https://github.com/firecat53/keepmenu> || [keepmenu](https://aur.archlinux.org/packages/keepmenu/) (AUR)

- **AuthPass** — KeePass compatible password manager based on Flutter. Comes with default sync suport for Gdrive, Dropbox, and WebDav.
  <https://authpass.app> || [authpass-bin](https://aur.archlinux.org/packages/authpass-bin/) (AUR)

- **keeweb** — A web app (online / Electron) compatible with KeePass 2.x. KeeWeb comes with default Sync support for major cloud services, Gdrive, Onedrive, Dropbox etc. No active development since release of 1.18.7 on July 18th 2021.
  <https://keeweb.info> || [keeweb](https://aur.archlinux.org/packages/keeweb/) (AUR) [nextcloud-app-keeweb](https://aur.archlinux.org/packages/nextcloud-app-keeweb/) (AUR) [keeweb-desktop-bin](https://aur.archlinux.org/packages/keeweb-desktop-bin/) (AUR)

- **[KeePassX](https://en.wikipedia.org/wiki/KeePassX)** — Started as a Linux port of KeePass. [keepassx2](https://aur.archlinux.org/packages/keepassx2/) (AUR) uses the KeePass 2.x format, but can import 1.x databases. It also lets you import PwManager and KWallet XML databases. It does not support plugins. [\[1\]](https://www.keepassx.org/faq) No active development since 2016. [\[2\]](https://dev.keepassx.org/projects/keepassx/repository/revisions)
  <https://www.keepassx.org/> || [keepassx](https://aur.archlinux.org/packages/keepassx/) (AUR) [keepassx2](https://aur.archlinux.org/packages/keepassx2/) (AUR)

## Integration

Many [plugins and extensions](https://keepass.info/plugins.html) are available for integrating KeePass to other software. KeePassX and KeePassXC do not have a plugin interface, but KeePassXC has various integrations built-in.

### Plugin installation in KeePass

KeePass is by default installed at `/usr/share/keepass/`. Copy `plugin.plgx` to a plugins sub-directory under the KeePass installation directory as demonstrated below:

```
# mkdir /usr/share/keepass/plugins
# cp plugin.plgx /usr/share/keepass/plugins
```

### Browser integration

#### keepassxc-browser for KeePassXC

[keepassxc-browser](https://github.com/keepassxreboot/keepassxc-browser) is the browser extension of KeePassXC’s built-in browser integration using native-messaging and transport encryption using libsodium. It was developed to replace KeePassHTTP, as KeePassHTTP’s protocol has fundamental security problems.

The developers provide the browser extension on

- [Firefox Add-ons](https://addons.mozilla.org/firefox/addon/keepassxc-browser/) (for [Firefox](Firefox.md) and [Tor Browser](Tor.md)) and
- in the [chrome web store](https://chrome.google.com/webstore/detail/keepassxc-browser/oboonakemofpalcgghocfoadofidjkkk) (for [Chromium](Chromium.md), [Google Chrome](Chromium.md), [Vivaldi](Vivaldi.md) and [Brave](List_of_applications/Internet/web-browsers.md#privacy-focused-chromium-spin-offs)).

Support for Firefox and Chromium forks is available. For [librewolf](https://archlinux.org/packages/?name=librewolf), open KeePassXC, go to *Tools* > *Settings* > *Browser Integration* > *Advanced* > *Config Location:*, and add `~/.librewolf/native-messaging-hosts`.

The [source code and an explanation how it works](https://github.com/keepassxreboot/keepassxc-browser) can be found on GitHub, the KeePassXC developers provide a [configuration guide](https://keepassxc.org/docs/KeePassXC_GettingStarted.html#_configure_keepassxc_browser) on their website.

#### KeePassRPC and Kee

[Kee](https://www.kee.pm/) ([GitHub repo](https://github.com/kee-org/browser-addon)) is a browser extension for [Firefox](Firefox.md) and [Chromium](Chromium.md) which integrates KeePass through [KeePassRPC](https://github.com/kee-org/keepassrpc), a KeePass plugin from the same developers.

The KeePass plugin is available from [GitHub](https://github.com/kee-org/keepassrpc/releases) or from the AUR ([keepass-plugin-rpc](https://aur.archlinux.org/packages/keepass-plugin-rpc/) (AUR)).

The browser extension can be found on [GitHub](https://github.com/kee-org/browser-addon/releases), [Firefox Add-ons](https://addons.mozilla.org/firefox/addon/keefox/) and the [chrome web store](https://chrome.google.com/webstore/detail/kee-password-manager/mmhlniccooihdimnnjhamobppdhaolme).

#### Via autotype feature

An alternative to having a direct channel between browser and KeePass(XC) is using the autotype feature.

To enable the autotype feature on Wayland, force KeePass(XC) to fallback to X11. [Edit](Help/Reading.md#append-add-create-edit) `/usr/share/applications/org.keepassxc.KeePassXC.desktop` and change the value of `Exec` to `keepassxc -platform xcb`. Alternatively, set the `QT_QPA_PLATFORM=xcb` [environment variable](Environment_variables.md) before launching KeePassXC. However, native Wayland applications will not work with autotype. For example, autotype works when running Firefox without Wayland, but not with.

There are browser extensions which support this way by putting the page URL into the window name:

- [KeePass Helper](https://addons.mozilla.org/firefox/addon/keepass-helper-url-in-title/) or [TitleURL](https://addons.mozilla.org/firefox/addon/url-in-title/) for [Firefox](Firefox.md)
- [URL in title](https://chrome.google.com/webstore/detail/url-in-title/ignpacbgnbnkaiooknalneoeladjnfgb) for [Chromium](Chromium.md)

> **Warning:** Auto typing has its own risks and limitations, therefore check the technical documentation of the password safe you are using: [KeePass](https://keepass.info/help/base/faq_tech.html#autotypelog), [KeePassXC](https://keepassxc.org/docs/#faq-autotype).

### Yubikey

[YubiKey](YubiKey.md) can be integrated with KeePass thanks to contributors of KeePass plugins. KeepassXC provides built-in support for Yubikey Challenge-Response without plugins.

#### Configuration with KeePass

For an explanation of the configuration options, see <https://keepass.info/help/kb/yubikey.html>.

1. StaticPassword

   Configure one of Yubikey slots to store static password. You can make the password as strong as 65 characters (64 characters with leading "!"). This password can then be used as master password for your KeePass database.
2. One-time passwords (OATH-HOTP)
   1. Download plugin from KeePass website: <https://keepass.info/plugins.html#otpkeyprov>
   2. Setup the [Yubikey OATH-HOTP slot](YubiKey.md#otp-slot-implementation) (program the same, if a backup Yubikey is used)
   3. In advanced mode untick *OATH Token Identifier*
   4. In KeePass additional option will show up under *Key file / provider* called *One-Time Passwords (OATH HOTP)*
   5. Copy secret, key length (6 or 8), and counter you set
   6. You may need to setup *Look-ahead count* option to something greater than 0, please see [this thread](https://forum.yubico.com/viewtopicf146.html?f=16&t=1120) for more information
   7. See [this video](https://vimeo.com/94352853) for more help
3. Challenge-Response (HMAC-SHA1)
   1. Get the plugin from AUR: [keepass-plugin-keechallenge](https://aur.archlinux.org/packages/keepass-plugin-keechallenge/) (AUR)
   2. In KeePass additional option will show up under *Key file / provider* called *Yubikey challenge-response*
   3. Plugin assumes slot 2 is used

### SSH agent

KeePassXC offers SSH agent support, a similar feature is also available for KeePass using the [KeeAgent](https://lechnology.com/software/keeagent/) plugin.

The feature allows to store SSH keys in KeePass databases, KeePassXC/KeeAgent acts as OpenSSH Client and dynamically adds and removes the key to the Agent.

The feature in KeePassXC is documented in its [FAQ](https://keepassxc.org/docs/#faq-ssh-agent-how). First configure [SSH agent](SSH_keys.md#ssh-agents) to start on login and make sure the `SSH_AUTH_SOCK` variable is set. Then logout and log back in. Now, in KeePassXC settings, enable SSH agent integration. The `SSH_AUTH_SOCK` value exposed in the UI should correspond to what you configured earlier.

> **Note:** The [SSH agent emulation of *gpg-agent*](GnuPG/gpg-agent.md#ssh-agent) does not support removing keys from the agent on demand using `ssh-add -d` or `ssh-add -D`, therefore KeePassXC/KeeAgent cannot remove them when locking the database. [\[3\]](https://github.com/keepassxreboot/keepassxc/issues/2029#issuecomment-395933402) [\[4\]](https://unix.stackexchange.com/questions/185393/gpg-agent-doesnt-remove-my-ssh-key-from-the-keyring)

### Secret Service

KeePassXC contains a [Freedesktop.org Secret Service](https://specifications.freedesktop.org/secret-service-spec/latest/) integration. It will allow external applications to use KeePassXC as an encrypted database (*a.k.a.* as a vault, wallet, or keyring) to store user credentials (*e.g.*, messaging applications, games).

It can be enabled by going into the settings (under the *Tools* menu), and selecting which group(s) you want to share (**for each database**, open *Database > Database Settings...*, then go to the *Secret Service Integration* tab).

KeePassXC will refuse to enable its integration if it detects that another program (such as [GNOME/Keyring](GNOME/Keyring.md)) is already providing that service. You should first stop that program (for example, by [stopping](Help/Reading.md#control-of-systemd-units) `gnome-keyring-daemon.service` [user unit](Systemd/User.md) for [gnome-keyring](https://archlinux.org/packages/?name=gnome-keyring)). Note that you will likely want to disable the program permanently, otherwise KeePassXC's integration will fail on the next reboot (for example, by [disabling](Help/Reading.md#control-of-systemd-units) the `gnome-keyring-daemon.socket` of a [systemd/User](Systemd/User.md) for [gnome-keyring](https://archlinux.org/packages/?name=gnome-keyring)).

> **Tip:** To avoid confirmation of every access to the database by other applications, but transparently allow the access like GNOME Keyring or KDE Keyring, you can go to *Tools > Secret Service Integration* and uncheck the two *Confirm when \[...\]* checkboxes.

An application that requests access to the database will connect to KeePassXC through [D-Bus](D-Bus.md), where KeePassXC will be "seen" just as [GNOME libsecret](https://wiki.gnome.org/Projects/Libsecret) by the application. The database that will be exposed can be stored anywhere on the disk, just like any other KeePassXC database, and the master password of this database will be the one to type when applications will want to retrieve a credential in the future.

> **Tip:** Note that if an application tries to access the KeePassXC database while it is not already created, the process can appear to "freeze" for one or two minutes because of a timeout, but then a pop-up for database creation will appear.

> **Warning:** Note that an application (*e.g.* Tutanota using Chromium and Electron as backend) can fail to access Chromium's Safe Storage if the KeePassXC database is not already opened manually by the user or using the D-Bus autostart file.

#### Autostart

KeePassXC will not be automatically started when an application requests secrets, which may cause them to break. [A D-Bus auto-start file](https://github.com/keepassxreboot/keepassxc/discussions/9009) can be [created](Help/Reading.md#append-add-create-edit):

`${XDG_DATA_HOME:-$HOME/.local/share}/dbus-1/services/org.freedesktop.secrets.service`
```
[D-BUS Service]
Name=org.freedesktop.secrets
Exec=/usr/bin/keepassxc
```

> **Tip:** The above will only apply to the user the commands are executed as. To apply the fix to *all* users, create the file as root in `/usr/local/share`.

> **Warning:** Remember to delete this file if uninstalling [keepassxc](https://archlinux.org/packages/?name=keepassxc). Otherwise, other applications may be unable to provide the Secret Service.

## Tips and tricks

### Disable your clipboard manager

If you are an avid user of clipboard managers, you may need to disable your clipboard manager before you launch Keepass and then re-start your clipboard manager afterwards.

KeePassXC implementations has the option to auto-clear the clipboard manager after an amount of time, enough to paste copied items.

> **Tip:** Some advanced clipboard managers like CopyQ have the option to ignore input from specified applications.

### Dark theme

To enable the dark theme for KeePass, install [keepass-keetheme](https://aur.archlinux.org/packages/keepass-keetheme/) (AUR). After installation, the plugin will get compiled upon starting KeePass. It can then be activated via *Tools > Dark Theme*, or by pressing `Ctrl+t`.

### Synchronization

Without using specialized plugin, a KeePass database is well-suited to be synchronized through [Syncthing](Syncthing.md). On conflicts, some applications provides a way to resolve them, such as the *Merge from database* feature of KeePassXC.

## Troubleshooting

### Greyed-out options

Some options like *Start minimized and locked* may appear greyed-out. According to a discussion on [SourceForge](https://sourceforge.net/p/keepass/discussion/329220/thread/5a14d949/), since version 2.31, KeePass has disabled two options because of their [broken behaviors](https://sourceforge.net/p/keepass/bugs/1418/) on Mono.

To force these features to be enabled, launch KeePass with the `-wa-disable:1418` argument.

### Wrongly scaled tray icons

In some [desktop environments](Desktop_environment.md), the tray icon of KeePass may appear too big or too small due to Mono's bug, according to a bug report on [SourceForge](https://sourceforge.net/p/keepass/bugs/1733/#925e).

[Keebuntu](https://github.com/dlech/Keebuntu/) contains three plugins to provide desktop integration:

- [keepass2-plugin-tray-icon](https://aur.archlinux.org/packages/keepass2-plugin-tray-icon/) (AUR): For [Cinnamon](Cinnamon.md) and [MATE](MATE.md);
- [keepass-plugin-statusnotifier-git](https://aur.archlinux.org/packages/keepass-plugin-statusnotifier-git/) (AUR): For [Plasma](KDE/installation.md#plasma) and [GNOME](GNOME.md) with [gnome-shell-extension-appindicator](https://archlinux.org/packages/?name=gnome-shell-extension-appindicator);
- [keepass2-plugin-launcher](https://github.com/dlech/Keebuntu/#launcher-quicklist): For the [plank](https://archlinux.org/packages/?name=plank) dock.

After installing one of these plugins, it is sometimes necessary to hide the original tray icon to prevent duplicate icons in the system tray.

### Secret Service Integration

First, check that the group under which your passwords are stored is exposed; the *Tools > Settings* menu contains a list of groups enabled for each database. If a database isn't exposing the proper group, select its tab, open *Database > Database Settings...*, then select the group in the *Secret Service Integration* tab).

Note that [merging a database can cause it to stop exposing any groups](https://github.com/keepassxreboot/keepassxc/issues/9371).

## See also

- [List of applications/Security#Password managers](List_of_applications/Security.md#password-managers)
