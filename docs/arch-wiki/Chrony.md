---
title: "chrony"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Chrony"
license: "GFDL-1.3-or-later"
categories: ["Network Time Protocol"]
revision: 888900
updated: "2026-10-27"
---

# chrony

[chrony](https://chrony-project.org/) is a client and server implementing the [Network Time Protocol (NTP)](System_time.md#time-synchronization). It is roaming friendly and designed specifically for systems that are not online all the time. It can also keep track of hardware clock (RTC) drift. See the project's [list of features](https://chrony-project.org/comparison.html) for further details.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [chrony](https://archlinux.org/packages/?name=chrony) package.

## Configuration

The package installs a commented `/etc/chrony.conf` configuration file. The smallest useful configuration file (using IP addresses instead of hostnames) would look something like:

`/etc/chrony.conf`
```
server 1.2.3.4 offline
server 5.6.7.8 offline
server 9.10.11.12 offline
driftfile /var/lib/chrony/drift
rtconutc

rtcsync
```

The `rtcsync` option sets the RTC, but throws out RTC drift tracking with an alternative `rtcfile`, see [#Real-Time Clock](Chrony.md#real-time-clock) below.

See also the [project FAQ](https://chrony-project.org/documentation.html) and the [chronyc(1)](https://man.archlinux.org/man/chronyc.1), [chrony.conf(5)](https://man.archlinux.org/man/chrony.conf.5), [chronyd(8)](https://man.archlinux.org/man/chronyd.8) manual pages.

### NTP Servers

The first thing you define in your `/etc/chrony.conf` are the servers your machine will synchronize to. NTP servers are classified in a hierarchical system with many levels called *strata*: the devices which are considered independent time sources are classified as *stratum 0* sources; the servers directly connected to *stratum 0* devices are classified as *stratum 1* sources; servers connected to *stratum 1* sources are then classified as *stratum 2* sources and so on.

It has to be understood that a server's stratum cannot be taken as an indication of its accuracy or reliability. Typically, stratum 2 servers are used for general synchronization purposes: if you do not already know the servers you are going to connect to, you should use the [pool.ntp.org](https://www.ntppool.org/en/) servers ([alternate link](https://support.ntp.org/bin/view/Servers/NTPPoolServers)) and choose the server pool that is closest to your location.

The following lines tell chrony to pick 4 sources from the NTP pool (chrony has special handling of pools, so as to not confuse its tracking of server-side drift), and use a burst behavior on startup:

```
pool 2.arch.pool.ntp.org iburst maxsources 4
```

#### Offline computers

If your computer is not connected to the internet on startup, it is recommended to use the *offline* option to tell chrony not to try to connect to the servers, until it has been given the go:

```
pool 2.arch.pool.ntp.org iburst maxsources 4 offline
```

#### Using NTS servers

Since version 4.0 [\[1\]](https://git.tuxfamily.org/chrony/chrony.git/tree/NEWS?id=4.0#n6), chrony supports [Network Time Security (NTS)](https://www.networktimesecurity.org/), a cryptographically secured variety of NTP. To use it, add an NTS-secured server, and specify `nts` at the end, like so:

```
server time.cloudflare.com iburst nts
```

You can find a maintained list of known NTS-supporting servers at <https://github.com/jauderho/nts-servers>.

With the `authselectmode` option in `/etc/chrony.conf` the NTS policy can be configured.

### Real-Time Clock

During boot the initial time is read from the hardware real-time clock (RTC) and the system time is then set, and synchronised over a period of minutes once the chrony daemon has been running for a while. If the hardware clock is out of sync then the initial system time can be some minutes away from the true time. Chrony.conf has three different mechanisms for handling the RTC:

- The first mechanism is `rtcsync`, which simply writes the current time to the RTC periodically. This is the classical method used by ntpd, but turns off RTC drift tracking: this is bad for intermittently running desktops, which does a lot of time-keeping on the RTC.
- The second mechanism is `rtcautotrim`, which overwrites the RTC time only if it goes above a difference threshold. This method can be used with `rtcfile`, which allows for keeping track of RTC error.
- The final mechanism is to do nothing about the RTC, but record its error and drift in `rtcfile`. The RTC time will stay wrong, but the system time will become correct as chrony has an idea of how wrong it is. The `rtctrim` *command* in chronyc can still sync the RTC as needed:

```
# chronyc
chronyc> trimrtc
200 OK
chronyc> quit
```

> **Note:** `rtcsync` and `rtcfile` cannot be used at the same time. Using `rtcfile` also prevents tools like `hwclock` and `timedatectl` from accessing the RTC. See [chrony.conf(5) § System clock](https://man.archlinux.org/man/chrony.conf.5#System_clock) for details.

In addition, `rtconutc` describes whether RTC runs on UTC.

#### Example: intermittently running desktops

> **The factual accuracy of this article or section is disputed.** **Reason:** This example needs to align with [System time#Automatic syncing](System_time.md#automatic-syncing) or changed. (Discuss in [Talk:Chrony#For intermittently running desktops 2](https://wiki.archlinux.org/title/Talk:Chrony#For_intermittently_running_desktops_2))

An intermittently running desktop would require the use of `rtcfile` to keep track of RTC error. A machine running Arch Linux for five years, accumulated a 300 s error within the RTC. After a reboot it took chrony a long time to adjust this difference using the above configuration. If we go for the below instead:

> **Note:** `/etc/sysconfig` is not available by default and must be created.

`/etc/sysconfig/chronyd`
```
OPTIONS='-r -s'
```

`/etc/chrony.conf`
```
dumpdir /var/lib/chrony
rtcfile /var/lib/chrony/rtc
```

This keeps, interestingly, the RTC still out-of-date, but after each re-start, chrony adjusts the accumulated error of the RTC and the system time is quite synchronous to NTP even shortly after a start.

RTC remains out-of-date because we forgot to add the `rtcautotrim` line telling chrony to adjust the RTC. If we do add it, both the RTC and the system time will become correct.

### Other interesting options

Usefulness:

- `makestep`: allow chrony to change the time by abrupt sets instead of frequency adjustments. Doing so may surprise running programs, but helps to fix large errors. `makestep 0.1 3` may be desirable for computers that are often offline: only the first three changes will be stepped, so surprises are limited to computer startup.

Precision:

- `server` and `pool`: `xleave` and `presend` may help increase accuracy without any compatibility cost.
- `hwtimestamp`: some network interface cards can timestamp its packages to account for delays in the network stack. Use `hwtimestamp *` to turn it on: this will not do anything on adapters without such support.
- `tempcomp`: keep track of the relationship between software clock errors (usually due to motherboard crystal temperature changes) and a temperature sensor. For those desiring ultimate precision.

## Usage

### Starting chronyd

[Enable/start](Help/Reading.md#control-of-systemd-units) the packaged `chronyd.service` and `chrony-wait.service`. The first starts the daemon and the second lets [systemd](Systemd.md) signal time synchronisation status to other services which depend on it.

> **Note:**
> - `systemd-timesyncd.service` is in conflict with `chronyd`, so you need to [disable](Help/Reading.md#control-of-systemd-units) it first if you want to [enable](Help/Reading.md#control-of-systemd-units) `chronyd` properly.

### Telling chronyd an internet connection has been made

If you are connected to the internet, run:

```
# chronyc
chronyc> online
200 OK
chronyc> exit
```

You may also be interested in the `activity` option to display status:

```
# chronyc activity
200 OK
3 sources online
0 sources offline
0 sources doing burst (return to online)
0 sources doing burst (return to offline)
0 sources with unknown address
```

Chrony should now connect to the configured time servers and update your clock if needed. To tell chrony that you are not connected to the Internet anymore, execute the following:

```
# chronyc offline
200 OK

# chronyc activity
200 OK
0 sources online
3 sources offline
0 sources doing burst (return to online)
0 sources doing burst (return to offline)
0 sources with unknown address
```

The online/offline status can be automatically handled by dispatcher services for [networkmanager](https://archlinux.org/packages/?name=networkmanager) and [connman](https://archlinux.org/packages/?name=connman), see below.

### Checking configured NTP servers

To check which NTP servers chrony is actually using and how precise they are:

```
$ chronyc sources -a -v

  .-- Source mode  '^' = server, '=' = peer, '#' = local clock.
 / .- Source state '*' = current best, '+' = combined, '-' = not combined,
| /             'x' = may be in error, '~' = too variable, '?' = unusable.
||                                                 .- xxxx [ yyyy ] +/- zzzz
||      Reachability register (octal) -.           |  xxxx = adjusted offset,
||      Log2(Polling interval) --.      |          |  yyyy = measured offset,
||                                \     |          |  zzzz = estimated error.
||                                 |    |           \
MS Name/IP address         Stratum Poll Reach LastRx Last sample               
===============================================================================
^+ ptbnts1.ptb.de                1   6   377    50    -38us[  -13us] +/- 8723us
^* ptbnts2.ptb.de                1   6   377    49  +2061ns[  +27us] +/- 7538us
^+ nts.ntp.se                    2   6   377    51   +594us[ +619us] +/-   15ms
^+ nts.sth1.ntp.se               2   6   377    51   +655us[ +680us] +/-   15ms
^+ nts.sth2.ntp.se               2   6   377    53   +991us[+1016us] +/-   15ms
^+ time.cloudflare.com           3   6   377    49  -1250us[-1250us] +/-   10ms
```

## Notifying network state

If you have specified your pools as offline in `chrony.conf`, you need to tell *chrony* that the network status has changed.

You can either use *chronyc* to notify *chrony* that your network configuration has changed, or you can use a dispatcher for your relevant network configuration manager.

### NetworkManager

*chronyd* can go into online/offline mode along with a network connection through the use of [NetworkManager's dispatcher scripts](NetworkManager/network-services-with-networkmanager-dispatcher.md). Create some dispatcher using the shipped upstream NetworkManager dispatcher:

```
cp /usr/share/doc/chrony/examples/chrony.nm-dispatcher.onoffline /etc/NetworkManager/dispatcher.d/20-chrony-onoffline.sh
chmod 700 /etc/NetworkManager/dispatcher.d/20-chrony-onoffline.sh
```

You can alternatively install [networkmanager-dispatcher-chrony](https://aur.archlinux.org/packages/networkmanager-dispatcher-chrony/) (AUR) from the AUR.

### netctl

Install [netctl-dispatcher-chrony](https://aur.archlinux.org/packages/netctl-dispatcher-chrony/) (AUR) from the AUR. This adds a hook to netctl which is run automatically for any connection.

### dhcpcd

Create the following hook:

`/etc/dhcpcd.exit-hook`
```
if $if_up; then
	chronyc online
elif $if_down; then
	chronyc offline
fi
```

See [dhcpcd-run-hooks(8)](https://man.archlinux.org/man/dhcpcd-run-hooks.8)

## See also

- [System time](System_time.md) (for more information on computer timekeeping)
- <https://chrony-project.org/>
- <https://www.ntp.org/>
- <https://support.ntp.org/bin/view/Main/WebHome>
- <https://www.ntppool.org/en/>
- <https://www.eecis.udel.edu/~mills/ntp/html/index.html>
- <https://www.akadia.com/services/ntp_synchronize.html>
