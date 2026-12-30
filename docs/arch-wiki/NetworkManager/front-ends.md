---
title: "NetworkManager: Front-ends"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/NetworkManager#Front-ends"
license: "GFDL-1.3-or-later"
categories: ["Network managers", "DHCP"]
revision: 889227
updated: "2026-10-31"
part_of: "NetworkManager.md"
---

# NetworkManager: Front-ends

To provide integration with a [desktop environment](../Desktop_environment.md), most users will want to install an applet. This not only provides easy access to network selection and configuration, but also provides the agent necessary for securely storing secrets. Various desktop environments have their own applet; otherwise, you can use [#nm-applet](front-ends.md#nm-applet).

## GNOME

[GNOME](../GNOME.md) has a built-in tool, accessible from the Network settings.

## KDE Plasma

[Install](../Help/Reading.md#installation-of-packages) the [plasma-nm](https://archlinux.org/packages/?name=plasma-nm) package. After that, add it to the KDE taskbar via the *Panel options > Add widgets > Networks* menu.

## nm-applet

[network-manager-applet](https://archlinux.org/packages/?name=network-manager-applet) is a GTK 3 front-end which works under Xorg environments with a systray.

To store connection secrets install and configure an application which implements the [Secret Service D-Bus API](https://specifications.freedesktop.org/secret-service-spec/latest/) such as [GNOME/Keyring](../GNOME/Keyring.md), [KDE Wallet](../KDE_Wallet.md), or [KeePassXC](../KeePass.md).

Be aware that after enabling the tick-box option `Make available to other users` for a connection, NetworkManager stores the password in plain-text, though the respective file is accessible only to root (or other users via `nm-applet`). See [#Encrypted network keyphrases](tips-and-tricks.md#encrypted-network-keyphrases).

In order to run `nm-applet` without a systray, you can use [trayer](https://aur.archlinux.org/packages/trayer/) (AUR) or [stalonetray](https://archlinux.org/packages/?name=stalonetray). For example, you can add a script like this one in your path:

`nmgui`
```
#!/bin/sh
nm-applet    2>&1 > /dev/null &
stalonetray  2>&1 > /dev/null
killall nm-applet
```

When you close the *stalonetray* window, it closes `nm-applet` too, so no extra memory is used once you are done with network settings.

The applet can show notifications for events such as connecting to or disconnecting from a Wi-Fi network. For these notifications to display, ensure that you have a notification server installed - see [Desktop notifications](../Desktop_notifications.md). If you use the applet without a notification server, you might see some messages in stdout/stderr, and the applet might hang. See [\[2\]](https://bugzilla.gnome.org/show_bug.cgi?id=788313).

In order to run `nm-applet` with such notifications disabled, start the applet with the following command:

```
$ nm-applet --no-agent
```

> **Tip:** `nm-applet` might be started automatically with a [autostart desktop file](../XDG_Autostart.md), to add the `--no-agent` option modify the Exec line there, i.e.
> ```
> Exec=nm-applet --no-agent
> ```

> **Warning:** On [i3](../I3.md), if nm-applet is started with the `--no-agent` option, it is not possible to connect to a new encrypted Wi-Fi network by clicking on the item list because no password input dialogue window will pop out. [journal](../Systemd/Journal.md) will show `no secrets: No agents were available for this request`.

### Appindicator

As of version 1.18.0 Appindicator support is [available](https://gitlab.archlinux.org/archlinux/packaging/packages/network-manager-applet/-/commit/527448fb2a87d85055f504f463dfe961dccd75c3) in the official [network-manager-applet](https://archlinux.org/packages/?name=network-manager-applet) package. To use nm-applet in an Appindicator environment start the applet with the following command:

```
$ nm-applet --indicator
```

## networkmanager-dmenu

Alternatively there is [networkmanager-dmenu](https://archlinux.org/packages/?name=networkmanager-dmenu) which is a small script to manage NetworkManager connections with [dmenu](../Dmenu.md) or [rofi](../Rofi.md) instead of `nm-applet`. It provides all essential features such as connection to existing NetworkManager Wi-Fi or wired connections, connect to new Wi-Fi connections, requests passphrase if required, connect to existing VPN connections, enable/disable networking, launch *nm-connection-editor* GUI, connect to Bluetooth networks.

## switchboard

Pantheon's [switchboard](https://archlinux.org/packages/?name=switchboard) offers a desktop environment-agnostic way to configure NetworkManager when combined with [switchboard-plug-network](https://archlinux.org/packages/?name=switchboard-plug-network) and [nm-connection-editor](https://archlinux.org/packages/?name=nm-connection-editor). It can be ran with the following command:

```
$ io.elementary.settings
```

## Network Manager Sidebar

[Network Manager Sidebar](../Network_Manager_Sidebar.md) is a GTK4/libadwaita front-end for NetworkManager on [Wayland](../Wayland.md) compositors supporting layer-shell.

## wifitui

[wifitui](https://aur.archlinux.org/packages/wifitui/) (AUR) is a TUI written in Go using bubbletea. It’s inspired by impala and is similar to nmtui, but can scan wifi-networks directly and offers a nice UI.
