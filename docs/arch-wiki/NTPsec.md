---
title: "NTPsec"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/NTPsec"
license: "GFDL-1.3-or-later"
aliases: ["NTPSec"]
categories: ["Network Time Protocol"]
revision: 872295
updated: "2026-04-27"
---

# NTPsec

**Related articles**

- [Network Time Protocol daemon](Network_Time_Protocol_daemon.md)
- [Time synchronization](System_time.md#time-synchronization)

The NTP is an unencrypted UDP based protocol and has been [abused](https://www.youtube.com/watch?v=hkw9tFnJk8k) for attacks in the past. There have been [several](https://github.com/ioerror/tlsdate) [attempts](https://www.imperialviolet.org/2016/09/19/roughtime.html) to provide replacements, however the difficult nature of the protocol and its usage make this quite challenging. While the NTP provides capabilities for encryption, they have been proven to be [unreliable](https://translate.google.com/translate?hl=en&sl=de&u=https://www.golem.de/news/tls-gcm-gefahr-durch-doppelte-nonces-1605-121005.html&prev=search). With [NTPsec](https://ntpsec.org/) a ['secure'](https://docs.ntpsec.org/latest/ntpsec.html) replacement is possible.

## Installation

You can install NTPsec via the [ntpsec](https://aur.archlinux.org/packages/ntpsec/) (AUR) package.

It is necessary to import a new GPG key to your keyring with:

`$ gpg --recv-keys 5A22E330161C3978`
```
gpg: key 5A22E330161C3978: 6 signatures not checked due to missing keys
gpg: key 5A22E330161C3978: public key "NTPsec Contact <contact@ntpsec.org>" imported
gpg: marginals needed: 3  completes needed: 1  trust model: pgp
gpg: depth: 0  valid:   8  signed:   0  trust: 0-, 0q, 0n, 0m, 0f, 8u
gpg: next trustdb check due at 2019-12-03
gpg: Total number processed: 1
gpg:               imported: 1
```

## Starting the service

Normally [start/enable](Help/Reading.md#control-of-systemd-units) the `ntpd.service`.

> **Note:** Currently, [ntpsec](https://aur.archlinux.org/packages/ntpsec/) (AUR) will only uninstall [ntp](https://archlinux.org/packages/?name=ntp) during its installation. If you were using [another NTP implementation](System_time.md#time-synchronization), make sure to [stop/disable](Systemd.md#using-units) the service

## Enable NTS

[NTS](https://tools.ietf.org/html/rfc8915) is a method for using TLS/SSL to authenticate NTP traffic on the net

> **Note:** The NTP Pool and the Arch NT Pool does not currently support NTS.

Append the keyword `nts` to the end of your server lines. Do this only for servers that speak NTS. If the server uses a port other than `4460` for NTS key exchange, you also need to specify the port number.

For example:

`/etc/ntp.d/use-pool`
```
server time.cloudflare.com         nts iburst
server virginia.time.system76.com  nts iburst
server nts.netnod.se:4460          nts iburst
```

Here is [an unofficial list of NTP servers supporting NTS](https://github.com/jauderho/nts-servers).

> **Warning:** You should not pick some random hosts from the Internet but ask your local authorities, other public entities, or corporations with existing NTP service to add NTS.

## See also

- [Wikipedia:Network Time Protocol#NTPsec](https://en.wikipedia.org/wiki/Network_Time_Protocol#NTPsec)
- [NTS-QuickStart](https://docs.ntpsec.org/latest/NTS-QuickStart.html)
