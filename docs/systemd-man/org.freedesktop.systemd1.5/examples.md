---
title: "org.freedesktop.systemd1(5): Examples"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/org.freedesktop.systemd1.html#Examples"
license: "LGPL-2.1-or-later"
summary: "The D-Bus interface of systemd"
part_of: "org.freedesktop.systemd1.5.md"
---

# org.freedesktop.systemd1(5): Examples

**Example 1. Introspect `org.freedesktop.systemd1.Manager` on the bus**

```
$ gdbus introspect --system \
        --dest org.freedesktop.systemd1 \
        --object-path /org/freedesktop/systemd1
```

**Example 2. Introspect a unit on the bus**

```
$ busctl introspect org.freedesktop.systemd1 \
  $(busctl call org.freedesktop.systemd1 \
     /org/freedesktop/systemd1 \
     org.freedesktop.systemd1.Manager \
     GetUnit s systemd-resolved.service | cut -d'"' -f2)
```

**Example 3. Introspect `org.freedesktop.systemd1.Job` on the bus**

```
$ gdbus introspect --system --dest org.freedesktop.systemd1 \
  --object-path /org/freedesktop/systemd1/job/1292
```
