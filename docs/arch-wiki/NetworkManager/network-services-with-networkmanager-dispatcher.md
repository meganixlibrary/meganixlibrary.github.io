---
title: "NetworkManager: Network services with NetworkManager dispatcher"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/NetworkManager#Network_services_with_NetworkManager_dispatcher"
license: "GFDL-1.3-or-later"
categories: ["Network managers", "DHCP"]
revision: 889227
updated: "2026-10-31"
part_of: "NetworkManager.md"
---

# NetworkManager: Network services with NetworkManager dispatcher

There are quite a few network services that you will not want running until NetworkManager brings up an interface. NetworkManager has the ability to start services when you connect to a network and stop them when you disconnect (e.g. when using [NFS](../NFS.md), [SMB](../Samba.md) and [NTPd](../Network_Time_Protocol_daemon.md)).

To activate the feature you need to [enable](../Help/Reading.md#control-of-systemd-units) and [start](../Help/Reading.md#control-of-systemd-units) the `NetworkManager-dispatcher.service`.

Once the service is active, scripts can be added to the `/etc/NetworkManager/dispatcher.d` directory.

Scripts must be owned by **root**, otherwise the dispatcher will not execute them. For added security, set group [ownership](../File_permissions_and_attributes.md#changing-ownership) to root as well:

```
# chown root:root /etc/NetworkManager/dispatcher.d/10-script.sh
```

Make sure the file is [executable](../Help/Reading.md#make-executable).

The scripts will be run in alphabetical order at connection time, and in reverse alphabetical order at disconnect time. To ensure what order they come up in, it is common to use numerical characters prior to the name of the script (e.g. `10-portmap` or `30-netfs` (which ensures that the *portmapper* is up before NFS mounts are attempted).

Scripts will receive the following arguments:

- **Interface name:** e.g. `eth0`
- **Action:** *up*, *down*, *vpn-up*, *vpn-down*, ... (see [NetworkManager-dispatcher(8)](https://man.archlinux.org/man/NetworkManager-dispatcher.8) for the complete list)

> **Warning:** If you connect to foreign or public networks, be aware of what services you are starting and what servers you expect to be available for them to connect to. You could make a security hole by starting the wrong services while connected to a public network.

## Avoiding the dispatcher timeout

If the above is working, then this section is not relevant. However, there is a general problem related to running dispatcher scripts which take longer to be executed. Initially an internal timeout of three seconds only was used. If the called script did not complete in time, it was killed. Later the timeout was extended to about 20 seconds (see the [Bugtracker](https://bugzilla.redhat.com/show_bug.cgi?id=982734) for more information). If the timeout still creates the problem, a work around may be to use a [drop-in file](../Systemd.md#drop-in-files) for the `NetworkManager-dispatcher.service` to remain active after exit:

`/etc/systemd/system/NetworkManager-dispatcher.service.d/remain_after_exit.conf`
```
[Service]
RemainAfterExit=yes
```

Now start and enable the modified `NetworkManager-dispatcher` service.

> **Warning:** Adding the `RemainAfterExit` line to it will prevent the dispatcher from closing. Unfortunately, the dispatcher **has** to close before it can run your scripts again. With it the dispatcher will not time out but it also will not close, which means that the scripts will only run once per boot. Therefore, do not add the line unless the timeout is definitely causing a problem.

## Dispatcher examples

### Automatically set the timezone

Create a [NetworkManager dispatcher script](network-services-with-networkmanager-dispatcher.md) and make it [executable](../Help/Reading.md#make-executable):

`/etc/NetworkManager/dispatcher.d/09-timezone`
```
#!/bin/sh
case "$2" in
    up)
        timedatectl set-timezone "$(curl --fail https://ipapi.co/timezone)"
    ;;
esac
```

This alternative script does not block other dispatcher scripts, nor is it activated by loopback/shared connections:

`/etc/NetworkManager/dispatcher.d/09-timezone`
```
#!/bin/env sh

[ "$2" = up ] && [ "$1" != lo ] || exit 0
[ "$(nmcli -g ipv4.method connection show uuid "$CONNECTION_UUID" 2>/dev/null)" \ 
    != shared ] || exit 0
systemd-run --quiet --no-block --collect --unit=nm-timezone sh -c \
    'tz=$(curl -sS --fail --max-time 60 https://ipapi.co/timezone) && \ 
    timedatectl set-timezone "$tz"' 2>/dev/null || :
```

> **Tip:** Using `connectivity-change` instead of `up` can prevent timezone changes when connecting to VPNs with clients such as [OpenConnect](../OpenConnect.md).

Alternatively, the tool [tzupdate](https://aur.archlinux.org/packages/tzupdate/) (AUR) automatically sets the timezone based on the geolocation of the IP address. This [comparison of the most popular IP geolocation apis](https://medium.com/@ipdata_co/what-is-the-best-commercial-ip-geolocation-api-d8195cda7027) may be helpful in deciding which API to use in production.

### Mount remote directory with sshfs

As the script is run in a very restrictive environment, you have to export `SSH_AUTH_SOCK` in order to connect to your SSH agent. There are different ways to accomplish this, see [this message](https://bbs.archlinux.org/viewtopic.php?pid=1042030#p1042030) for more information. The example below works with [GNOME Keyring](../GNOME/Keyring.md), and will ask you for the password if not unlocked already. In case NetworkManager connects automatically on login, it is likely *gnome-keyring* has not yet started and the export will fail (hence the sleep). The `UUID` to match can be found with the command `nmcli connection status` or `nmcli connection list`.

```
#!/bin/sh
USER='username'
REMOTE='user@host:/remote/path'
LOCAL='/local/path'

interface=$1 status=$2
if [ "$CONNECTION_UUID" = "uuid" ]; then
  case $status in
    up)
      # sleep 10
      SSH_AUTH_SOCK=$(find /tmp -maxdepth 1 -type s -user "$USER" -name 'ssh')
      export SSH_AUTH_SOCK
      su "$USER" -c "sshfs $REMOTE $LOCAL"
      ;;
    down)
      fusermount -u "$LOCAL"
      ;;
  esac
fi
```

### Mounting of SMB shares

Some [SMB](../Samba.md) shares are only available on certain networks or locations (e.g. at home). You can use the dispatcher to only mount SMB shares that are present at your current location.

The following script will check if we connected to a specific network and mount shares accordingly:

`/etc/NetworkManager/dispatcher.d/30-mount-smb.sh`
```
#!/bin/sh

# Find the connection UUID with "nmcli connection show" in terminal.
# All NetworkManager connection types are supported: wireless, VPN, wired...
if [ "$2" = "up" ]; then
  if [ "$CONNECTION_UUID" = "uuid" ]; then
    mount /your/mount/point & 
    # add more shares as needed
  fi
fi
```

The following script will unmount all SMB shares before a software initiated disconnect from a specific network:

`/etc/NetworkManager/dispatcher.d/pre-down.d/30-umount-smb.sh`
```
#!/bin/sh

if [ "$CONNECTION_UUID" = "uuid" ]; then
  umount -a -l -t cifs
fi
```

> **Note:** Make sure this script is located in the `pre-down.d` sub-directory as shown above, otherwise it will unmount all shares on any connection state change.

The following script will attempt to unmount all SMB shares following an unexpected disconnect from a specific network:

`/etc/NetworkManager/dispatcher.d/40-umount-smb.sh`
```
#!/bin/sh

if [ "$CONNECTION_UUID" = "uuid" ]; then
  if [ "$2" = "down" ]; then
    umount -a -l -t cifs
  fi
fi
```

> **Note:**
> - Since NetworkManager 0.9.8, the *pre-down* and *down* events are not executed on shutdown or restart, see [this bug report](https://bugzilla.gnome.org/show_bug.cgi?id=701242) for more info.
> - The previous *umount* scripts are still prone to leaving applications actually accessing the mount to 'hang'.

An alternative is to use the script as seen in [NFS#Using a NetworkManager dispatcher](../NFS.md#using-a-networkmanager-dispatcher):

`/etc/NetworkManager/dispatcher.d/30-smb.sh`
```
#!/bin/sh

# Find the connection UUID with "nmcli con show" in terminal.
# All NetworkManager connection types are supported: wireless, VPN, wired...
WANTED_CON_UUID="CHANGE-ME-NOW-9c7eff15-010a-4b1c-a786-9b4efa218ba9"

if [ "$CONNECTION_UUID" = "$WANTED_CON_UUID" ]; then
    
    # Script parameter $1: network interface name, not used
    # Script parameter $2: dispatched event
    
    case "$2" in
        "up")
            mount -a -t cifs
            ;;
        "down"|"pre-down"|"vpn-pre-down")
            umount -l -a -t cifs >/dev/null
            ;;
    esac
fi
```

> **Note:** This script ignores mounts with the `noauto` option, remove this mount option or use `auto` to allow the dispatcher to manage these mounts.

Create a symlink inside `/etc/NetworkManager/dispatcher.d/pre-down/` to catch the `pre-down` events:

```
# ln -s ../30-smb.sh /etc/NetworkManager/dispatcher.d/pre-down.d/30-smb.sh
```

### Mounting of NFS shares

See [NFS#Using a NetworkManager dispatcher](../NFS.md#using-a-networkmanager-dispatcher).

### Use dispatcher to automatically toggle wireless depending on LAN cable being plugged in

The idea is to only turn Wi-Fi on when the LAN cable is unplugged (for example when detaching from a laptop dock), and for Wi-Fi to be automatically disabled, once a LAN cable is plugged in again.

Create the following dispatcher script[\[7\]](https://superuser.com/questions/233448/disable-wlan-if-wired-cable-network-is-available), replacing `Your_Ethernet_Interface` with your ethernet interface's device name.

> **Note:** You can get a list of interfaces using [nmcli](usage.md#nmcli-examples) (`nmcli d | grep ethernet`). The Ethernet interfaces start with `en` or `eth`, e.g. `enp0s5` or `eth0`.

Remember to make the script [executable](../Help/Reading.md#make-executable). You can verify that it works by [restarting](../Help/Reading.md#control-of-systemd-units) `NetworkManager.service`, running `ip a`, and checking that `wlp3s0` (or whatever your Wi-Fi interface is called) is in `state DOWN`. If you encounter unexpected behavior, check the [journal](../Systemd/Journal.md) of `NetworkManager-dispatcher.service`.

`/etc/NetworkManager/dispatcher.d/99-wifi-auto-toggle.sh`
```
#!/bin/sh

LOG_PREFIX="WiFi Auto-Toggle"
ETHERNET_INTERFACE="Your_Ethernet_Interface"

if [ "$1" = "$ETHERNET_INTERFACE" ]; then
    case "$2" in
        up)
            echo "$LOG_PREFIX ethernet up"
            nmcli radio wifi off
            ;;
        down)
            echo "$LOG_PREFIX ethernet down"
            nmcli radio wifi on
            ;;
    esac
elif [ "$(nmcli -g GENERAL.STATE device show $ETHERNET_INTERFACE)" = "20 (unavailable)" ]; then
    echo "$LOG_PREFIX failsafe"
    nmcli radio wifi on
fi
```

> **Note:** There is a fail-safe for the case when the LAN interface was connected when the computer was last on, and then disconnected while the computer was off. That would mean the radio would still be off when the computer is turned back on, and with a disconnected LAN interface, you would have no network.

### Use dispatcher to connect to a VPN after a network connection is established

In this example we want to connect automatically to a previously defined VPN connection after connecting to a specific Wi-Fi network. First thing to do is to create the dispatcher script that defines what to do after we are connected to the network.

> **The factual accuracy of this article or section is disputed.** **Reason:** A scripting without `iwgetid` does work too and may be more reliable? (Discuss in [Talk:NetworkManager#Fixes for automatic VPN dispatcher script](https://wiki.archlinux.org/title/Talk:NetworkManager#Fixes_for_automatic_VPN_dispatcher_script))

> **Note:** This script will require [wireless_tools](https://archlinux.org/packages/?name=wireless_tools) in order to use `iwgetid`.

`/etc/NetworkManager/dispatcher.d/vpn-up`
```
#!/bin/sh
VPN_NAME="name of VPN connection defined in NetworkManager"
ESSID="Wi-Fi network ESSID (not connection name)"

interface=$1 status=$2
case $status in
  up|vpn-down)
    if iwgetid | grep -qs ":\"$ESSID\""; then
      nmcli connection up id "$VPN_NAME"
    fi
    ;;
  down)
    if iwgetid | grep -qs ":\"$ESSID\""; then
      if nmcli connection show --active | grep "$VPN_NAME"; then
        nmcli connection down id "$VPN_NAME"
      fi
    fi
    ;;
esac
```

If you would like to attempt to automatically connect to VPN for all Wi-Fi networks, you can use the following definition of the ESSID: `ESSID=$(iwgetid -r)`. Remember to set the script's permissions [accordingly](network-services-with-networkmanager-dispatcher.md).

Trying to connect with the above script may still fail with `NetworkManager-dispatcher.service` complaining about 'no valid VPN secrets', because of [the way VPN secrets are stored](https://developer.gnome.org/NetworkManager/0.9/secrets-flags.html). Fortunately, there are different options to give the above script access to your VPN password.

1: One of them requires editing the VPN connection configuration file to make NetworkManager store the secrets by itself rather than inside a keyring [that will be inaccessible for root](https://bugzilla.redhat.com/show_bug.cgi?id=710552): open up `/etc/NetworkManager/system-connections/name of your VPN connection.nmconnection` and change the `password-flags` and `secret-flags` from `1` to `0`.

If that alone does not work, you may have to create a `passwd-file` in a safe location with the same permissions and ownership as the dispatcher script, containing the following:

`/path/to/passwd-file`
```
vpn.secrets.password:YOUR_PASSWORD
```

The script must be changed accordingly, so that it gets the password from the file:

`/etc/NetworkManager/dispatcher.d/vpn-up`
```
#!/bin/sh
VPN_NAME="name of VPN connection defined in NetworkManager"
ESSID="Wi-Fi network ESSID (not connection name)"

interface=$1 status=$2
case $status in
  up|vpn-down)
    if iwgetid | grep -qs ":\"$ESSID\""; then
      nmcli connection up id "$VPN_NAME" passwd-file /path/to/passwd-file
    fi
    ;;
  down)
    if iwgetid | grep -qs ":\"$ESSID\""; then
      if nmcli connection show --active | grep "$VPN_NAME"; then
        nmcli connection down id "$VPN_NAME"
      fi
    fi
    ;;
esac
```

2: Alternatively, change the `password-flags` and put the password directly in the configuration file adding the section `vpn-secrets`:

```
 [vpn]
 ....
 password-flags=0
 
 [vpn-secrets]
 password=your_password
```

> **Note:** It may now be necessary to re-open the NetworkManager connection editor and save the VPN passwords/secrets again.

### Use dispatcher to disable IPv6 on VPN provider connections

Many [commercial VPN providers](../Category/VPN_providers.md) support only IPv4. That means all IPv6 traffic bypasses the VPN and renders it virtually useless. To avoid this, dispatcher can be used to disable all IPv6 traffic for the time a VPN connection is up.

`/etc/NetworkManager/dispatcher.d/10-vpn-ipv6`
```
#!/bin/sh

case "$2" in
	vpn-up)
		echo 1 > /proc/sys/net/ipv6/conf/all/disable_ipv6
		;;
	vpn-down)
		echo 0 > /proc/sys/net/ipv6/conf/all/disable_ipv6
		;;
esac
```

> **Note:** The above script does not work for WireGuard since NetworkManager does not send the `vpn-up/down` events for it. Instead you have to rely on generic events for your WireGuard interfaces as demonstrated in [\[8\]](https://gist.github.com/TheDcoder/85e1ec99a31180e20ba8e4896024f265).

As an alternative, dispatcher can be used to temporarily set the IPv6 mode of the device used by the VPN connection to `link-local`. This will avoid NetworkManager log spam about IPv6 being disabled. This script will not work if multiple devices or connections provide IPv6 connectivity, but could be adapted to iterate over multiple devices. Note that any change to the connection (using [nmcli(1)](https://man.archlinux.org/man/nmcli.1) or a [desktop environment](../Desktop_environment.md)) will reapply the entire connection to the device and re-enable IPv6 (if it is enabled in the connection).

`/etc/NetworkManager/dispatcher.d/10-vpn-ipv6`
```
#!/bin/sh

case "$2" in
	vpn-up)
		nmcli device modify "${DEVICE_IFACE}" ipv6.method link-local
		;;
	vpn-down)
		nmcli device reapply "${DEVICE_IFACE}"
		;;
esac
```

### OpenNTPD

See [OpenNTPD#Using NetworkManager dispatcher](../OpenNTPD.md#using-networkmanager-dispatcher).

### Dynamically set NTP servers received via DHCP with systemd-timesyncd

When roaming between different networks (e.g. a company's LAN, Wi-Fi at home, various other Wi-Fi now and then) you might want to set the NTP server(s) used by timesyncd to those provided by DHCP. However, NetworkManager itself is not capable to communicate with systemd-timesyncd to set the NTP server(s).

The dispatcher can work around it.

[Create](../Help/Reading.md#append-add-create-edit) the overlay directory for your systemd-timesyncd configuration `/etc/systemd/timesyncd.conf.d` if it does not already exist. Inside `/etc/NetworkManager/dispatcher.d`, put the following:

`/etc/NetworkManager/dispatcher.d/10-update-timesyncd`
```
#!/bin/sh

[ -z "$CONNECTION_UUID" ] && exit 0
INTERFACE="$1"
ACTION="$2"

case $ACTION in
up | dhcp4-change | dhcp6-change)
	# `DHCP6_DHCP6_NTP_SERVERS` with double `DHCP6` is the correct variable name as varified by `printenv` as of NetworkManager 1.56.0-1
	set -- ${DHCP6_DHCP6_NTP_SERVERS-} ${DHCP4_NTP_SERVERS-}
	servers=$*
	[ -n "$servers" ] || exit 0
	mkdir -p /etc/systemd/timesyncd.conf.d
	cat <<-THE_END >"/etc/systemd/timesyncd.conf.d/${CONNECTION_UUID}.conf"
		[Time]
		NTP=$servers
	THE_END
	systemctl restart systemd-timesyncd.service
	;;
down)
	rm -f "/etc/systemd/timesyncd.conf.d/${CONNECTION_UUID}.conf"
	systemctl restart systemd-timesyncd.service
	;;
esac
```

Every time NetworkManager sets up a new network connection (`ACTION=up`) or gets some update for an existing connection (`ACTION=dhcp4-change` or `ACTION=dhcp6-change`) and the provided connection data contains information about NTP server(s) (`DHCP6_DHCP6_NTP_SERVERS` and `DHCP4_NTP_SERVERS`), a connection specific overlay configuration file is written to `/etc/systemd/timesyncd.conf.d`, containing the provided NTP server(s). Whenever a connection is taken down (`ACTION=down`) the connection specific overlay file is removed. After each change to the configuration of systemd-timesyncd, this service is restarted to pick up the updated configuration. The use of connection specific configuration files is intentional so that when two or more connections are managed by NetworkManager in parallel the different NTP server names in the configuration are not overwritten as `up`, `dhcp4-change`, `dhcp6-change` and `down` actions might come in an arbitrary order.

> **Note:** `DHCP6_DHCP6_NTP_SERVERS` with double `DHCP6` is the correct variable name as varified by `printenv` as of NetworkManager 1.56.0-1
