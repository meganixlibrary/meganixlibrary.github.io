---
title: "org.freedesktop.systemd1(5): Automount Unit Objects"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/org.freedesktop.systemd1.html#Automount%20Unit%20Objects"
license: "LGPL-2.1-or-later"
summary: "The D-Bus interface of systemd"
part_of: "org.freedesktop.systemd1.5.md"
---

# org.freedesktop.systemd1(5): Automount Unit Objects

All automount unit objects implement the `org.freedesktop.systemd1.Automount` interface (described here) in addition to the generic `org.freedesktop.systemd1.Unit` interface (see above).

```
node /org/freedesktop/systemd1/unit/proc_2dsys_2dfs_2dbinfmt_5fmisc_2eautomount {
  interface org.freedesktop.systemd1.Automount {
    properties:
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s Where = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s ExtraOptions = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly u DirectoryMode = ...;
      readonly s Result = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t TimeoutIdleUSec = ...;
  };
  interface org.freedesktop.DBus.Peer { ... };
  interface org.freedesktop.DBus.Introspectable { ... };
  interface org.freedesktop.DBus.Properties { ... };
  interface org.freedesktop.systemd1.Unit { ... };
};
```

## Properties

Most of the properties map directly to the corresponding settings in the automount unit files.

`Result` knows the values `success` and `resources` at this time. They have the same meanings as the corresponding values of the corresponding field of the Service object.
