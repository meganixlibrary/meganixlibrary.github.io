---
title: "systemd.service(5): Options: Restart="
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.service.html#Restart="
license: "LGPL-2.1-or-later"
summary: "Service unit configuration"
part_of: "systemd.service.5/options.md"
---

# systemd.service(5): Options: Restart=

Configures whether the service shall be restarted when the service process exits, is killed, or a timeout is reached. The service process may be the main service process, but it may also be one of the processes specified with `ExecStartPre=`, `ExecStartPost=`, `ExecStop=`, `ExecStopPost=`, or `ExecReload=`. When the death of the process is a result of systemd operation (e.g. service stop or restart), the service will not be restarted. Timeouts include missing the watchdog "keep-alive ping" deadline and a service start, reload, and stop operation timeouts.

Takes one of `no`, `on-success`, `on-failure`, `on-abnormal`, `on-watchdog`, `on-abort`, or `always`. If set to `no` (the default), the service will not be restarted. If set to `on-success`, it will be restarted only when the service process exits cleanly. In this context, a clean exit means any of the following:

- exit code of 0;
- for types other than `Type=oneshot`, one of the signals `SIGHUP`, `SIGINT`, `SIGTERM`, or `SIGPIPE`;
- exit statuses and signals specified in `SuccessExitStatus=`.

If set to `on-failure`, the service will be restarted when the process exits with a non-zero exit code, is terminated by a signal (including on core dump, but excluding the aforementioned four signals), when an operation (such as service reload) times out, and when the configured watchdog timeout is triggered. If set to `on-abnormal`, the service will be restarted when the process is terminated by a signal (including on core dump, excluding the aforementioned four signals), when an operation times out, or when the watchdog timeout is triggered. If set to `on-abort`, the service will be restarted only if the service process exits due to an uncaught signal not specified as a clean exit status. If set to `on-watchdog`, the service will be restarted only if the watchdog timeout for the service expires. If set to `always`, the service will be restarted regardless of whether it exited cleanly or not, got terminated abnormally by a signal, or hit a timeout. Note that `Type=oneshot` services will never be restarted on a clean exit status, i.e. `always` and `on-success` are rejected for them.

**Table 1. Exit causes and the effect of the `Restart=` settings**

| Restart settings/Exit causes | `no` | `always` | `on-success` | `on-failure` | `on-abnormal` | `on-abort` | `on-watchdog` |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Clean exit code or signal |  | X | X |  |  |  |  |
| Unclean exit code |  | X |  | X |  |  |  |
| Unclean signal |  | X |  | X | X | X |  |
| Timeout |  | X |  | X | X |  |  |
| Watchdog |  | X |  | X | X |  | X |
| Termination due to OOM |  | X |  | X | X |  |  |

As exceptions to the setting above, the service will not be restarted if the exit code or signal is specified in `RestartPreventExitStatus=` (see below) or the service is stopped with `systemctl stop` or an equivalent operation. Also, the services will always be restarted if the exit code or signal is specified in `RestartForceExitStatus=` (see below).

Note that service restart is subject to unit start rate limiting configured with `StartLimitIntervalSec=` and `StartLimitBurst=`, see [systemd.unit(5)](../../systemd.unit.5.md) for details.

Setting this to `on-failure` is the recommended choice for long-running services, in order to increase reliability by attempting automatic recovery from errors. For services that shall be able to terminate on their own choice (and avoid immediate restarting), `on-abnormal` is an alternative choice.
