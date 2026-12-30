---
title: "Avahi"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Avahi"
license: "GFDL-1.3-or-later"
aliases: ["MDNS", "Zeroconf"]
categories: ["Multicast DNS"]
revision: 888963
updated: "2026-10-28"
---

# Avahi

From [Wikipedia:Avahi (software)](https://en.wikipedia.org/wiki/Avahi_%28software%29):

[Avahi](https://avahi.org/) is a free [Zero-configuration networking](https://en.wikipedia.org/wiki/Zero-configuration_networking) (zeroconf) implementation, including a system for multicast DNS/DNS-SD service discovery. It allows programs to publish and discover services and hosts running on a local network with no specific configuration. For example you can plug into a network and instantly find printers to print to, files to look at and people to talk to. It is licensed under the GNU Lesser General Public License (LGPL).

## Installation

[Install](Help/Reading.md#installation-of-packages) the [avahi](https://archlinux.org/packages/?name=avahi) package and [enable](Help/Reading.md#control-of-systemd-units) the `avahi-daemon.service` or `avahi-daemon.socket` if you want to use the [socket activation](Systemd.md#socket-activation).

> **Note:** [systemd-resolved](Systemd-resolved.md) has a built-in mDNS service, make sure to [disable systemd-resolved's multicast DNS resolver/responder](Systemd-resolved.md#mdns) or [disable](Help/Reading.md#control-of-systemd-units) `systemd-resolved.service` entirely before using Avahi.

## Using Avahi

### Hostname resolution

Avahi provides local hostname resolution using a "*hostname*.local" naming scheme. To enable it, install the [nss-mdns](https://archlinux.org/packages/?name=nss-mdns) package and [start/enable](Help/Reading.md#control-of-systemd-units) `avahi-daemon.service`.

Then, edit the file `/etc/nsswitch.conf` and change the `hosts` line to include `mdns_minimal [NOTFOUND=return]` before `resolve` and `dns`:

```
hosts: mymachines mdns_minimal [NOTFOUND=return] resolve [!UNAVAIL=return] files myhostname dns
```

> **Note:**
> - If you experience slowdowns in resolving `.local` hosts (or you do not want to use IPv6) try to use `mdns4_minimal` and `mdns4` instead of `mdns_minimal` and `mdns` respectively.
> - The line above makes `nss-mdns` authoritative for the `.local` domain, unless your unicast DNS server responds to `SOA` queries for the top level `local` name, or if the request has more than two labels. See `nss-mdns` [activation notes](https://github.com/lathiat/nss-mdns/blob/master/README.md#activation).
>   - [systemd-resolved](Systemd-resolved.md) responds to these queries even if its mDNS support is disabled. See [#systemd-resolved prevents nss-mdns from working](Avahi.md#systemd-resolved-prevents-nss-mdns-from-working).
>   - More info about nss configuration can be found on [nss-mymachines(8)](https://man.archlinux.org/man/nss-mymachines.8) and in [Avahi docs](https://github.com/lathiat/nss-mdns/blob/master/README.md#activation).

#### Configuring mDNS for custom TLD

The `mdns_minimal` module handles queries for the `.local` TLD only. Note the `[NOTFOUND=return]`, which specifies that if `mdns_minimal` cannot find `*.local`, it will not continue to search for it in `dns`, `myhostname`, etc.

In case you want Avahi to support other TLDs, you should:

- replace `mdns_minimal [NOTFOUND=return]` with the full `mdns` module. There also are IPv4-only and IPv6-only modules `mdns[46](_minimal)`
- customize `/etc/avahi/avahi-daemon.conf` with the `domain-name` of your choice
- whitelist Avahi custom TLDs in `/etc/mdns.allow`

#### Tools

Avahi includes several utilities which help you discover the services running on a network. For example, run this to discover services in your network:

```
$ avahi-browse --all --ignore-local --resolve --terminate
```

If this command yields nothing, it is likely due to a [firewall](Category/Firewalls.md) blocking mDNS traffic.

If you just want to do an mDNS query to resolve a .local hostname to an IP address (similar to *dig* or *nslookup*), use:

```
$ avahi-resolve-host-name some-host-name.local
```

Note that the `getent hosts` command can do both DNS and mDNS lookups.

The Avahi Zeroconf Browser `avahi-discover` shows the various services on your network. Note that it needs Avahi's optional dependencies [gtk3](https://archlinux.org/packages/?name=gtk3), [python-dbus](https://archlinux.org/packages/?name=python-dbus) and [python-gobject](https://archlinux.org/packages/?name=python-gobject). You can also browse SSH and VNC Servers using `bssh` and `bvnc` respectively.

### Firewall

Be sure to open UDP port `5353` if you are using a [firewall](Category/Firewalls.md).

### Link-Local (Bonjour/Zeroconf) chat

Avahi can be used for Bonjour protocol support under Linux. Check [Wikipedia:Comparison of instant messaging clients](https://en.wikipedia.org/wiki/Comparison_of_instant_messaging_clients) or [List of applications/Internet#Instant messaging clients](List_of_applications/Internet/communication.md#instant-messaging-clients) for a list of clients supporting the Bonjour protocol.

### Obtaining IPv4LL IP address

> **This article or section is a candidate for merging with [dhcpcd](Dhcpcd.md).** **Notes:** should be merged into the main page (Discuss in [Talk:Avahi](https://wiki.archlinux.org/title/Talk:Avahi))

The [dhcpcd](Dhcpcd.md) client can attempt to obtain an IPv4LL address if it failed to get one via DHCP. By default this option is disabled. To enable it, comment noipv4ll string:

`/etc/dhcpcd.conf`
```
...
#noipv4ll
...
```

Alternatively, run `avahi-autoipd`:

```
# avahi-autoipd -D
```

## Adding services

Avahi advertises the services whose `*.service` files are found in `/etc/avahi/services`. Files in this directory must be readable by the `avahi` user/group.

If you want to advertise a service for which there is no `*.service` file, it is very easy to create your own. As an example, let us say you wanted to advertise a quote of the day (QOTD) service operating per [RFC:865](https://tools.ietf.org/html/rfc865) on TCP port `17` which you are running on your machine

The first thing to do is to determine the `<type>`. [avahi.service(5)](https://man.archlinux.org/man/avahi.service.5) indicates that the type should be "the DNS-SD service type for this service. e.g. '\_http.\_tcp'". Since the [DNS-SD register was merged into the IANA register in 2010](https://www.dns-sd.org/ServiceTypes.html), we look for the service name on the [IANA register](https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml) or in `/etc/services` file. The service name shown there is `qotd`. Since we are running QOTD on tcp, we now know the service is `_qotd._tcp` and the port (per IANA and RFC 865) is `17`.

Our service file is thus:

`qotd.service`
```
<?xml version="1.0" standalone='no'?><!--*-nxml-*-->
<!DOCTYPE service-group SYSTEM "avahi-service.dtd">

<service-group>

  <name replace-wildcards="yes">%h</name>

  <service>
    <type>_qotd._tcp</type>
    <port>17</port>
  </service>

</service-group>
```

For more complicated scenarios, such as advertising services running on a different server, DNS sub-types and so on, consult [avahi.service(5)](https://man.archlinux.org/man/avahi.service.5).

Keep in mind that Avahi does not support arbitrary strings in the \<type> field, you can only set values known in [service database of Avahi](https://github.com/lathiat/avahi/blob/master/service-type-database/service-types). If you want to register something custom you will likely have to edit the database definition, build an updated version and distribute it to your hosts.

### SSH

Avahi comes with an example service file to advertise an SSH server. To enable it:

```
# cp /usr/share/doc/avahi/ssh.service /etc/avahi/services/
```

### File sharing

#### NFS

If you have an [NFS](NFS.md) share set up, you can use Avahi to be able to automount them in Zeroconf-enabled browsers (such as Konqueror on KDE and Finder on macOS) or file managers such as [GNOME/Files](GNOME/Files.md).

Create a `.service` file in `/etc/avahi/services` with the following contents:

`/etc/avahi/services/nfs_Zephyrus_Music.service`
```
<?xml version="1.0" standalone='no'?>
<!DOCTYPE service-group SYSTEM "avahi-service.dtd">
<service-group>
  <name replace-wildcards="yes">NFS Music Share on %h</name>
  <service>
    <type>_nfs._tcp</type>
    <port>2049</port>
    <txt-record>path=/data/shared/Music</txt-record>
  </service>
</service-group>
```

The port is correct if you have *insecure* as an option in your `/etc/exports`; otherwise, it needs to be changed (note that *insecure* is needed for macOS clients). The path is the path to your export, or a subdirectory of it. For some reason the automount functionality has been removed from Leopard, however [a script is available](http://www.macosxhints.com/article.php?story=20071116042238744). This was based upon [this post](https://web.archive.org/web/20110113180402/https://ubuntuforums.org/showthread.php?p=4387032#post4387032#post4387032).

#### Samba

With the Avahi daemon running on both the server and client, the file manager on the client should automatically find the server.

#### Vsftpd

You can also auto-discover regular FTP servers, such as [vsftpd](Very_Secure_FTP_Daemon.md). Install the [vsftpd](https://archlinux.org/packages/?name=vsftpd) package and change the settings of vsftpd according to your own personal preferences (see [vsftpd.conf(5)](https://man.archlinux.org/man/vsftpd.conf.5)).

Create a `.service` file in `/etc/avahi/services` with the following contents:

`/etc/avahi/services/ftp.service`
```
<?xml version="1.0" standalone='no'?>
<!DOCTYPE service-group SYSTEM "avahi-service.dtd">
<service-group>
  <name>FTP file sharing</name>
  <service>
    <type>_ftp._tcp</type>
    <port>21</port>
  </service>
</service-group>
```

The FTP server should now be advertised by Avahi. You should now be able to find the FTP server from a file manager on another computer in your network. You might need to enable [#Hostname resolution](Avahi.md#hostname-resolution) on the client.

## Troubleshooting

### Hostname changes with appending incrementing numbers

This can happen if [systemd-resolved's multicast DNS responder](Systemd-resolved.md#mdns) is active at the same time as Avahi: both announce reverse (PTR) records for the same addresses under different host names, which Avahi treats as a name conflict. Set `MulticastDNS=resolve` as described in [systemd-resolved#mDNS](Systemd-resolved.md#mdns), then [restart](Help/Reading.md#control-of-systemd-units) `systemd-resolved.service` followed by `avahi-daemon.service`.

Independently of systemd-resolved, this is also a [known bug](https://github.com/lathiat/avahi/issues/117) in Avahi caused by a hostname race condition. One possible workaround is [disabling IPv6](https://github.com/lathiat/avahi/issues/117#issuecomment-302849130) to attempt to prevent the race condition. If multiple interfaces are present [use allow-interfaces](https://github.com/lathiat/avahi/issues/117#issuecomment-401225716) to limit Avahi to a single interface. Another possible workaround is to [disable the cache](https://github.com/lathiat/avahi/issues/117#issuecomment-442201162) to prevent Avahi from checking for host name conflicts altogether, but this prevents Avahi from performing lookups.

### systemd-resolved prevents nss-mdns from working

*nss-mdns* only works if the DNS server listed in `/etc/resolv.conf` returns `NXDOMAIN` to SOA queries for the "local" domain.[\[1\]](https://github.com/lathiat/nss-mdns/blob/master/README.md#activation)

Check if your configured DNS server answers the SOA query for the "local" domain with `NXDOMAIN` first. For example:

```
$ host -t SOA local
```

If the DNS server responds with `NXDOMAIN`, you do not need to follow the steps below. Avahi should be able to find resources in the network normally, even if using [systemd-resolved](Systemd-resolved.md).

In older versions of [systemd-resolved](Systemd-resolved.md) the global setting for `MulticastDNS=no` in [resolved.conf(5)](https://man.archlinux.org/man/resolved.conf.5) lead to Avahi-incompatible response codes for the "local" domain. This resulted in Avahi not finding resources (printers) correctly. See [systemd issue 21659](https://github.com/systemd/systemd/issues/21659) for reference.

However, if the DNS query above fails to return `NXDOMAIN` for the "local" domain, you can use the full `mdns` NSS module instead of `mdns_minimal` and create `/etc/mdns.allow` to allow only the "local" domain. For example:

`/etc/nsswitch.conf`
```
hosts: mymachines mdns [NOTFOUND=return] resolve [!UNAVAIL=return] files myhostname dns
```

`/etc/mdns.allow`
```
.local.
.local
```

> **Note:** The above solution will break reverse lookups in networking utilities such as [mtr](https://archlinux.org/packages/?name=mtr) and [traceroute](https://archlinux.org/packages/?name=traceroute). These applications will attempt to do a reverse lookup via Avahi and time out instead of falling back to other DNS services. This seems similar to [Debian issue 433943](https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=433943) where the recommendation is, unfortunately, to use `mdns_minimal` instead of `mdns`.

### ECONNREFUSED (Connection refused) on avahi socket

If your Avahi instance starts and operates correctly, but nss does not seem to forward requests to mdns, this may be caused by stuck socket `/run/avahi-daemon/socket`. This can be verified e.g. with strace. In this case you may have to [restart](Help/Reading.md#control-of-systemd-units) both `avahi-daemon.service` and `avahi-daemon.socket` to make it work correctly.

## See also

- [Avahi](https://avahi.org/) - Official project website
- [Wikipedia:Avahi (software)](https://en.wikipedia.org/wiki/Avahi_%28software%29)
- [iTunes (includes Bonjour)](https://www.apple.com/itunes/download/) - Enable Zeroconf on Windows
- <http://www.zeroconf.org/>
