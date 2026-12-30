---
title: "systemd.service(5): Options: ExecStop="
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.service.html#ExecStop="
license: "LGPL-2.1-or-later"
summary: "Service unit configuration"
part_of: "systemd.service.5/options.md"
---

# systemd.service(5): Options: ExecStop=

Commands to execute to stop the service started via `ExecStart=`. This argument takes multiple command lines, following the same scheme as described for `ExecStart=` above. Use of this setting is optional. After the commands configured in this option are run, it is implied that the service is stopped, and any processes remaining for it are terminated according to the `KillMode=` setting (see [systemd.kill(5)](../../systemd.kill.5.md)). If this option is not specified, the process is terminated by sending the signal specified in `KillSignal=` or `RestartKillSignal=` when service stop is requested. Specifier and environment variable substitution is supported (including `$MAINPID`, see above).

Note that it is usually not sufficient to specify a command for this setting that only asks the service to terminate (for example, by sending some form of termination signal to it), but does not wait for it to do so. Since the remaining processes of the services are killed according to `KillMode=` and `KillSignal=` or `RestartKillSignal=` as described above immediately after the command exited, this may not result in a clean stop. The specified command should hence be a synchronous operation, not an asynchronous one.

Note that the commands specified in `ExecStop=` are only executed when the service started successfully first. They are not invoked if the service was never started at all, or in case its start-up failed, for example because any of the commands specified in `ExecStart=`, `ExecStartPre=` or `ExecStartPost=` failed (and were not prefixed with `-`, see above) or timed out. Use `ExecStopPost=` to invoke commands when a service failed to start up correctly and is shut down again. Also note that the stop operation is always performed if the service started successfully, even if the processes in the service terminated on their own or were killed. The stop commands must be prepared to deal with that case. `$MAINPID` will be unset if systemd knows that the main process exited by the time the stop commands are called.

Service restart requests are implemented as stop operations followed by start operations. This means that `ExecStop=` and `ExecStopPost=` are executed during a service restart operation.

It is recommended to use this setting for commands that communicate with the service requesting clean termination. For post-mortem clean-up steps use `ExecStopPost=` instead.
