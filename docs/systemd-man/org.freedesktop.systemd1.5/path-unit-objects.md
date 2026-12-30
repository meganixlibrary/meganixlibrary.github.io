---
title: "org.freedesktop.systemd1(5): Path Unit Objects"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/org.freedesktop.systemd1.html#Path%20Unit%20Objects"
license: "LGPL-2.1-or-later"
summary: "The D-Bus interface of systemd"
part_of: "org.freedesktop.systemd1.5.md"
---

# org.freedesktop.systemd1(5): Path Unit Objects

```
node /org/freedesktop/systemd1/unit/cups_2epath {
  interface org.freedesktop.systemd1.Path {
    properties:
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s Unit = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly a(ss) Paths = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly b MakeDirectory = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly u DirectoryMode = ...;
      readonly s Result = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t TriggerLimitIntervalUSec = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly u TriggerLimitBurst = ...;
  };
  interface org.freedesktop.DBus.Peer { ... };
  interface org.freedesktop.DBus.Introspectable { ... };
  interface org.freedesktop.DBus.Properties { ... };
  interface org.freedesktop.systemd1.Unit { ... };
};
```

## Properties

Most properties correspond directly with the matching settings in path unit files.

The others:

`Paths` contains an array of structs. Each struct contains the condition to watch, which can be one of `PathExists`, `PathExistsGlob`, `PathChanged`, `PathModified`, or `DirectoryNotEmpty` which correspond directly to the matching settings in the path unit files; and the path to watch, possibly including glob expressions.

`Result` contains a result value which can be `success` or `resources` which have the same meaning as the corresponding field of the Service interface.
