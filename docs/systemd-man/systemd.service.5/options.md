---
title: "systemd.service(5): Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.service.html#Options"
license: "LGPL-2.1-or-later"
summary: "Service unit configuration"
part_of: "systemd.service.5.md"
---

# systemd.service(5): Options

Service unit files may include [Unit] and [Install] sections, which are described in [systemd.unit(5)](../systemd.unit.5.md).

Service unit files must include a [Service] section, which carries information about the service and the process it supervises. A number of options that may be used in this section are shared with other unit types. These options are documented in [systemd.exec(5)](../systemd.exec.5.md), [systemd.kill(5)](../systemd.kill.5.md) and [systemd.resource-control(5)](../systemd.resource-control.5.md). The options specific to the [Service] section of service units are the following:

## Parts of this page

- [Type=](options/type.md)
- [ExitType=](options/exittype.md)
- [RemainAfterExit=](options/remainafterexit.md)
- [GuessMainPID=](options/guessmainpid.md)
- [PIDFile=](options/pidfile.md)
- [BusName=](options/busname.md)
- [ExecStart=](options/execstart.md)
- [ExecStartPre=, ExecStartPost=](options/execstartpre-execstartpost.md)
- [ExecCondition=](options/execcondition.md)
- [ExecReload=](options/execreload.md)
- [ExecReloadPost=](options/execreloadpost.md)
- [ExecStop=](options/execstop.md)
- [ExecStopPost=](options/execstoppost.md)
- [RestartSec=](options/restartsec.md)
- [RestartSteps=](options/restartsteps.md)
- [RestartMaxDelaySec=](options/restartmaxdelaysec.md)
- [RestartRandomizedDelaySec=](options/restartrandomizeddelaysec.md)
- [TimeoutStartSec=](options/timeoutstartsec.md)
- [TimeoutStopSec=](options/timeoutstopsec.md)
- [TimeoutAbortSec=](options/timeoutabortsec.md)
- [TimeoutSec=](options/timeoutsec.md)
- [TimeoutStartFailureMode=, TimeoutStopFailureMode=](options/timeoutstartfailuremode-timeoutstopfailuremode.md)
- [RuntimeMaxSec=](options/runtimemaxsec.md)
- [RuntimeRandomizedExtraSec=](options/runtimerandomizedextrasec.md)
- [WatchdogSec=](options/watchdogsec.md)
- [Restart=](options/restart.md)
- [RestartMode=](options/restartmode.md)
- [SuccessExitStatus=](options/successexitstatus.md)
- [RestartPreventExitStatus=](options/restartpreventexitstatus.md)
- [RestartForceExitStatus=](options/restartforceexitstatus.md)
- [RootDirectoryStartOnly=](options/rootdirectorystartonly.md)
- [NonBlocking=](options/nonblocking.md)
- [NotifyAccess=](options/notifyaccess.md)
- [Sockets=](options/sockets.md)
- [FileDescriptorStoreMax=](options/filedescriptorstoremax.md)
- [FileDescriptorStorePreserve=](options/filedescriptorstorepreserve.md)
- [LUOSession=](options/luosession.md)
- [USBFunctionDescriptors=](options/usbfunctiondescriptors.md)
- [USBFunctionStrings=](options/usbfunctionstrings.md)
- [OOMPolicy=](options/oompolicy.md)
- [OpenFile=](options/openfile.md)
- [ReloadSignal=](options/reloadsignal.md)
- [RefreshOnReload=](options/refreshonreload.md)
