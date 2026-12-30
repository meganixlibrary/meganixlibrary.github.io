---
title: "Valkey"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Valkey"
license: "GFDL-1.3-or-later"
aliases: ["Redis"]
categories: ["Database management systems"]
revision: 846000
updated: "2025-09-01"
---

# Valkey

From [Wikipedia:Valkey](https://en.wikipedia.org/wiki/Valkey):

Valkey is an open-source in-memory key–value database, used as a distributed cache and message broker, with optional durability.

> **Tip:** [valkey](https://archlinux.org/packages/?name=valkey) is a community-driven fork of Redis that was created after Redis Inc.'s license change. It aims to be a drop-in replacement while remaining under a permissive open-source license.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [valkey](https://archlinux.org/packages/?name=valkey) package.

[Start/enable](Help/Reading.md#control-of-systemd-units) `valkey.service`.

### Client-side software

- Python: [python-redis](https://archlinux.org/packages/?name=python-redis)
- PHP: [php-redis](https://archlinux.org/packages/?name=php-redis)
- C: [hiredis](https://archlinux.org/packages/?name=hiredis)

## Configuration

The Valkey configuration file is well-documented and located at `/etc/valkey/valkey.conf`.

- Accept connections on the specified port (default is 6379), specify `port 0` to disable listening on TCP:

```
port 6379
```

### Listen on socket

Using Valkey over a Unix socket may give a performance increase, compared to TCP/IP [\[1\]](https://valkey.io/topics/benchmark/).

The following changes should be made in `/etc/valkey/valkey.conf` to enable use of the unix socket:

- Enable and update the Valkey socket path:

```
unixsocket /run/valkey/valkey.sock
```

- Set permission to the socket to all members of the `valkey` [user group](Users_and_groups.md#group-management):

```
unixsocketperm 770
```

- Add users (e.g. "git", "http") to the `valkey` [user group](Users_and_groups.md#group-management) so they can access and use the socket.

Finally [restart](Help/Reading.md#control-of-systemd-units) the `valkey.service`.

## Troubleshooting

### Warning about Transparent Huge Pages (THP)

To solve warning messages as "you have Transparent Huge Pages (THP) support enabled in your kernel. This will create latency and memory usage issues with Valkey", you may want to permanently disable this feature:

`/etc/tmpfiles.d/hugepage.conf`
```
w /sys/kernel/mm/transparent_hugepage/enabled - - - - never
w /sys/kernel/mm/transparent_hugepage/defrag - - - - never
```

### Warning about TCP backlog

To solve warning messages as "The TCP backlog setting of 511 cannot be enforced because /proc/sys/net/core/somaxconn is set to the lower value of 128", increase the current value:

`/etc/sysctl.d/99-sysctl.conf`
```
net.core.somaxconn=512
```

### Warning about overcommit_memory is set to 0

To solve warning messages as "overcommit_memory is set to 0! Background save may fail under low memory condition":

`/etc/sysctl.d/99-sysctl.conf`
```
vm.overcommit_memory=1
```

## Tips and tricks

### Enabling tab autocompletion

#### Zsh

You can leverage `redis-cli` completion script from [zsh-completions](https://archlinux.org/packages/?name=zsh-completions). To map `redis-cli` completion script to `valkey-cli`, put the following line to `.zshrc`:

`~/.zshrc`
```
compdef '_dispatch redis-cli_completion redis-cli' valkey-cli
```
