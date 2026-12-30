---
title: "systemd.exec(5): Sandboxing"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd.exec.html#Sandboxing"
license: "LGPL-2.1-or-later"
summary: "Execution environment configuration"
part_of: "systemd.exec.5.md"
---

# systemd.exec(5): Sandboxing

The following sandboxing options are an effective way to limit the exposure of the system towards the unit's processes. It is recommended to turn on as many of these options for each unit as is possible without negatively affecting the process' ability to operate. Note that many of these sandboxing features are gracefully turned off on systems where the underlying security mechanism is not available. For example, `ProtectSystem=` has no effect if the kernel is built without file system namespacing or if the service manager runs in a container manager that makes file system namespacing unavailable to its payload. Similarly, `RestrictRealtime=` has no effect on systems that lack support for SECCOMP system call filtering, or in containers where support for this is turned off.

Also note that some sandboxing functionality is generally not available in user services (i.e. services run by the per-user service manager). Specifically, the various settings requiring file system namespacing support (such as `ProtectSystem=`) are not available, as the underlying kernel functionality is only accessible to privileged processes. However, most namespacing settings, that will not work on their own in user services, will work when used in conjunction with `PrivateUsers=``true`.

Note that the various options that turn directories read-only (such as `ProtectSystem=`, `ReadOnlyPaths=`, …) do not affect the ability for programs to connect to and communicate with `AF_UNIX` sockets in these directories. These options cannot be used to lock down access to IPC services hence.

## Parts of this page

- [ProtectSystem=](sandboxing/protectsystem.md)
- [ProtectHome=](sandboxing/protecthome.md)
- [RuntimeDirectory=, StateDirectory=, CacheDirectory=, LogsDirectory=, ConfigurationDirectory=](sandboxing/runtimedirectory-statedirectory-cachedirectory-logsdirectory-configurationdirectory.md)
- [RuntimeDirectoryMode=, StateDirectoryMode=, CacheDirectoryMode=, LogsDirectoryMode=, ConfigurationDirectoryMode=](sandboxing/runtimedirectorymode-statedirectorymode-cachedirectorymode-logsdirectorymode-configurationdirectorymode.md)
- [StateDirectoryQuota=, CacheDirectoryQuota=, LogsDirectoryQuota=](sandboxing/statedirectoryquota-cachedirectoryquota-logsdirectoryquota.md)
- [StateDirectoryAccounting=, CacheDirectoryAccounting=, LogsDirectoryAccounting=](sandboxing/statedirectoryaccounting-cachedirectoryaccounting-logsdirectoryaccounting.md)
- [RuntimeDirectoryPreserve=](sandboxing/runtimedirectorypreserve.md)
- [TimeoutCleanSec=](sandboxing/timeoutcleansec.md)
- [ReadWritePaths=, ReadOnlyPaths=, InaccessiblePaths=, ExecPaths=, NoExecPaths=](sandboxing/readwritepaths-readonlypaths-inaccessiblepaths-execpaths-noexecpaths.md)
- [TemporaryFileSystem=](sandboxing/temporaryfilesystem.md)
- [PrivateTmp=](sandboxing/privatetmp.md)
- [PrivateDevices=](sandboxing/privatedevices.md)
- [PrivateNetwork=](sandboxing/privatenetwork.md)
- [UserNamespacePath=](sandboxing/usernamespacepath.md)
- [NetworkNamespacePath=](sandboxing/networknamespacepath.md)
- [PrivateIPC=](sandboxing/privateipc.md)
- [IPCNamespacePath=](sandboxing/ipcnamespacepath.md)
- [MemoryKSM=](sandboxing/memoryksm.md)
- [MemoryTHP=](sandboxing/memorythp.md)
- [PrivatePIDs=](sandboxing/privatepids.md)
- [PrivateUsers=](sandboxing/privateusers.md)
- [ProtectHostname=](sandboxing/protecthostname.md)
- [ProtectClock=](sandboxing/protectclock.md)
- [ProtectKernelTunables=](sandboxing/protectkerneltunables.md)
- [ProtectKernelModules=](sandboxing/protectkernelmodules.md)
- [ProtectKernelLogs=](sandboxing/protectkernellogs.md)
- [ProtectControlGroups=](sandboxing/protectcontrolgroups.md)
- [RestrictAddressFamilies=](sandboxing/restrictaddressfamilies.md)
- [RestrictFileSystems=](sandboxing/restrictfilesystems.md)
- [RestrictNamespaces=](sandboxing/restrictnamespaces.md)
- [DelegateNamespaces=](sandboxing/delegatenamespaces.md)
- [PrivateBPF=](sandboxing/privatebpf.md)
- [BPFDelegateCommands=](sandboxing/bpfdelegatecommands.md)
- [BPFDelegateMaps=](sandboxing/bpfdelegatemaps.md)
- [BPFDelegatePrograms=](sandboxing/bpfdelegateprograms.md)
- [BPFDelegateAttachments=](sandboxing/bpfdelegateattachments.md)
- [LockPersonality=](sandboxing/lockpersonality.md)
- [MemoryDenyWriteExecute=](sandboxing/memorydenywriteexecute.md)
- [RestrictRealtime=](sandboxing/restrictrealtime.md)
- [RestrictSUIDSGID=](sandboxing/restrictsuidsgid.md)
- [RemoveIPC=](sandboxing/removeipc.md)
- [PrivateMounts=](sandboxing/privatemounts.md)
- [MountFlags=](sandboxing/mountflags.md)
