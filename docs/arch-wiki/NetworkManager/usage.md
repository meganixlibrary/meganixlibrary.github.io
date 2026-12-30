---
title: "NetworkManager: Usage"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/NetworkManager#Usage"
license: "GFDL-1.3-or-later"
categories: ["Network managers", "DHCP"]
revision: 889227
updated: "2026-10-31"
part_of: "NetworkManager.md"
---

# NetworkManager: Usage

NetworkManager comes with [nmcli(1)](https://man.archlinux.org/man/nmcli.1) and [nmtui(1)](https://man.archlinux.org/man/nmtui.1).

## nmcli examples

List nearby Wi-Fi networks:

```
$ nmcli device wifi list
```

Connect to a Wi-Fi network:

```
$ nmcli device wifi connect SSID_or_BSSID password password
```

Connect to a hidden Wi-Fi network:

```
$ nmcli device wifi connect SSID_or_BSSID password password hidden yes
```

Connect to a Wi-Fi on the `wlan1` interface:

```
$ nmcli device wifi connect SSID_or_BSSID password password ifname wlan1 profile_name
```

Disconnect an interface:

```
$ nmcli device disconnect ifname eth0
```

Get a list of connections with their names, UUIDs, types and backing devices:

```
$ nmcli connection show
```

Activate a connection (i.e. connect to a network with an existing profile):

```
$ nmcli connection up name_or_uuid
```

Show the `connection.autoconnect` field of a connection to determine if a connection will automatically connect.

```
$ nmcli --fields connection.autoconnect connection show name_or_uuid
```

Set a connection to automatically connect.

```
$ nmcli connection modify name_or_uuid connection.autoconnect yes
```

Delete a connection:

```
$ nmcli connection delete name_or_uuid
```

See a list of network devices and their state:

```
$ nmcli device
```

Turn off Wi-Fi:

```
$ nmcli radio wifi off
```

## Edit a connection

For a comprehensive list of settings, see [nm-settings(5)](https://man.archlinux.org/man/nm-settings.5).

Firstly, you need to get a list of connections:

`$ nmcli connection`
```
NAME                UUID                                  TYPE      DEVICE
Wired connection 2  e7054040-a421-3bef-965d-bb7d60b7cecf  ethernet  enp5s0
Wired connection 1  997f2782-f0fc-301d-bfba-15421a2735d8  ethernet  enp0s25
MY-HOME-WIFI-5G     92a0f7b3-2eba-49ab-a899-24d83978f308  wifi       --
```

Here you can use the first column as connection-id used later. In this example, we pick `Wired connection 2` as a connection-id.

You have three methods to configure a connection `Wired connection 2` after it has been created:

- **nmcli interactive editor**

  `nmcli connection edit 'Wired connection 2'`.\
  Usage is well documented from the editor.

- **nmcli command line interface**: `nmcli connection modify 'Wired connection 2' setting.property value`. See [nmcli(1)](https://man.archlinux.org/man/nmcli.1) for usage. For example, you can change its IPv4 route metric to 200 using `nmcli connection modify 'Wired connection 2' ipv4.route-metric 200` command.

To remove a setting, pass an empty field ("") to it like this:

`nmcli connection modify 'Wired connection 2' setting.property ""`

- **Connection file**

  In `/etc/NetworkManager/system-connections/`, modify the corresponding `Wired connection 2.nmconnection` file .\
  Do not forget to reload the configuration file with `nmcli connection reload`.

## nmtui

NetworkManager ships a text user interface (TUI) for managing connections, the system hostname and radio switches. It can be launched by running `nmtui`.
