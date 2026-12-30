---
title: "USBGuard"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/USBGuard"
license: "GFDL-1.3-or-later"
categories: ["Hardware detection and troubleshooting", "Security"]
revision: 875959
updated: "2026-05-21"
---

# USBGuard

[USBGuard](https://github.com/dkopecek/usbguard) offers a white/black-listing mechanism for USB-devices. Inspiration for this is drawn from exploits like BadUSB. It makes use of a device blocking infrastructure included in the Linux kernel and consists of a daemon and some front-ends.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [usbguard](https://archlinux.org/packages/?name=usbguard) package.

The official [Qt](Qt.md) applet was [removed](https://github.com/USBGuard/usbguard/releases/tag/usbguard-0.7.5) from USBGuard and [substituted](https://usbguard.github.io/blog/2019/usbguard-0.7.6) with [usbguard-notifier](https://aur.archlinux.org/packages/usbguard-notifier/) (AUR). An unofficial, forked version of the Qt applet is available as [usbguard-qt](https://aur.archlinux.org/packages/usbguard-qt/) (AUR).

## Configuration

The main configuration file is found in `/etc/usbguard/usbguard-daemon.conf`.

If you want to control the daemon via IPC, be sure to add your username to `IPCAllowedUsers` or your group to `IPCAllowedGroups` to make rules persistent. In most cases, you want this.

By default, the `PresentDevicePolicy` is set to `apply-policy` so that USBGuard evaluates the ruleset for every connected device. This is the most secure setting, which ensures security even when the daemon hits a restart. Alternatively, the key may be set to `allow` in order to block all newly connected devices but leave devices connected before daemon as is. To temporary allow new devices use `usbguard set-parameter ImplicitPolicyTarget allow`.

With the key `ImplicitPolicyTarget` you can configure the default treatment of devices, if no rules match. The most secure option here is `block`.

For an in-depth documentation of configuration see the very well commented configuration file.

### Rules

To configure USBGuard to your needs, you can edit `/etc/usbguard/rules.conf`. However manual editing of the rules is normally not necessary. You can generate a ruleset based on your currently attached USB devices by executing `usbguard generate-policy > /etc/usbguard/rules.conf` as root.

The rules syntax is formally explained [here](https://github.com/USBGuard/usbguard/blob/master/doc/man/usbguard-rules.conf.5.adoc). An example for a hp printer connected via USB can look like this:

```
allow id 03f0:0c17 serial "00CNFD234631" name "hp LaserJet 2020" hash "a0ef07fceb6fb77698f79a44a450121m" parent-hash "69d19c1a5733a31e7e6d9530e6k434a6" with-interface { 07:01:03 07:01:02 07:01:01 }
```

A rule begins with a policy. `allow` whitelists a device, `block` stops the device from being processed now and `reject` removes the device from the system. Then follows a set of attributes with their options, as detailed below.

| Attribute | Description |
|---|---|
| id usb-device-id | Match a USB device ID. |
| id \[operator\] { usb-device-id ... } | Match a set of USB device IDs. |
| hash "value" | Match a hash computed from the device attribute values and the USB descriptor data. The hash is computed for every device by USBGuard. |
| hash \[operator\] { "value" ... } | Match a set of device hashes. |
| parent-hash "value" | Match a hash of the parent device. |
| parent-hash \[operator\] { "value" ... } | Match a set of parent device hashes. |
| name "device-name" | Match the USB device name attribute. |
| name \[operator\] { "device-name" ... } | Match a set of USB device names. |
| serial "serial-number" | Match the USB iSerial device attribute. |
| serial \[operator\] { "serial-number" ... } | Match a set of USB iSerial device attributes. |
| via-port "port-id" | Match the USB port through which the device is connected. Note that some systems have unstable port numbering which change after the system reboots or certain kernel modules are reloaded (and maybe in other cases). Use the parent-hash attribute if you want to ensure that a device is connected via a specific parent device. |
| via-port \[operator\] { "port-id" ... } | Match a set of USB ports. |
| with-interface interface-type | Match an interface type that the USB device provides. |
| with-interface \[operator\] { interface-type interface-type ... } | Match a set of interface types against the set of interfaces that the USB device provides. |

## Usage

USBGuard has a core daemon, a CLI, a DBUS interface and an API via libusbguard.

> **Warning:** Make sure to actually configure the daemon before starting/enabling it or all USB devices, including keyboard and mouse, will immediately be blocked!

If you want to use the Qt GUI or another program communicating via DBUS (which includes the GNOME integration), [enable](Help/Reading.md#control-of-systemd-units) and [start](Help/Reading.md#control-of-systemd-units) `usbguard-dbus.service`.

If you only want to communicate via API (with the CLI tool or another software using libusbguard) [enable](Help/Reading.md#control-of-systemd-units) and [start](Help/Reading.md#control-of-systemd-units) `usbguard.service`.

### CLI

The CLI is available via `usbguard`.

See the according man pages for more info.

#### Allow Bluetooth controllers

If USBGuard is set to block all USB devices by default, it will also block `btusb` controllers by default since they communicate using a USB bus. Since many motherboards' Bluetooth cards are `btusb` controllers, it may not be obvious that Bluetooth is blocked by USBGuard. For Bluetooth to work, you need to set USBGuard to allow these `btusb` controllers.

Find and display information about the USB buses in the system using `lsusb` (part of [usbutils](https://archlinux.org/packages/?name=usbutils)). This should display something like

`$ lsusb`
```
Bus 001 Device 001: ID 0000:0001 Linux Foundation 2.0 root hub
Bus 001 Device 002: ID 0000:0002 Intel Corp. Bluetooth 9460/9560 Jefferson Peak (JfP)
Bus 002 Device 001: ID 0000:0003 Linux Foundation 3.0 root hub
```

We are interested in the Bluetooth device. Note its ID (in this case, `0000:0002`, but this may vary) and set USBGuard to allow this ID:

```
# usbguard allow-device -p 0000:0002
```

### GNOME integration

[GNOME](GNOME.md) has had USBGuard support baked in [since 3.36](https://www.phoronix.com/scan.php?page=news_item&px=GNOME-3.35.91-Released). It requires [polkit](Polkit.md) rule configuration to grant GNOME access, and [dconf](GNOME.md#configuration) modification to always block devices as the default is set to allow and only block on lockscreen.

> **The factual accuracy of this article or section is disputed.** **Reason:** Is the warning still correct, or did GNOME change to default allow HID devices?[\[1\]](https://pulsesecurity.co.nz/advisories/usbguard-bypass#Real-World%20Impact%20%28Gnome%20Desktop%29) (Discuss in [Talk:USBGuard](https://wiki.archlinux.org/title/Talk:USBGuard))

> **Warning:** Make sure to actually generate a policy first (see [#Usage](USBGuard.md#usage) and [#Rules](USBGuard.md#rules)) or all USB devices will immediately be blocked, including keyboard and mouse input!

#### Grant GNOME access to the USBGuard daemon

Authorize GNOME Shell running under users with the `wheel` group assigned access to USBGuard, by creating the following file:

`/etc/polkit-1/rules.d/70-allow-usbguard.rules`
```
// Allow users in wheel group to communicate with USBGuard
polkit.addRule(function(action, subject) {
    if ((action.id == "org.usbguard.Policy1.listRules" ||
         action.id == "org.usbguard.Policy1.appendRule" ||
         action.id == "org.usbguard.Policy1.removeRule" ||
         action.id == "org.usbguard.Devices1.applyDevicePolicy" ||
         action.id == "org.usbguard.Devices1.listDevices" ||
         action.id == "org.usbguard1.getParameter" ||
         action.id == "org.usbguard1.setParameter") &&
        subject.active == true && subject.local == true &&
        subject.isInGroup("wheel")) {
            return polkit.Result.YES;
    }
});
```

Changes to polkit rules are picked up automatically by the polkit daemon itself.

#### Turn GNOME USB Protection on

If the USBGuard service is present and this setting is enabled, USB devices will be protected as configured in the usb-protection-level setting. Enable it by running the command below:

```
$ gsettings set org.gnome.desktop.privacy usb-protection true
```

#### Block all USB devices by default

If set to `lockscreen`, only when the lock screen is present new USB devices will be rejected; if set to `always`, all new USB devices will always be rejected. Reject all new USB devices by running the command below:

```
$ gsettings set org.gnome.desktop.privacy usb-protection-level always
```

## Related projects

- [usbkill-git](https://aur.archlinux.org/packages/usbkill-git/) (AUR) (an anti-forensic kill-switch that waits for a change on your USB ports and then immediately shuts down your computer)
- [silk-guardian-dkms](https://aur.archlinux.org/packages/silk-guardian-dkms/) (AUR) (kill switch for unknown usb devices (DKMS))

## See also

- [USBGuard repository](https://github.com/dkopecek/usbguard/)
- [USBGuard component diagram](https://raw.githubusercontent.com/USBGuard/usbguard/8b76c935f019facd362e2f12a4db5e24f6e58e62/doc/usbguard-component-diagram.png)
- [BadUSB background info](https://srlabs.de/blog/usb-peripherals-turn)
- [Kernel interface for USB device control](https://docs.kernel.org/usb/authorization.html)
- [GNOME USB Protection background info](https://wiki.gnome.org/Internships%282f%292018%282f%29Projects%282f%29USB%282d%29Protection.html)
- [gnome-settings-daemon usb-protection plugin source](https://gitlab.gnome.org/GNOME/gnome-settings-daemon/-/tree/master/plugins/usb-protection)
