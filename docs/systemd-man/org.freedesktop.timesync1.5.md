---
title: "org.freedesktop.timesync1(5)"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/org.freedesktop.timesync1.html"
license: "LGPL-2.1-or-later"
summary: "The D-Bus interface of systemd-timesyncd"
---

# org.freedesktop.timesync1(5)

org.freedesktop.timesync1 — The D-Bus interface of systemd-timesyncd

## Introduction

[systemd-timesyncd.service(8)](systemd-timesyncd.service.8.md) is a system service that may be used to synchronize the local system clock with a remote Network Time Protocol (NTP) server. This page describes the D-Bus interface.

## The Manager Object

The service exposes the following interfaces on the Manager object on the bus:

```
node /org/freedesktop/timesync1 {
  interface org.freedesktop.timesync1.Manager {
    methods:
      SetRuntimeNTPServers(in  as runtime_servers);
    properties:
      readonly as LinkNTPServers = ['...', ...];
      readonly as SystemNTPServers = ['...', ...];
      readonly as RuntimeNTPServers = ['...', ...];
      readonly as FallbackNTPServers = ['...', ...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly s ServerName = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly (iay) ServerAddress = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t RootDistanceMaxUSec = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t PollIntervalMinUSec = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t PollIntervalMaxUSec = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly t PollIntervalUSec = ...;
      readonly (uuuuittayttttbtt) NTPMessage = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly x Frequency = ...;
  };
  interface org.freedesktop.DBus.Peer { ... };
  interface org.freedesktop.DBus.Introspectable { ... };
  interface org.freedesktop.DBus.Properties { ... };
};
```

Provides information about the manager.

## Examples

**Example 1. Introspect `org.freedesktop.timesync1.Manager` on the bus**

```
$ gdbus introspect --system \
  --dest org.freedesktop.timesync1 \
  --object-path /org/freedesktop/timesync1
```

## Versioning

These D-Bus interfaces follow [the usual interface versioning guidelines](https://0pointer.de/blog/projects/versioning-dbus.html).

## See Also

[systemd(1)](systemd.1.md), [systemd-timesyncd.service(8)](systemd-timesyncd.service.8.md)
