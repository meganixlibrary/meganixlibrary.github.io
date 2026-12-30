---
title: "Blueman"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Blueman"
license: "GFDL-1.3-or-later"
categories: ["Bluetooth"]
revision: 857593
updated: "2025-12-20"
---

# Blueman

[Blueman](https://github.com/blueman-project/blueman) is a full featured [Bluetooth](Bluetooth.md) manager written in [Python](Python.md) and using [GTK](GTK.md).

## Installation

[Install](Help/Reading.md#installation-of-packages) either [blueman](https://archlinux.org/packages/?name=blueman) or [blueman-git](https://aur.archlinux.org/packages/blueman-git/) (AUR) for the development version.

Be sure to [enable](Help/Reading.md#control-of-systemd-units) the [Bluetooth](Bluetooth.md) unit and start Blueman with `blueman-applet`. A graphical settings panel can be launched with `blueman-manager`.

## Usage

### Autostarting

The following autostart file should have been created: `/etc/xdg/autostart/blueman.desktop`. This means that Blueman should be autostarted with most desktop environments without manual intervention. See the article for your desktop environment or window manager as well as the [Autostarting](Autostarting.md) article for further information on autostarting.

### Permissions

To receive files remember to right click on the *Blueman tray icon > Local Services > Transfer > File Receiving (Object Push)* and tick the *Accept files from trusted devices* box.

To be able to manage devices, you might need to add your user to the `lp` group, else you might receive the following error when connecting to a device: `DBusFailedError: No such file or directory`. This is because the user needs to be authorized to communicate with the Bluetooth daemon via [D-Bus](D-Bus.md) - the `lp` group is specified in `/etc/dbus-1/system.d/bluetooth.conf`. For information on adding a user to a group, see [Users and groups#Other examples of user management](Users_and_groups.md#other-examples-of-user-management).

From version 2.0.6 the official [documentation](https://github.com/blueman-project/blueman/wiki/PolicyKit) recommends creating [polkit](Polkit.md) rules in order to avoid polkit agents asking for password on every boot, as root user add the following polkit rules:

`/etc/polkit-1/rules.d/51-blueman.rules`
```
/* Allow users in wheel group to use blueman feature requiring root without authentication */
polkit.addRule(function(action, subject) {
    if ((action.id == "org.blueman.network.setup" ||
         action.id == "org.blueman.dhcp.client" ||
         action.id == "org.blueman.rfkill.setstate" ||
         action.id == "org.blueman.pppd.pppconnect") &&
        subject.isInGroup("wheel")) {

        return polkit.Result.YES;
    }
});
```

Note that users must belong to the `wheel` group.

### Mounting Bluetooth devices

The instructions below describe a method for using different file managers with Blueman. The examples in this section focus on [Thunar](Thunar.md). If you are using a different file manager, substitute *thunar* with the name of the file manager you are using.

`obex_thunar.sh`
```
#!/bin/bash
[ ! -d ~/Bluetooth ] && mkdir ~/Bluetooth   
fusermount -u ~/Bluetooth
obexfs -b $1 ~/Bluetooth
thunar ~/Bluetooth
```

Now you will need to move the script to an appropriate location (e.g., `/usr/local/bin`). After that, mark it as [executable](Help/Reading.md#make-executable).

The last step is to change the line in *Blueman tray icon > Local Services > Transfer > Advanced* to `obex_thunar.sh %d`.

### Blueman and PulseAudio

Users who want to use [PulseAudio](PulseAudio.md) with a Bluetooth headset, in addition to [installing](Help/Reading.md#installation-of-packages) [pulseaudio-bluetooth](https://archlinux.org/packages/?name=pulseaudio-bluetooth), may want to activate the PulseAudio plugin of Blueman. This automatically loads PulseAudio Bluetooth module after audio device is connected and plays all audio through the Bluetooth headset. For more information see [Bluetooth headset](Bluetooth_headset.md).

## Configuration

Configuration is done through [dconf](https://archlinux.org/packages/?name=dconf) (or gsettings or [dconf-editor](https://archlinux.org/packages/?name=dconf-editor)) under `/org/blueman`.

### Disable auto power-on

Blueman automatically enables the Bluetooth adapter (`rfkill unblock bluetooth`) when certain events (on boot, laptop lid is opened, ...) occur. This can be disabled with the `auto-power-on` in `org.blueman.plugins.powermanager`:

```
$ gsettings set org.blueman.plugins.powermanager auto-power-on false
```

### Receive notifications through a notification daemon

Blueman can send notifications through a [notification daemon](Desktop_notifications.md) (e.g. [dunst](Dunst.md)) if present. In case of unavailability of a notification daemon, blueman uses a window-based fallback. This behavior can be configured by toggling the `notification-daemon` setting in `org.blueman.general`

```
$ gsettings set org.blueman.general notification-daemon true
```

## Troubleshooting

### No adapters detected

If your Bluetooth applet or manager does not show or detect any Bluetooth adapter, your wireless card may be blocked. Try un-block it using [rfkill](Network_configuration/Wireless/tips-and-tricks.md#rfkill-caveat).

### Cannot receive files

If you cannot send or receive files and you encounter a python-dbus-exception error similar or exactly like `process org.bluez.obex exited with status 1` then it is advised to start the obexd-service manually from `/usr/lib/bluetooth/obexd` and see if that helps. Since the default permissions assume 755 it is possible to start the daemon from a user-account.

Start it with this line:

```
# /usr/lib/bluetooth/obexd -n
```

Let the terminal in which the command runs open and test if sending files work. Check if you actually receive the file. You can add the command to your [autostarter](Autostarting.md#on-desktop-environment-startup) so you will not have to manually start the service every time. Your desktop environment autostarter should be able to run the program once you login. Logout and login and you should be able to receive files without running the line manually now.

Should the error persist or another occur then try using [ObexFTP](ObexFTP.md) for file transfers instead.

## See also

- [Blueman development](https://github.com/blueman-project/blueman), on GitHub
