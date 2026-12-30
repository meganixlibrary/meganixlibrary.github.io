---
title: "Bluetooth: Installation"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Bluetooth#Installation"
license: "GFDL-1.3-or-later"
categories: ["Bluetooth"]
revision: 887931
updated: "2026-10-15"
part_of: "Bluetooth.md"
---

# Bluetooth: Installation

1. [Install](../Help/Reading.md#installation-of-packages) the [bluez](https://archlinux.org/packages/?name=bluez) package, providing the Bluetooth protocol stack.
2. [Install](../Help/Reading.md#installation-of-packages) the [bluez-utils](https://archlinux.org/packages/?name=bluez-utils) package, providing the *bluetoothctl* utility. Additionally install [bluez-deprecated-tools](https://archlinux.org/packages/?name=bluez-deprecated-tools) to have the [deprecated BlueZ tools](troubleshooting.md#deprecated-bluez-tools) as well.
3. The generic Bluetooth driver is the `btusb` kernel module. [Check](../Kernel_module.md#obtaining-information) whether that module is loaded. If it is not, then [load the module](https://wiki.archlinux.org/title/Load_the_module).
4. [Start/enable](../Help/Reading.md#control-of-systemd-units) `bluetooth.service`.

> **Note:**
> - Some Bluetooth adapters are bundled with a Wi-Fi card (e.g. older Intel Centrino cards). These require that the Wi-Fi card is firstly enabled (typically a keyboard shortcut on a laptop) in order to make the Bluetooth adapter visible to the kernel.
> - Some Bluetooth cards (e.g. Broadcom) conflict with the network adapter. Thus, you need to make sure that your Bluetooth device gets connected before the network service boot.
> - Some tools such as hcitool and hciconfig have been deprecated upstream, and are no longer included in [bluez-utils](https://archlinux.org/packages/?name=bluez-utils). Since these tools will no longer be updated, it is recommended that scripts be updated to avoid using them. If you still desire to use them, install additionally [bluez-deprecated-tools](https://archlinux.org/packages/?name=bluez-deprecated-tools). See [FS#53110](https://bugs.archlinux.org/task/53110) and [the Bluez mailing list](https://lore.kernel.org/linux-bluetooth/20170104133401.3636-1-luiz.dentz@gmail.com/) for more information.
> - Since [2024](https://gitlab.archlinux.org/archlinux/packaging/packages/bluez/-/commit/3dc43f553660cf4409532b8b0b3c2dc9c6e4f1a9), [bluez-obex](https://archlinux.org/packages/?name=bluez-obex) and [bluez-mesh](https://archlinux.org/packages/?name=bluez-mesh) have been separated from [bluez](https://archlinux.org/packages/?name=bluez). Therefore, if you plan to transfer files over Bluetooth, [bluez-obex](https://archlinux.org/packages/?name=bluez-obex) needs to be installed and the user service `obex.service` needs to be [enabled](../Help/Reading.md#control-of-systemd-units).

## Front-ends

### Console

- **bluetoothctl** — Pairing a device from the shell is one of the simplest and most reliable options.
  <https://www.bluez.org/> || [bluez-utils](https://archlinux.org/packages/?name=bluez-utils)

- **bluetui** — A TUI for managing Bluetooth devices.
  <https://github.com/pythops/bluetui> || [bluetui](https://archlinux.org/packages/?name=bluetui)

- **bluetuith** — Provides a Bluetooth manager via a Terminal User Interface for easier pairing and device/adapter management, with OBEX File Transfer and mouse support.
  <https://www.github.com/darkhz/bluetuith> || [bluetuith](https://aur.archlinux.org/packages/bluetuith/) (AUR)

- **bluez-tools** — Basic non-interactive tools covering some functionality missing in bluetoothctl, like sending files or managing bluetooth networks.
  <https://github.com/khvzak/bluez-tools> || [bluez-tools](https://archlinux.org/packages/?name=bluez-tools)

> **Tip:** To automate bluetoothctl commands, use `echo -e "command1\ncommand2\n" | bluetoothctl` or `bluetoothctl -- command`.

### Graphical

The following packages allow for a graphical interface to customize Bluetooth.

- [GNOME Bluetooth](https://wiki.gnome.org/Projects/GnomeBluetooth) — [GNOME](../GNOME.md)'s Bluetooth tool.
  - [gnome-bluetooth-3.0](https://archlinux.org/packages/?name=gnome-bluetooth-3.0) provides the back-end ([gnome-bluetooth](https://aur.archlinux.org/packages/gnome-bluetooth/) (AUR) is now legacy)
  - [gnome-shell](https://archlinux.org/packages/?name=gnome-shell) provides the status monitor applet
  - [gnome-control-center](https://archlinux.org/packages/?name=gnome-control-center) provides the configuration front-end GUI that can be accessed by typing Bluetooth on the Activities overview, or with the `gnome-control-center bluetooth` command.
  - You can also launch the `bluetooth-sendto` command directly to send files to a remote device.
  - [nautilus-bluetooth](https://aur.archlinux.org/packages/nautilus-bluetooth/) (AUR) adds a "Send via Bluetooth" entry to Nautilus' right-click menu
  - To receive files, open the Bluetooth settings panel; you can only receive whilst the Bluetooth panel is open.
  - To add a Bluetooth entry to the *Send To* menu in Thunar's file properties menu, see instructions [here](https://docs.xfce.org/xfce/thunar/send-to). (The command that needs to be configured is `bluetooth-sendto %F`).
- **Bluedevil** — [KDE](../KDE.md)'s Bluetooth tool. If there is no Bluetooth icon visible in Dolphin and in the system tray, enable it in the system tray options or add a widget. You can configure Bluedevil and detect Bluetooth devices by clicking the icon. An interface is also available from the KDE System Settings.
  <https://invent.kde.org/plasma/bluedevil> || [bluedevil](https://archlinux.org/packages/?name=bluedevil)

- **Blueberry** — Linux Mint's spin-off of GNOME Bluetooth, which works in all desktop environments. *Blueberry* does not support receiving files through Obex Object Push.
  <https://github.com/linuxmint/blueberry> || [blueberry](https://aur.archlinux.org/packages/blueberry/) (AUR)

- **Bluejay** — Bluetooth manager and Bluez front-end powered by the Qt6 graphical toolkit and KDE Frameworks. With it, you can pair devices, connect to and remove devices, turn Bluetooth on and off, and more.
  <https://codeberg.org/EbonJaeger/bluejay> || [bluejay](https://aur.archlinux.org/packages/bluejay/) (AUR)

- **[Blueman](../Blueman.md)** — A full featured Bluetooth manager.
  <https://github.com/blueman-project/blueman> || [blueman](https://archlinux.org/packages/?name=blueman)

- **Bluetooth Manager Sidebar** — GTK4/libadwaita Bluetooth manager for Wayland sessions that opens as a sidebar and supports device pairing, OBEX file transfer, and audio profile switching.
  <https://github.com/Relz/bluetooth-manager-sidebar> || [bm-sidebar](https://aur.archlinux.org/packages/bm-sidebar/) (AUR)

- **btctl** — A simple Bluetooth connection manager for [fuzzel](https://archlinux.org/packages/?name=fuzzel) and other launchers.
  <https://codeberg.org/kupospelov/btctl> || [btctl](https://aur.archlinux.org/packages/btctl/) (AUR)

- **[ObexFTP](../ObexFTP.md)** — A tool for transferring files to/from any OBEX enabled device.
  <http://dev.zuckschwerdt.org/openobex/wiki/ObexFtp> || [obexftp](https://aur.archlinux.org/packages/obexftp/) (AUR)

- **Overskride** — A simple yet powerful Bluetooth client.
  <https://github.com/kaii-lb/overskride#overskride> || [overskride](https://aur.archlinux.org/packages/overskride/) (AUR)

- **toolBLEx** — A multiplatform Bluetooth Low Energy (and Classic) device scanner and analyzer.
  <https://github.com/emericg/toolBLEx> || [toolblex](https://aur.archlinux.org/packages/toolblex/) (AUR)
