---
title: "NetworkManager: Configuration"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/NetworkManager#Configuration"
license: "GFDL-1.3-or-later"
categories: ["Network managers", "DHCP"]
revision: 889227
updated: "2026-10-31"
part_of: "NetworkManager.md"
---

# NetworkManager: Configuration

NetworkManager may require some additional steps to be able run properly. Make sure you have configured `/etc/hosts` as described in [Network configuration#Set the hostname](../Network_configuration.md#set-the-hostname) section.

NetworkManager has a global configuration file at `/etc/NetworkManager/NetworkManager.conf`. Additional configuration files can be placed in `/etc/NetworkManager/conf.d/`. Usually no configuration needs to be done to the global defaults.

After editing a configuration file, the changes can be applied by running:

```
# nmcli general reload
```

## NetworkManager-wait-online

Enabling `NetworkManager.service` also enables `NetworkManager-wait-online.service`, which is a oneshot system service that waits for the network to be configured. The latter has `WantedBy=network-online.target`, so it will finish only when `network-online.target` itself is enabled or pulled in by some other unit. See also [systemd#Running services after the network is up](../Systemd.md#running-services-after-the-network-is-up).

By default, `NetworkManager-wait-online.service` waits for NetworkManager startup to complete, rather than waiting for network connectivity specifically (see [nm-online(1)](https://man.archlinux.org/man/nm-online.1)). If `NetworkManager-wait-online.service` finishes before the network is really up, resulting in failed services on boot, [extend the unit](../Systemd.md#drop-in-files) to remove the `-s` from the `ExecStart` line:

```
[Service]
ExecStart=
ExecStart=/usr/bin/nm-online -q
```

Be aware that this can cause [other issues](https://lists.fedoraproject.org/archives/list/users@lists.fedoraproject.org/thread/EGC324JD3HJCGVN7J55WYPRLFDA3TP7N/).

In some cases, the service will still fail to start successfully on boot due to the timeout setting being too short. [Edit](../Systemd.md#editing-provided-units) the service to change `NM_ONLINE_TIMEOUT` from `60` to a higher value.

## Set up PolicyKit permissions

By default, all users in active local sessions are allowed to change most network settings without a password. See [General troubleshooting#Session permissions](../General_troubleshooting.md#session-permissions) to check your session type. In most cases, everything should work out of the box.

Some actions (such as changing the system hostname) require an administrator password. In this case, you need to [add](../Users_and_groups.md#group-management) yourself to the `wheel` group and run a [Polkit authentication agent](../Polkit.md#authentication-agents) which will prompt for your password.

For remote sessions (e.g. [headless VNC](../TigerVNC.md#running-vncserver-for-virtual-headless-sessions)), you have several options for obtaining the necessary privileges to use NetworkManager:

1. [Add](../Users_and_groups.md#group-management) yourself to the `wheel` group. You will have to enter your password for every action. Note that your user account may be granted other permissions as well, such as the ability to use [sudo](../Sudo.md) without entering the root password.
2. [Add](../Users_and_groups.md#group-management) yourself to the `network` group and create `/etc/polkit-1/rules.d/50-org.freedesktop.NetworkManager.rules` with the following content:
   ```
   polkit.addRule(function(action, subject) {
     if (action.id.indexOf("org.freedesktop.NetworkManager.") == 0 && subject.isInGroup("network")) {
       return polkit.Result.YES;
     }
   });
   ```

   All users in the `network` group will be able to add and remove networks without a password (which means you do not have to run a Polkit authentication agent, so this option will also work in SSH sessions).

## Proxy settings

NetworkManager does support some proxy settings. While they can not be directly modified using *nmtui*, *nm-applet* and *nmcli* support those. See the proxy settings in [nm-settings-nmcli(5)](https://man.archlinux.org/man/nm-settings-nmcli.5).

Additionally, custom proxy commands can always be run using dispatcher scripts, see [#Dispatcher examples](network-services-with-networkmanager-dispatcher.md#dispatcher-examples).

See also [Proxy settings](../Proxy_server.md).

## Checking connectivity

NetworkManager can try to reach a webserver after connecting to a network in order to determine if it is e.g behind a captive portal. The default host (configured in `/usr/lib/NetworkManager/conf.d/20-connectivity.conf`) is [ping.archlinux.org](https://ping.archlinux.org) (a CNAME alias of redirect.archlinux.org). To use a different webserver or to disable connectivity checking, create `/etc/NetworkManager/conf.d/20-connectivity.conf`, see [NetworkManager.conf(5) § CONNECTIVITY SECTION](https://man.archlinux.org/man/NetworkManager.conf.5#CONNECTIVITY_SECTION). Below is an example of using GNOME servers (it does not require the use of [GNOME](../GNOME.md)):

`/etc/NetworkManager/conf.d/20-connectivity.conf`
```
[connectivity]
uri=http://nmcheck.gnome.org/check_network_status.txt
```

To disable NetworkManager's connectivity check, use the following configuration. This can be useful when connected to a VPN that blocks connectivity checks.

`/etc/NetworkManager/conf.d/20-connectivity.conf`
```
[connectivity]
enabled=false
```

> **Note:** Although automatic connectivity checks are a potential privacy leak, Arch Linux's default connectivity URL is committed to not logging any access. See [\[3\]](https://gitlab.archlinux.org/archlinux/infrastructure/-/commit/fabccd0f61e5dea3925e8a0c6a46d56d5750c121#a4f34381bbb18ea77bfb3dd11a8aeca707078fca_0_26) [\[4\]](https://gitlab.archlinux.org/archlinux/infrastructure/-/blob/master/roles/ping/templates/nginx.d.conf.j2).

## Captive portals

For those behind a [captive portal](https://en.wikipedia.org/wiki/Captive_portal), the desktop manager may automatically open a window asking for credentials. If your desktop does not, you can use [capnet-assist](https://archlinux.org/packages/?name=capnet-assist) package (however, it currently has a broken NetworkManager dispatcher script). Alternatively, you can create a NetworkManager dispatcher script with the following content:

`/etc/NetworkManager/dispatcher.d/90-open_captive_portal`
```
#!/bin/sh -e
# Script to dispatch NetworkManager events
#
# Runs shows a login webpage on walled garden networks.
# See NetworkManager(8) for further documentation of the dispatcher events.

PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin

if [ -x "/usr/bin/logger" ]; then
    logger="/usr/bin/logger -s -t captive-portal"
else
    logger=":"
fi

wait_for_process() {
    PNAME=$1
    while [ -z "$(/usr/bin/pgrep $PNAME)" ]; do
        sleep 3;
    done
}

#launch the browser, but on boot we need to wait that nm-applet starts
start_browser() {
    local user="$1"
    local display="$2"

    export DISPLAY="$display"
    wait_for_process nm-applet

    export XAUTHORITY="/home/$user/.Xauthority"

    $logger "Running browser as '$user' with display '$display' to login in captive portal"
    sudo -u "$user" --preserve-env=DISPLAY,XAUTHORITY -H xdg-open http://capnet.elementary.io 2>&1 > /dev/null
}

# Run the right scripts
case "$2" in
    connectivity-change)
    $logger -p user.debug "dispatcher script triggered on connectivity change: $CONNECTIVITY_STATE"
    if [ "$CONNECTIVITY_STATE" = "PORTAL" ]; then
        # Match last column of who's output with ' :[at least one digit] '
        who | awk '$NF ~ /\(:[0-9]+\)/ { print $1 " " substr($NF, 2, length($NF)-2) };' | \
        while read user display; do
            start_browser $user $display || $logger -p user.err "Failed for user: '$user' display: '$display'"
        done
    fi
    ;;
    *)
    # In a down phase
    exit 0
    ;;
esac
```

Make the script [executable](../Help/Reading.md#make-executable). But that script assumes you use X and simply opens http page. It might not work for everyone.

You will need to [restart](../Help/Reading.md#control-of-systemd-units) `NetworkManager.service` or reboot for this to start working. Once you do, the dispatcher script should open a login window once it detects you are behind a captive portal.

Simple solution is [captive-portal-sh](https://github.com/Seme4eg/captive-portal-sh) - shell script that obtains captive portal URL and opens it in your default browser (for Wayland users only).

Another solution is [captive-browser-git](https://aur.archlinux.org/packages/captive-browser-git/) (AUR) based on Google Chrome.

### iwd support for captive portal support on legacy hardware

Some older Wi-Fi chips (e.g. Broadcom BCM4360) require the proprietary `wl` driver, which lacks support for the OWE/Elliptic-Curve handshake that many captive-portal hotspots use before presenting a login page. By switching NetworkManager’s Wi-Fi backend to `iwd` (see [#Using iwd as the Wi-Fi backend](tips-and-tricks.md#using-iwd-as-the-wi-fi-backend)), which implements the full OWE key exchange in userspace over the existing driver, you can complete the encrypted association, obtain a DHCP lease, and trigger the portal “PORTAL” state. Once that is done, any dispatcher script or browser-launcher will reliably pop up the login page on hardware that otherwise could never fully connect.

## DHCP client

By default NetworkManager uses its internal DHCP client. The internal DHCPv4 plugin is based on the [nettools' n-dhcp4](https://nettools.github.io/n-dhcp4/) library, while the internal DHCPv6 plugin is made from code based on systemd-networkd.

It is possible for NetworkManager to use [dhcpcd](../Dhcpcd.md) instead. Install [dhcpcd](https://archlinux.org/packages/?name=dhcpcd) and set the option `main.dhcp=dhcpcd` with a configuration file in `/etc/NetworkManager/conf.d/`:

`/etc/NetworkManager/conf.d/dhcp-client.conf`
```
[main]
dhcp=dhcpcd
```

> **Note:** Do not enable the systemd units shipped with the [dhcpcd](https://archlinux.org/packages/?name=dhcpcd) package. They will conflict with NetworkManager, see the note in [#Installation](installation.md) for details.

## DNS management

NetworkManager's DNS management is described in the GNOME project's wiki page—[Projects/NetworkManager/DNS](https://wiki.gnome.org/Projects/NetworkManager/DNS).

### DNS caching and conditional forwarding

NetworkManager has a plugin to enable DNS caching and conditional forwarding ([previously](https://gitlab.freedesktop.org/NetworkManager/NetworkManager/merge_requests/143) called "split DNS" in NetworkManager's documentation) using [dnsmasq](../Dnsmasq.md) or [systemd-resolved](../Systemd-resolved.md). The advantages of this setup is that DNS lookups will be cached, shortening resolve times, and DNS lookups of VPN hosts will be routed to the relevant VPN's DNS servers. This is especially useful if you are connected to more than one VPN.

> **Note:** If `/etc/resolv.conf` is a symlink to `/run/systemd/resolve/stub-resolv.conf`, `/run/systemd/resolve/resolv.conf`,`/lib/systemd/resolv.conf` or `/usr/lib/systemd/resolv.conf`, NetworkManager will choose systemd-resolved automatically. To use dnsmasq, you must first remove that symlink, then restart NetworkManager.

#### dnsmasq

Make sure [dnsmasq](https://archlinux.org/packages/?name=dnsmasq) has been installed. Then set `main.dns=dnsmasq` with a configuration file in `/etc/NetworkManager/conf.d/`:

`/etc/NetworkManager/conf.d/dns.conf`
```
[main]
dns=dnsmasq
```

Now run `nmcli general reload` as root. NetworkManager will automatically start dnsmasq and add `127.0.0.1` to `/etc/resolv.conf`. The original DNS servers can be found in `/run/NetworkManager/no-stub-resolv.conf`. You can verify dnsmasq is being used by doing the same DNS lookup twice with `drill example.com` and verifying the server and query times.

> **Note:**
> - You do not need to start `dnsmasq.service` or edit `/etc/dnsmasq.conf`. NetworkManager will start dnsmasq without using the systemd service and without reading the dnsmasq's default configuration file(s).
> - The dnsmasq instance started by NetworkManager will bind to `127.0.0.1:53`, you cannot run any other software (including `dnsmasq.service`) on the same address and port.

> **Tip:** To clear the DNS cache, [restart](../Help/Reading.md#control-of-systemd-units) `NetworkManager.service`.

##### Custom dnsmasq configuration

Custom configurations can be created for *dnsmasq* by creating configuration files in `/etc/NetworkManager/dnsmasq.d/`. For example, to change the size of the DNS cache (which is stored in RAM):

`/etc/NetworkManager/dnsmasq.d/cache.conf`
```
cache-size=1000
```

You can check the configuration file syntax with:

```
$ dnsmasq --test --conf-file=/dev/null --conf-dir=/etc/NetworkManager/dnsmasq.d
```

See [dnsmasq(8)](https://man.archlinux.org/man/dnsmasq.8) for all available options.

##### IPv6

> **The factual accuracy of this article or section is disputed.** **Reason:** This does not solve the issue because NetworkManager does not add `::1` to `/etc/resolv.conf`. Unless `@::1` is manually passed to drill, it will still fail with `Error: error sending query: No (valid) nameservers defined in the resolver`. (Discuss in [Talk:NetworkManager](https://wiki.archlinux.org/title/Talk:NetworkManager))

Enabling `dnsmasq` in NetworkManager may break IPv6-only DNS lookups (i.e. `drill -6 [hostname]`) which would otherwise work. In order to resolve this, creating the following file will configure *dnsmasq* to also listen to the IPv6 loopback:

`/etc/NetworkManager/dnsmasq.d/ipv6-listen.conf`
```
listen-address=::1
```

In addition, `dnsmasq` also does not prioritize upstream IPv6 DNS. Unfortunately NetworkManager does not do this ([Ubuntu Bug](https://bugs.launchpad.net/ubuntu/+source/network-manager/+bug/936712)). A workaround would be to disable IPv4 DNS in the NetworkManager config, assuming one exists.

##### DNSSEC

The dnsmasq instance started by NetworkManager by default will not validate [DNSSEC](../DNSSEC.md). To enable DNSSEC validation, thus breaking DNS resolution with name servers that do not support it, create the following configuration file:

`/etc/NetworkManager/dnsmasq.d/dnssec.conf`
```
conf-file=/usr/share/dnsmasq/trust-anchors.conf
dnssec
```

#### systemd-resolved

> **This article or section needs expansion.** **Reason:** NetworkManager 1.16 adds a new setting `main.systemd-resolved`[\[5\]](https://gitlab.freedesktop.org/NetworkManager/NetworkManager/commit/d4eb4cb45f41b1751cacf71da558bf8f0988f383) (enabled by default). It unconditionally sends DNS configuration to systemd-resolved. Related to "Preserving resolv.conf" from [systemd-resolved#DNS](../Systemd-resolved.md#dns)? (Discuss in [Talk:NetworkManager](https://wiki.archlinux.org/title/Talk:NetworkManager))

NetworkManager can use [systemd-resolved](../Systemd-resolved.md) as a DNS resolver and cache. Make sure that *systemd-resolved* is properly configured and that `systemd-resolved.service` is [started](../Help/Reading.md#control-of-systemd-units) before using it.

systemd-resolved will be used automatically if `/etc/resolv.conf` is a [symlink](../Systemd-resolved.md#dns) to `/run/systemd/resolve/stub-resolv.conf`, `/run/systemd/resolve/resolv.conf` or `/usr/lib/systemd/resolv.conf`.

You can enable it explicitly by setting `main.dns=systemd-resolved` with a configuration file in `/etc/NetworkManager/conf.d/`:

`/etc/NetworkManager/conf.d/dns.conf`
```
[main]
dns=systemd-resolved
```

#### DNS resolver with an openresolv subscriber

If [openresolv](../Openresolv.md) has a subscriber for your local [DNS resolver](../Domain_name_resolution.md#dns-servers), set up the subscriber and [configure NetworkManager to use openresolv](configuration.md#use-openresolv).

Because NetworkManager advertises a single "interface" to *resolvconf*, it is not possible to implement conditional forwarding between two NetworkManager connections. See [NetworkManager issue 153](https://gitlab.freedesktop.org/NetworkManager/NetworkManager/issues/153).

This can be partially mitigated if you set `private_interfaces="*"` in `/etc/resolvconf.conf`[\[6\]](https://roy.marples.name/projects/openresolv/configuration/). Any queries for domains that are not in search domain list will not get forwarded. They will be handled according to the local resolver's configuration, for example, forwarded to another DNS server or resolved recursively from the DNS root.

### Custom DNS servers

#### Setting custom global DNS servers

To set DNS servers for all connections, specify them in [NetworkManager.conf(5)](https://man.archlinux.org/man/NetworkManager.conf.5) using the syntax `servers=serveripaddress1,serveripaddress2,serveripaddress3` in a section named `[global-dns-domain-*]`. For example:

`/etc/NetworkManager/conf.d/dns-servers.conf`
```
[global-dns-domain-*]
servers=::1,127.0.0.1
```

> **Note:**
> - If you use [NetworkManager's dnsmasq or systemd-resolved plugin](configuration.md#dns-caching-and-conditional-forwarding) or [openresolv subscribers](configuration.md#dns-resolver-with-an-openresolv-subscriber), then do not specify loopback addresses with the `servers=` option, it can break DNS resolution.
> - The specified servers do not get sent to [systemd-resolved](../Systemd-resolved.md), the connection's DNS servers are used instead. See [NetworkManager issue 1366](https://gitlab.freedesktop.org/NetworkManager/NetworkManager/-/issues/1366) and [systemd issue 33754](https://github.com/systemd/systemd/issues/33754).

#### Setting custom DNS servers in a connection

##### Setting custom DNS servers in a connection (GUI)

Setup will depend on the type of front-end used; the process usually involves right-clicking on the applet, editing (or creating) a profile, and then choosing DHCP type as *Automatic (specify addresses)*. The DNS addresses will need to be entered and are usually in this form: `127.0.0.1, DNS-server-one, ...`.

##### Setting custom DNS servers in a connection (nmcli / connection file)

To set up DNS Servers per connection, you change the `ipv4.dns` and `ipv6.dns` settings (and their associated `dns-search` and `dns-options`) in the [connection settings](usage.md#edit-a-connection).

If `method` is set to `auto` (when you use DHCP/RA), you need to set `ignore-auto-dns` to `yes`.

To use DNS over TLS ([requires systemd-resolved](configuration.md#systemd-resolved)), specify the DNS servers using the syntax `dns=ip.address#servername;` and additionally set the `connection.dns-over-tls` setting to `2`. For example, to use Quad9:

`/etc/NetworkManager/system-connections/Example Wi-Fi.nmconnection`
```
...
[connection]
...
dns-over-tls=2

[ipv4]
...
dns=9.9.9.9#dns.quad9.net;149.112.112.112#dns.quad9.net;
ignore-auto-dns=true

[ipv6]
...
dns=2620:fe::fe#dns.quad9.net;2620:fe::9#dns.quad9.net;
ignore-auto-dns=true
```

> **Note:** This example uses Quad9. Replace it with a DNS resolver you trust. See [Domain name resolution#Third-party DNS services](../Domain_name_resolution.md#third-party-dns-services).

### /etc/resolv.conf

NetworkManager's `/etc/resolv.conf` management mode is configured with the `main.rc-manager` setting. [networkmanager](https://archlinux.org/packages/?name=networkmanager) sets it to `symlink` as opposed to the upstream default `auto`. The setting and its values are documented in the [NetworkManager.conf(5)](https://man.archlinux.org/man/NetworkManager.conf.5) man page.

> **Tip:** Using openresolv allows NetworkManager to coexist with other *resolvconf* supporting software or, for example, to run a local DNS caching and split-DNS resolver for which openresolv has a [subscriber](../Openresolv.md#subscribers). Note that conditional forwarding is [not yet fully supported](https://gitlab.freedesktop.org/NetworkManager/NetworkManager/issues/153) when using NetworkManager with openresolv.

*NetworkManager* also offers hooks via so called dispatcher scripts that can be used to alter the `/etc/resolv.conf` after network changes. See [#Network services with NetworkManager dispatcher](network-services-with-networkmanager-dispatcher.md) and [NetworkManager(8)](https://man.archlinux.org/man/NetworkManager.8) for more information.

> **Note:**
> - If NetworkManager is configured to use either [dnsmasq](configuration.md#dnsmasq) or [systemd-resolved](configuration.md#systemd-resolved), then the appropriate loopback addresses will be written to `/etc/resolv.conf`.
> - The `resolv.conf` file NetworkManager writes or would write to `/etc/resolv.conf` can be found at `/run/NetworkManager/resolv.conf`.
> - A `resolv.conf` file with the acquired name servers and search domains can be found at `/run/NetworkManager/no-stub-resolv.conf`.

#### Unmanaged /etc/resolv.conf

To stop NetworkManager from touching `/etc/resolv.conf`, set `main.dns=none` with a configuration file in `/etc/NetworkManager/conf.d/`:

`/etc/NetworkManager/conf.d/dns.conf`
```
[main]
dns=none
```

> **Tip:** You might also want to set `main.systemd-resolved=false`, so that NetworkManager does not send the DNS configuration to [systemd-resolved](../Systemd-resolved.md).

> **Note:** See [#DNS caching and conditional forwarding](configuration.md#dns-caching-and-conditional-forwarding), to configure NetworkManager using other DNS backends like [dnsmasq](../Dnsmasq.md) and [systemd-resolved](../Systemd-resolved.md), instead of using `main.dns=none`.

After that `/etc/resolv.conf` might be a broken symlink that you will need to remove. Then, just create a new `/etc/resolv.conf` file.

#### Use openresolv

> **Note:** NetworkManager does not support using systemd-resolved's *resolvconf* interface ([resolvectl(1) § COMPATIBILITY WITH RESOLVCONF(8)](https://man.archlinux.org/man/resolvectl.1#COMPATIBILITY_WITH_RESOLVCONF%288%29)) which is provided by [systemd-resolvconf](https://archlinux.org/packages/?name=systemd-resolvconf).
> - Do not set `main.rc-manager=resolvconf` when using [systemd-resolved](../Systemd-resolved.md), instead make sure to [correctly create the /etc/resolv.conf symlink](../Systemd-resolved.md#dns) or [configure NetworkManager to use systemd-resolved explicitly](configuration.md#systemd-resolved).
> - Make sure the [systemd-resolvconf](https://archlinux.org/packages/?name=systemd-resolvconf) package is not installed when systemd-resolved is not used. Unless `systemd-resolved.service` started, it will break all networking software (not just NetworkManager) that use resolvconf.

To configure NetworkManager to use [openresolv](../Openresolv.md), set `main.rc-manager=resolvconf` with a configuration file in `/etc/NetworkManager/conf.d/`:

`/etc/NetworkManager/conf.d/rc-manager.conf`
```
[main]
rc-manager=resolvconf
```

## Firewall

You can [assign a firewalld zone](../Firewalld.md#using-networkmanager-to-manage-zones) based on your current connection. For example a restrictive firewall when at work, and a less restrictive one when at home.

This can also be done with [NetworkManager dispatcher](network-services-with-networkmanager-dispatcher.md).
