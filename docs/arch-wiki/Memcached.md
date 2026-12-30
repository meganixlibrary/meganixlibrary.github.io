---
title: "Memcached"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Memcached"
license: "GFDL-1.3-or-later"
categories: ["Database management systems"]
revision: 819162
updated: "2024-10-19"
---

# Memcached

**Related articles**

- [Redis](Valkey.md)

From [Wikipedia](https://en.wikipedia.org/wiki/Memcached):

Memcached (pronunciation: mem-cashed, mem-cash-dee) is a general-purpose distributed memory caching system. It is often used to speed up dynamic database-driven websites by caching data and objects in RAM to reduce the number of times an external data source (such as a database or API) must be read.

The system uses a client–server architecture. The servers maintain a key–value associative array; the clients populate this array and query it by key. Keys are up to 250 bytes long and values can be at most 1 megabyte in size.

Clients use client-side libraries to contact the servers which, by default, expose their service at port 11211. Both TCP and UDP are supported. Each client knows all servers; the servers do not communicate with each other. If a client wishes to set or read the value corresponding to a certain key, the client's library first computes a hash of the key to determine which server to use. This gives a simple form of sharding and scalable shared-nothing architecture across the servers.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [memcached](https://archlinux.org/packages/?name=memcached) package.

## Configuration

Memcached defaults to listening only on TCP. `-l` allows you to bind to specific interfaces or IP addresses. By default, memcached listens for connections only on local network interfaces. It may be preferred to change the `-l` option to allow listening on external addresses instead. See [memcached(1)](https://man.archlinux.org/man/memcached.1).

[Edit](Systemd.md#editing-provided-units) `memcached.service` to change the parameter.

Then [start](Help/Reading.md#control-of-systemd-units) and/or [enable](Help/Reading.md#control-of-systemd-units) `memcached.service`.

## Client-side software

- C/C++: [libmemcached-awesome](https://archlinux.org/packages/?name=libmemcached-awesome)
- Python: [python-binary-memcached](https://aur.archlinux.org/packages/python-binary-memcached/) (AUR), [python-memcached](https://archlinux.org/packages/?name=python-memcached), [python-pylibmc](https://archlinux.org/packages/?name=python-pylibmc)
- Perl: [perl-cache-memcached](https://archlinux.org/packages/?name=perl-cache-memcached)
- Gambas: [gambas3-gb-memcached](https://archlinux.org/packages/?name=gambas3-gb-memcached)

## See also

- [unix.stackexchange.com](https://unix.stackexchange.com/questions/176916/where-is-the-memcached-configuration-file-in-archlinux)
- [Github wiki Configuring Server](https://github.com/memcached/memcached/wiki/ConfiguringServer)
