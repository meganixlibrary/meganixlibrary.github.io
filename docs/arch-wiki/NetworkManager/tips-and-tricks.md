---
title: "NetworkManager: Tips and tricks"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/NetworkManager#Tips_and_tricks"
license: "GFDL-1.3-or-later"
categories: ["Network managers", "DHCP"]
revision: 889227
updated: "2026-10-31"
part_of: "NetworkManager.md"
---

# NetworkManager: Tips and tricks

## Encrypted network keyphrases

By default, NetworkManager stores passwords in clear text in the connection files at `/etc/NetworkManager/system-connections/`. To print the stored passwords, use the following command:

```
# grep -r '^psk=' /etc/NetworkManager/system-connections/
```

The passwords are accessible to the root user in the filesystem and to users with access to settings via the GUI (e.g. `nm-applet`).

It is preferable to save the passwords in encrypted form in a keyring instead of clear text. The downside to this is that the connections have to be set up for each user.

In order to read and write to the keyring, there must be a secret agent available. This can be one of:

- `nmcli` with the `--ask` option
- One of the graphical interfaces from [#Front-ends](front-ends.md)

If you make neither of these available, then authentication will fail with the error `no secrets: No agents were available for this request.`

On a single user machine, it is enough to set up encryption for root partition. See: [Dm-crypt](../Dm-crypt.md).

### Using GNOME Keyring

The keyring daemon has to be started and the keyring needs to be unlocked for the following to work.

Furthermore, NetworkManager needs to be configured not to store the password for all users. Using GNOME's [network-manager-applet](https://archlinux.org/packages/?name=network-manager-applet), run `nm-connection-editor` from a terminal, select a network connection, click *Edit*, select the *Wi-Fi Security* tab and click on the right icon of password and check *Store the password only for this user*.

### Using KDE Wallet

Using KDE's [plasma-nm](https://archlinux.org/packages/?name=plasma-nm), click the applet, click on the top right *Settings* icon, click on a network connection, in the *General configuration* tab, untick *All users may connect to this network*. If the option is ticked, the passwords will still be stored in clear text, even if a keyring daemon is running.

If the option was selected previously and you un-tick it, you may have to use the `reset` option first to make the password disappear from the file. Alternatively, delete the connection first and set it up again.

## Sharing internet connection over Wi-Fi

You can share your internet connection (e.g. 3G or wired) with a few clicks. Please note that a [firewall](../Category/Firewalls.md) may interfere with internet sharing.

You will need a Wi-Fi card which supports AP mode, see [Software access point#Wi-Fi device must support AP mode](../Software_access_point.md#wi-fi-device-must-support-ap-mode) for details.

[Install](../Help/Reading.md#installation-of-packages) the [dnsmasq](https://archlinux.org/packages/?name=dnsmasq) package to be able to actually share the connection. Note that NetworkManager starts its own instance of *dnsmasq*, independent of `dnsmasq.service`, as a DHCP server. See [#dnsmasq](configuration.md#dnsmasq) for the caveats.

Create the shared connection:

- Click on applet and choose *Create new wireless network*.
- Follow wizard (choose WPA2 or higher, be sure to use at least 8 character long password, lower lengths will fail).
  - Choose either [Hotspot](https://fedoraproject.org/wiki/Features/RealHotspot) or Ad-hoc as Wi-Fi mode.

The connection will be saved and remain stored for the next time you need it.

> **Note:** Android does not support connecting to Ad-hoc networks. To share a connection with Android use infrastructure mode (i.e. set Wi-Fi mode to "Hotspot").

## Sharing internet connection over Ethernet

Scenario: your device has internet connection over Wi-Fi and you want to share the internet connection to other devices over Ethernet.

Requirements:

- [Install](../Help/Reading.md#installation-of-packages) the [dnsmasq](https://archlinux.org/packages/?name=dnsmasq) and [nm-connection-editor](https://archlinux.org/packages/?name=nm-connection-editor) packages to be able to actually share the connection. Note that NetworkManager starts its own instance of *dnsmasq*, independent of `dnsmasq.service`, as a DHCP server. See [#dnsmasq](configuration.md#dnsmasq) for the caveats.
- Your internet connected device and the other devices are connected over a suitable Ethernet cable (this usually means a cross over cable or a switch in between).
- Internet sharing is not blocked by a [firewall](../Category/Firewalls.md).

Steps:

- Run `nm-connection-editor` from terminal.
- Add a new Ethernet connection.
- Give it some sensible name. For example "Shared Internet"
- Go to "IPv4 Settings".
- For "Method:" select "Shared to other computers".
- Save

Now you should have a new option "Shared Internet" under the Wired connections in NetworkManager.

## Checking if networking is up inside a cron job or script

> **This article or section is out of date.** **Reason:** *nm-tool* was removed from NetworkManager for long time now[\[9\]](https://gitlab.freedesktop.org/NetworkManager/NetworkManager/commit/bb8c75bd536d4f8fb80a4366025a279078f0ec81). *nmcli* should be used instead. (Discuss in [Talk:NetworkManager](https://wiki.archlinux.org/title/Talk:NetworkManager))

Some *cron* jobs require networking to be up to succeed. You may wish to avoid running these jobs when the network is down. To accomplish this, add an **if** test for networking that queries NetworkManager's *nm-tool* and checks the state of networking. The test shown here succeeds if any interface is up, and fails if they are all down. This is convenient for laptops that might be hardwired, might be on wireless, or might be off the network.

```
if [ $(nm-tool|grep State|cut -f2 -d' ') == "connected" ]; then
    #Whatever you want to do if the network is online
else
    #Whatever you want to do if the network is offline - note, this and the else above are optional
fi
```

This is useful for a `cron.hourly` script that runs *fpupdate* for the F-Prot virus scanner signature update, as an example. Another way it might be useful, with a little modification, is to differentiate between networks using various parts of the output from *nm-tool*; for example, since the active wireless network is denoted with an asterisk, you could grep for the network name and then grep for a literal asterisk.

## Connect to network with secret on boot

By default, NetworkManager will not connect to networks requiring a secret automatically on boot. This is because it locks such connections to the user who makes it by default, only connecting after they have logged in. To change this, do the following:

1. Right click on the `nm-applet` icon in your panel and select Edit Connections and open the Wireless tab
2. Select the connection you want to work with and click the Edit button
3. Check the boxes “Connect Automatically” and “Available to all users”
4. Additionally, ensure that under "Wi-Fi Security", "Store password for all users (not encrypted)" is selected

Log out and log back in to complete.

## OpenConnect with password in KWallet

While you may type both values at connection time, [plasma-nm](https://archlinux.org/packages/?name=plasma-nm) 0.9.3.2-1 and above are capable of retrieving OpenConnect username and password directly from [KWallet](../KDE_Wallet.md).

Open "KDE Wallet Manager" and look up your OpenConnect VPN connection under "Network Management|Maps". Click "Show values" and enter your credentials in key "VpnSecrets" in this form (replace *username* and *password* accordingly):

```
form:main:username%SEP%username%SEP%form:main:password%SEP%password
```

Next time you connect, username and password should appear in the "VPN secrets" dialog box.

## Ignore specific devices

Sometimes it may be desired that NetworkManager ignores specific devices and does not try to configure addresses and routes for them. You can quickly and easily ignore devices by MAC or interface-name by using the following in `/etc/NetworkManager/conf.d/unmanaged.conf`:

```
[keyfile]
unmanaged-devices=mac:00:22:68:1c:59:b1;mac:00:1E:65:30:D1:C4;interface-name:eth0
```

After editing the file, run `nmcli general reload` as root. Afterwards you should be able to configure interfaces without NetworkManager altering what you have set.

## Configuring MAC address randomization

See [MAC address spoofing#NetworkManager](../MAC_address_spoofing.md#networkmanager).

> **Note:** The iwd backend reportedly refuses MAC address randomisation. A workaround is available at [MAC address spoofing#NetworkManager](../MAC_address_spoofing.md#networkmanager).

## Turn off hostname sending

NetworkManager by default sends the hostname to the DHCP server.

To disable sending your hostname to the DHCP server globally, set the `ipv4.dhcp-send-hostname=0` and `ipv6.dhcp-send-hostname=0` options with a configuration file in `/etc/NetworkManager/conf.d/`. E.g.:

`/etc/NetworkManager/conf.d/dhcp-send-hostname.conf`
```
[connection]
ipv4.dhcp-send-hostname=0
ipv6.dhcp-send-hostname=0
```

To disable sending your hostname to the DHCP server for a specific connection (or alternatively, enable it for a connection if it is disabled globally), add the following to your network connection file:

`/etc/NetworkManager/system-connections/your_connection_file.nmconnection`
```
...
[ipv4]
dhcp-send-hostname=false
...
[ipv6]
dhcp-send-hostname=false
...
```

> **Note:** These options are only honored by the default [internal DHCP client](configuration.md#dhcp-client). To omit sending the hostname when using NetworkManager with dhcpcd, edit `/etc/dhcpcd.conf` and insert `anonymous` as the last line.

## Enable IPv6 Privacy Extensions

See [IPv6#NetworkManager](../IPv6.md#networkmanager).

## Configure a unique DUID per connection

The DHCPv6 Unique Identifier (DUID) is a value used by the DHCPv6 client to identify itself to DHCPv6 servers. NetworkManager supports 3 types of DUID:

- DUID-UUID ([RFC 6355](https://tools.ietf.org/html/rfc6355)): generated from an Universally Unique IDentifier (UUID).
- DUID-LL ([RFC 3315](https://tools.ietf.org/html/rfc3315)): generated from the Link-Layer address (a.k.a. MAC address).
- DUID-LLT ([RFC 3315](https://tools.ietf.org/html/rfc3315)): generated from the Link-Layer address plus a timestamp.

If the internal NetworkManager's DHCP client is in use (the default) it will identify itself with a global and permanent DUID-UUID generated from the machine-id (`/etc/machine-id`). This means that all connections share the same UUID, which may be a privacy breach.

Fortunately, NetworkManager is able to provide unique DUIDs per connection, derived from the connection's stable-id and a per-host unique key. You can enable that by adding the following configuration under `/etc/NetworkManager/conf.d`:

`/etc/NetworkManager/conf.d/duid.conf`
```
[connection]
ipv6.dhcp-duid=stable-uuid
```

The `stable-ll` and `stable-llt` values are also supported. For further information read the description for `dhcp-duid` in [nm-settings(5) § ipv6 setting](https://man.archlinux.org/man/nm-settings.5#ipv6_setting).

## Working with wired connections

By default, NetworkManager generates a connection profile for each wired ethernet connection it finds. At the point when generating the connection, it does not know whether there will be more Ethernet adapters available. Hence, it calls the first wired connection "Wired connection 1". You can avoid generating this connection, by configuring `no-auto-default` (see [NetworkManager.conf(5)](https://man.archlinux.org/man/NetworkManager.conf.5)), or by simply deleting it. Then NetworkManager will remember not to generate a connection for this interface again.

You can also edit the connection (and persist it to disk) or delete it. NetworkManager will not re-generate a new connection. Then you can change the name to whatever you want. You can use something like [nm-connection-editor](https://archlinux.org/packages/?name=nm-connection-editor) for this task.

## Using iwd as the Wi-Fi backend

> **Note:**
> - Do not enable `iwd.service`. NetworkManager will start and manage [iwd](../Iwd.md) itself.
> - Consider [existing issues](https://gitlab.freedesktop.org/NetworkManager/NetworkManager/-/issues?scope=all&utf8=%E2%9C%93&state=opened&search=iwd) before switching to *iwd*.

To enable the [experimental iwd backend](https://archive.kernel.org/oldwiki/iwd.wiki.kernel.org/networkmanager.html), first [install](../Help/Reading.md#installation-of-packages) [iwd](https://archlinux.org/packages/?name=iwd) and then create the following configuration file:

`/etc/NetworkManager/conf.d/wifi_backend.conf`
```
[device]
wifi.backend=iwd
```

Alternatively, [networkmanager-iwd](https://aur.archlinux.org/packages/networkmanager-iwd/) (AUR) can be used to build NetworkManager to work exclusively with iwd, with the main difference being that it depends on [iwd](https://archlinux.org/packages/?name=iwd) instead of [wpa_supplicant](https://archlinux.org/packages/?name=wpa_supplicant).

To use MAC randomization with iwd see [MAC address spoofing#iwd](../MAC_address_spoofing.md#iwd).

> **Note:** You may need to [convert existing NetworkManager network profiles](https://archive.kernel.org/oldwiki/iwd.wiki.kernel.org/networkmanager.html#converting_network_profiles) after switching to *iwd*.

NetworkManager will delegate the autoconnection for Wi-Fi networks to iwd by default. This may not work on some configurations. To have NetworkManager handle the reconnection, the following modification can be made:

`/etc/NetworkManager/conf.d/wifi_backend.conf`
```
[device]
wifi.backend=iwd
wifi.iwd.autoconnect=false
```

## Running in a network namespace

If you would like to run NetworkManager inside a network namespace (e.g., to manage a specific device which should be used by selected applications), bring the device down before moving it to the namespace:

```
$ ip link set dev MY_DEVICE down
$ ip link set dev MY_DEVICE netns MY_NAMESPACE
$ ip netns exec MY_NAMESPACE NetworkManager
...
$ ip netns exec MY_NAMESPACE killall NetworkManager
```

otherwise NetworkManager will later fail to establish the connection with a `device is strictly unmanaged` error.

## Automatically connect to VPN

NetworkManager can be set to automatically connect to a VPN when connecting to the internet, on a per network basis. The VPN connection itself can be added in GNOME's NetworkManager front-end, but to make it automatically use the VPN `nmcli` must be used. Other front-ends might not have this limitation.

First, make sure to make the VPN connection available to all users. In the GNOME this is a matter of checking a box under the `details` tab. Under the `Identity` tab, in the password field, click the icon on the right side in the field, and set it to `Store the password for all users`.

Then find the UUID of the VPN connection, and add that to `connection.secondaries` of the Internet connection:

```
# UUID=$(nmcli --get-values connection.uuid connection show name-of-VPN-connection)
# nmcli connection modify name-of-Internet-connection connection.secondaries "$UUID"
```

Now when NetworkManager is restarted and you connect to the Internet connection you have configured, you should automatically get connected to the VPN.
