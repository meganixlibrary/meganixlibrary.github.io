---
title: "systemd.service(5): Options: ExecReload="
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.service.html#ExecReload="
license: "LGPL-2.1-or-later"
summary: "Service unit configuration"
part_of: "systemd.service.5/options.md"
---

# systemd.service(5): Options: ExecReload=

Commands to execute to trigger a configuration reload in the service. This setting may take multiple command lines, following the same scheme as described for `ExecStart=` above. Use of this setting is optional. Specifier and environment variable substitution is supported here following the same scheme as for `ExecStart=`.

One additional, special environment variable is set: if known, `$MAINPID` is set to the main process of the daemon, and may be used for command lines like the following:

```
ExecReload=kill -HUP $MAINPID
```

Note however that reloading a daemon by enqueuing a signal without completion notification (as is the case with the example line above) is usually not a good choice, because this is an asynchronous operation and hence not suitable when ordering reloads of multiple services against each other. It is thus strongly recommended to either use `Type=notify-reload`, or to set `ExecReload=` to a command that not only triggers a configuration reload of the daemon, but also synchronously waits for it to complete. For example, [dbus-broker(1)](https://www.mankier.com/1/dbus-broker) uses the following:

```
ExecReload=busctl call org.freedesktop.DBus \
        /org/freedesktop/DBus org.freedesktop.DBus \
        ReloadConfig
```

This setting can be combined with `Type=notify-reload`, in which case the service main process is signaled after all specified command lines finish execution. Specially, if `RELOADING=1` notification is received before `ExecReload=` completes, the signaling is skipped and the service manager immediately starts listening for `READY=1`.
