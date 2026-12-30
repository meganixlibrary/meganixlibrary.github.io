---
title: "org.freedesktop.systemd1(5): Service Unit Objects"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/org.freedesktop.systemd1.html#Service%20Unit%20Objects"
license: "LGPL-2.1-or-later"
summary: "The D-Bus interface of systemd"
part_of: "org.freedesktop.systemd1.5.md"
---

# org.freedesktop.systemd1(5): Service Unit Objects

All service unit objects implement the `org.freedesktop.systemd1.Service` interface (described here) in addition to the generic `org.freedesktop.systemd1.Unit` interface (see above).

```
node /org/freedesktop/systemd1/unit/avahi_2ddaemon_2eservice {
  interface org.freedesktop.systemd1.Service {
    methods:
      BindMount(in  s source,
                in  s destination,
                in  b read_only,
                in  b mkdir);
      MountImage(in  s source,
                 in  s destination,
                 in  b read_only,
                 in  b mkdir,
                 in  a(ss) options);
      DumpFileDescriptorStore(out a(suuutuusu) entries);
      GetProcesses(out a(sus) processes);
      AttachProcesses(in  s subcgroup,
                      in  au pids);
      RemoveSubgroup(in  s subcgroup,
                     in  t flags);
    properties:
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s Type = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s ExitType = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s Restart = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s RestartMode = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s PIDFile = '...';
      readonly s NotifyAccess = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t RestartUSec = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly u RestartSteps = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t RestartMaxDelayUSec = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t RestartRandomizedDelayUSec = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly t RestartUSecNext = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t TimeoutStartUSec = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t TimeoutStopUSec = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly t TimeoutAbortUSec = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s TimeoutStartFailureMode = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s TimeoutStopFailureMode = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t RuntimeMaxUSec = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t RuntimeRandomizedExtraUSec = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly t WatchdogUSec = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly t WatchdogTimestamp = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly t WatchdogTimestampMonotonic = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly b RootDirectoryStartOnly = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly b RemainAfterExit = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly b GuessMainPID = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly (aiai) RestartPreventExitStatus = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly (aiai) RestartForceExitStatus = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly (aiai) SuccessExitStatus = ...;
      readonly u MainPID = ...;
      readonly u ControlPID = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s BusName = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly u FileDescriptorStoreMax = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly u NFileDescriptorStore = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly s FileDescriptorStorePreserve = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly as LUOSession = ['...', ...];
      readonly s StatusText = '...';
      readonly i StatusErrno = ...;
      readonly s StatusBusError = '...';
      readonly s StatusVarlinkError = '...';
      readonly s Result = '...';
      readonly s ReloadResult = '...';
      readonly s CleanResult = '...';
      readonly s LiveMountResult = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s USBFunctionDescriptors = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s USBFunctionStrings = '...';
      readonly u UID = ...;
      readonly u GID = ...;
      readonly u NRestarts = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s OOMPolicy = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly a(sst) OpenFile = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly as ExtraFileDescriptorNames = ['...', ...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly i ReloadSignal = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly as RefreshOnReload = ['...', ...];
      readonly t ExecMainStartTimestamp = ...;
      readonly t ExecMainStartTimestampMonotonic = ...;
      readonly t ExecMainExitTimestamp = ...;
      readonly t ExecMainExitTimestampMonotonic = ...;
      readonly t ExecMainHandoffTimestamp = ...;
      readonly t ExecMainHandoffTimestampMonotonic = ...;
      readonly u ExecMainPID = ...;
      readonly i ExecMainCode = ...;
      readonly i ExecMainStatus = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("invalidates")
      readonly a(sasbttttuii) ExecCondition = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("invalidates")
      readonly a(sasasttttuii) ExecConditionEx = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("invalidates")
      readonly a(sasbttttuii) ExecStartPre = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("invalidates")
      readonly a(sasasttttuii) ExecStartPreEx = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("invalidates")
      readonly a(sasbttttuii) ExecStart = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("invalidates")
      readonly a(sasasttttuii) ExecStartEx = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("invalidates")
      readonly a(sasbttttuii) ExecStartPost = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("invalidates")
      readonly a(sasasttttuii) ExecStartPostEx = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("invalidates")
      readonly a(sasbttttuii) ExecReload = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("invalidates")
      readonly a(sasasttttuii) ExecReloadEx = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("invalidates")
      readonly a(sasbttttuii) ExecReloadPost = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("invalidates")
      readonly a(sasasttttuii) ExecReloadPostEx = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("invalidates")
      readonly a(sasbttttuii) ExecStop = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("invalidates")
      readonly a(sasasttttuii) ExecStopEx = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("invalidates")
      readonly a(sasbttttuii) ExecStopPost = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("invalidates")
      readonly a(sasasttttuii) ExecStopPostEx = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly s Slice = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly s ControlGroup = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly t ControlGroupId = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly t MemoryCurrent = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly t MemoryPeak = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly t MemorySwapCurrent = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly t MemorySwapPeak = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly t MemoryZSwapCurrent = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly t MemoryAvailable = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly t EffectiveMemoryMax = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly t EffectiveMemoryHigh = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly t CPUUsageNSec = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly ay EffectiveCPUs = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly ay EffectiveMemoryNodes = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly t TasksCurrent = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly t EffectiveTasksMax = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly t IPIngressBytes = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly t IPIngressPackets = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly t IPEgressBytes = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly t IPEgressPackets = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly t IOReadBytes = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly t IOReadOperations = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly t IOWriteBytes = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly t IOWriteOperations = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly t OOMKills = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly t ManagedOOMKills = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly b Delegate = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly as DelegateControllers = ['...', ...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly s DelegateSubgroup = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly t CPUWeight = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly t StartupCPUWeight = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly t CPUQuotaPerSecUSec = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly t CPUQuotaPeriodUSec = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly ay AllowedCPUs = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly ay StartupAllowedCPUs = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly ay AllowedMemoryNodes = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly ay StartupAllowedMemoryNodes = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly s CPUSetPartition = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly b IOAccounting = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly t IOWeight = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly t StartupIOWeight = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly a(st) IODeviceWeight = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly a(st) IOReadBandwidthMax = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly a(st) IOWriteBandwidthMax = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly a(st) IOReadIOPSMax = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly a(st) IOWriteIOPSMax = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly a(st) IODeviceLatencyTargetUSec = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly b MemoryAccounting = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly t MemoryMin = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly t MemoryLow = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly t StartupMemoryLow = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly t MemoryHigh = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly t StartupMemoryHigh = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly t MemoryMax = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly t StartupMemoryMax = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly t MemorySwapMax = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly t StartupMemorySwapMax = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly t MemoryZSwapMax = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly t StartupMemoryZSwapMax = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly b MemoryZSwapWriteback = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly s DevicePolicy = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly a(ss) DeviceAllow = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly b TasksAccounting = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly t TasksMax = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly b IPAccounting = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly a(iayu) IPAddressAllow = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly a(iayu) IPAddressDeny = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly as IPIngressFilterPath = ['...', ...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly as IPEgressFilterPath = ['...', ...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly as DisableControllers = ['...', ...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly s ManagedOOMSwap = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly s ManagedOOMMemoryPressure = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly u ManagedOOMMemoryPressureLimit = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly t ManagedOOMMemoryPressureDurationUSec = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly s ManagedOOMPreference = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly as OOMRules = ['...', ...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly a(ss) BPFProgram = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly a(iiqq) SocketBindAllow = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly a(iiqq) SocketBindDeny = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly (bas) RestrictNetworkInterfaces = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly s BindNetworkInterface = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly s MemoryPressureWatch = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly t MemoryPressureThresholdUSec = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly s CPUPressureWatch = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly t CPUPressureThresholdUSec = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly s IOPressureWatch = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly t IOPressureThresholdUSec = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly a(iiss) NFTSet = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly b CoredumpReceive = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly as Environment = ['...', ...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly a(sb) EnvironmentFiles = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly as PassEnvironment = ['...', ...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly as UnsetEnvironment = ['...', ...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly u UMask = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t LimitCPU = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t LimitCPUSoft = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t LimitFSIZE = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t LimitFSIZESoft = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t LimitDATA = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t LimitDATASoft = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t LimitSTACK = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t LimitSTACKSoft = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t LimitCORE = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t LimitCORESoft = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t LimitRSS = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t LimitRSSSoft = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t LimitNOFILE = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t LimitNOFILESoft = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t LimitAS = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t LimitASSoft = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t LimitNPROC = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t LimitNPROCSoft = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t LimitMEMLOCK = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t LimitMEMLOCKSoft = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t LimitLOCKS = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t LimitLOCKSSoft = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t LimitSIGPENDING = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t LimitSIGPENDINGSoft = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t LimitMSGQUEUE = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t LimitMSGQUEUESoft = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t LimitNICE = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t LimitNICESoft = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t LimitRTPRIO = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t LimitRTPRIOSoft = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t LimitRTTIME = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t LimitRTTIMESoft = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s WorkingDirectory = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s RootDirectory = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s RootImage = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly a(ss) RootImageOptions = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly ay RootHash = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s RootHashPath = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly ay RootHashSignature = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s RootHashSignaturePath = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s RootVerity = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly b RootEphemeral = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s RootMStack = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly as ExtensionDirectories = ['...', ...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly a(sba(ss)) ExtensionImages = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly a(ssba(ss)) MountImages = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly i OOMScoreAdjust = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t CoredumpFilter = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly i Nice = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly i IOSchedulingClass = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly i IOSchedulingPriority = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly i CPUSchedulingPolicy = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly i CPUSchedulingPriority = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly ay CPUAffinity = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly b CPUAffinityFromNUMA = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly i NUMAPolicy = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly ay NUMAMask = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t TimerSlackNSec = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly b CPUSchedulingResetOnFork = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly b NonBlocking = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s StandardInput = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s StandardInputFileDescriptorName = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly ay StandardInputData = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s StandardOutput = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s StandardOutputFileDescriptorName = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s StandardError = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s StandardErrorFileDescriptorName = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s TTYPath = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly b TTYReset = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly b TTYVHangup = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly b TTYVTDisallocate = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly q TTYRows = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly q TTYColumns = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly i SyslogPriority = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s SyslogIdentifier = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly b SyslogLevelPrefix = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly i SyslogLevel = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly i SyslogFacility = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly i LogLevelMax = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t LogRateLimitIntervalUSec = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly u LogRateLimitBurst = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly aay LogExtraFields = [[...], ...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly a(bs) LogFilterPatterns = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s LogNamespace = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly i SecureBits = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t CapabilityBoundingSet = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t AmbientCapabilities = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s User = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s Group = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly b DynamicUser = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly b SetLoginEnvironment = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly b RemoveIPC = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly a(say) SetCredential = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly a(say) SetCredentialEncrypted = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly a(ss) LoadCredential = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly a(ss) LoadCredentialEncrypted = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly as ImportCredential = ['...', ...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly a(ss) ImportCredentialEx = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly as SupplementaryGroups = ['...', ...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s PAMName = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly as ReadWritePaths = ['...', ...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly as ReadOnlyPaths = ['...', ...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly as InaccessiblePaths = ['...', ...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly as ExecPaths = ['...', ...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly as NoExecPaths = ['...', ...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly as ExecSearchPath = ['...', ...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t MountFlags = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly b PrivateTmp = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s PrivateTmpEx = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly b PrivateDevices = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly b ProtectClock = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly b ProtectKernelTunables = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly b ProtectKernelModules = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly b ProtectKernelLogs = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly b ProtectControlGroups = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s ProtectControlGroupsEx = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly b PrivateNetwork = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly b PrivateUsers = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s PrivateUsersEx = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly b PrivateMounts = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly b PrivateIPC = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s PrivatePIDs = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s ProtectHome = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s ProtectSystem = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly b SameProcessGroup = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s UtmpIdentifier = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s UtmpMode = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly (bs) SELinuxContext = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly (bs) AppArmorProfile = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly (bs) SmackProcessLabel = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly b IgnoreSIGPIPE = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly b NoNewPrivileges = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly (bas) SystemCallFilter = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly as SystemCallArchitectures = ['...', ...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly i SystemCallErrorNumber = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly (bas) SystemCallLog = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s Personality = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly b LockPersonality = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly (bas) RestrictAddressFamilies = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly a(sst) RuntimeDirectorySymlink = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s RuntimeDirectoryPreserve = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly u RuntimeDirectoryMode = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly as RuntimeDirectory = ['...', ...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly a(sst) StateDirectorySymlink = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly u StateDirectoryMode = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly b StateDirectoryAccounting = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly (tus) StateDirectoryQuota = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly as StateDirectory = ['...', ...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly a(sst) CacheDirectorySymlink = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly u CacheDirectoryMode = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly b CacheDirectoryAccounting = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly (tus) CacheDirectoryQuota = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly as CacheDirectory = ['...', ...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly a(sst) LogsDirectorySymlink = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly u LogsDirectoryMode = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly b LogsDirectoryAccounting = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly (tus) LogsDirectoryQuota = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly as LogsDirectory = ['...', ...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly u ConfigurationDirectoryMode = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly as ConfigurationDirectory = ['...', ...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t TimeoutCleanUSec = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly b MemoryDenyWriteExecute = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly b RestrictRealtime = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly b RestrictSUIDSGID = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t RestrictNamespaces = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t DelegateNamespaces = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly (bas) RestrictFileSystems = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly a(ssbt) BindPaths = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly a(ssbt) BindReadOnlyPaths = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly a(ss) TemporaryFileSystem = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly b MountAPIVFS = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly b BindLogSockets = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s KeyringMode = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s ProtectProc = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s ProcSubset = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly b ProtectHostname = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly (ss) ProtectHostnameEx = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s PrivateBPF = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s BPFDelegateCommands = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s BPFDelegateMaps = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s BPFDelegatePrograms = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s BPFDelegateAttachments = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly b MemoryKSM = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s MemoryTHP = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s UserNamespacePath = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s NetworkNamespacePath = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s IPCNamespacePath = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s RootImagePolicy = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s MountImagePolicy = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s ExtensionImagePolicy = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly (tt) StateDirectoryQuotaUsage = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly (tt) CacheDirectoryQuotaUsage = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly (tt) LogsDirectoryQuotaUsage = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s KillMode = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly i KillSignal = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly i RestartKillSignal = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly i FinalKillSignal = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly b SendSIGKILL = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly b SendSIGHUP = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly i WatchdogSignal = ...;
  };
  interface org.freedesktop.DBus.Peer { ... };
  interface org.freedesktop.DBus.Introspectable { ... };
  interface org.freedesktop.DBus.Properties { ... };
  interface org.freedesktop.systemd1.Unit { ... };
};
```

## Methods

`BindMount()` and `MountImage()` implement the same operations as the respective methods on the `Manager` object (see above). However, these methods operate on the service object and hence do not take a unit name parameter. Invoking the methods directly on the Manager object has the advantage of not requiring a `GetUnit()` call to get the unit object for a specific unit name. Calling the methods on the Manager object is hence a round trip optimization.

`DumpFileDescriptorStore()` returns an array with information about the file descriptors currently in the file descriptor store of the service. Each entry consists of a file descriptor name (i.e. the `FDNAME=` field), the file descriptor inode type and access mode as integer (i.e. a `mode_t` value, flags such as `S_IFREG`, `S_IRUSR`, …), the major and minor numbers of the device number of the file system backing the inode of the file descriptor, the inode number, the major and minor numbers of the device number if this refers to a character or block device node, a file system path pointing to the inode, and the file descriptor flags (i.e. `O_RDWR`, `O_RDONLY`, …).

## Properties

Most properties of the Service interface map directly to the corresponding settings in service unit files. For the sake of brevity, here's a list of all exceptions only:

`TimeoutStartUSec`, `TimeoutStopUSec` and `TimeoutAbortUSec` contain the start, stop and abort timeouts, in microseconds. Note the slight difference in naming when compared to the matching unit file settings (see [systemd.service(5)](../systemd.service.5.md)): these bus properties strictly use microseconds (and thus are suffixed `…USec`) while the unit file settings default to a time unit of seconds (and thus are suffixed `…Sec`), unless a different unit is explicitly specified. This reflects that fact that internally the service manager deals in microsecond units only, and the bus properties are a relatively low-level (binary) concept exposing this. The unit file settings on the other hand are relatively high-level (string-based) concepts and thus support more user friendly time specifications which default to second time units but allow other units too, if specified.

`WatchdogTimestamp` and `WatchdogTimestampMonotonic` contain `CLOCK_REALTIME`/`CLOCK_MONOTONIC` microsecond timestamps of the last watchdog ping received from the service, or 0 if none was ever received.

`ExecStartPre`, `ExecStart`, `ExecStartPost`, `ExecReload`, `ExecReloadPost`, `ExecStop`, and `ExecStopPost` are arrays of structures where each struct contains: the binary path to execute; an array with all arguments to pass to the executed command, starting with argument 0; a boolean whether it should be considered a failure if the process exits uncleanly; two pairs of `CLOCK_REALTIME`/`CLOCK_MONOTONIC` microsecond timestamps when the process began and finished running the last time, or 0 if it never ran or never finished running; the PID of the process, or 0 if it has not run yet; the exit code and status of the last run. This field hence maps more or less to the corresponding setting in the service unit file but is augmented with runtime data.

`LimitCPU` (and related properties) map more or less directly to the corresponding settings in the service unit files except that if they are not set their value is 18446744073709551615 (i.e. -1).

`Capabilities` contains the configured capabilities, as formatted with [cap_to_text(3)](https://man7.org/linux/man-pages/man3/cap_to_text.3.html).

`SecureBits`, `CapabilityBoundingSet`, `MountFlags` also correspond to the configured settings of the unit files, but instead of being formatted as strings, they are encoded as the actual binary flags they are.

`ExecMainStartTimestamp`, `ExecMainStartTimestampMonotonic`, `ExecMainExitTimestamp`, `ExecMainExitTimestampMonotonic`, `ExecMainHandoffTimestamp`, `ExecMainHandoffTimestampMonotonic`, `ExecMainPID`, `ExecMainCode`, `ExecMainStatus` contain information about the main process of the service as far as it is known. The `ExecMainStartTimestamp` timestamps record when the main process of the service is created. `ExecMainExitTimestamp` timestamps record when the main process exit has been detected by the service manager. `ExecMainHandoffTimestamp` timestamps records when the service binary is about to be executed by `systemd-executor` (this timestamp is recorded regardless if the immediately following `execve()` system call succeeds or fails). This is often the same runtime information that is also maintained for `ExecStart=`. However, it deviates for services with `Type=forking` as well as services that use `MAINPID=` `sd_notify()` messages as the main process of the service is not forked off by the service manager directly in that case. These fields either contain information of the last run of the process or of the current running process.

`MainPID` and `ControlPID` contain the main and control PID of the service. The main PID is the current main PID of the service and is 0 when the service currently has no main PID. The control PID is the PID of the current start/stop/reload process running and is 0 if no such process is currently running. That means that `ExecMainPID` and `MainPID` differ in the way that the latter immediately reflects whether a main process is currently running while the former possibly contains information collected from the last run even if the process is no longer around.

`StatusText`, `StatusErrno`, `StatusBusError`, and `StatusVarlinkError` contain the status text, the error number, and the D-Bus/Varlink error name passed to the service manager via [sd_notify(3)](../sd_notify.3.md), respectively. They may be used by services to inform the service manager about its internal state.

`Result` encodes the execution result of the last run of the service. It is useful to determine the reason a service failed if it is in the `failed` state (see `ActiveState` above). The following values are currently known: `success` is set if the unit did not fail. `resources` indicates that not enough resources were available to fork off and execute the service processes. `timeout` indicates that a timeout occurred while executing a service operation. `exit-code` indicates that a service process exited with an unclean exit code. `signal` indicates that a service process exited with an uncaught signal. `core-dump` indicates that a service process exited uncleanly and dumped core. `watchdog` indicates that a service did not send out watchdog ping messages often enough. `start-limit-hit` indicates that a service has been started too frequently in a specific time frame (as configured in `StartLimitInterval`, `StartLimitBurst`). `oom-kill` indicates that a service was terminated due to an out-of-memory (OOM) situation.

`ControlGroup` indicates the control group path the processes of this service unit are placed in.

The following properties map 1:1 to corresponding settings in the unit file: `RootDirectory` `RootImage` `RootImageOptions` `RootVerity` `RootHash` `RootHashSignature` `MountImages` `ExtensionImages` `ExtensionDirectories` `RootMStack` see systemd.exec(5) for their meaning.

`MemoryAvailable` takes into account unit's and parents' `MemoryMax` or `MemoryHigh` or physically available RAM versus given level's memory consumption and takes minimum. Beware that other units below the tightest parent slice may consume the memory quicker and less than reported value would remain for own allocation. It works better in conjunction with `MemoryAccounting=yes` on involved units.

`DelegateSubgroup` contains the cgroup subgroup to place invoked unit processes in. As configured by the option of the same name in unit files. This is set to the empty string when it does not apply or no subgroup has been configured.

`RuntimeDirectorySymlink`, `StateDirectorySymlink`, `CacheDirectorySymlink` and `LogsDirectorySymlink` respectively implement the destination parameter of the unit files settings `RuntimeDirectory`, `StateDirectory`, `CacheDirectory` and `LogsDirectory`, which will create a symlink of the given name to the respective directory. The messages take a `flags` parameter that make the directory read only:

```
#define SD_EXEC_DIRECTORY_READ_ONLY            (UINT64_C(1) << 0)
```

`ExtraFileDescriptorNames` contains file descriptor names passed to the service via the `ExtraFileDescriptors` property in the `StartTransientUnit()` method. See [sd_listen_fds(3)](../sd_listen_fds.3.md) for more details on how to retrieve these file descriptors. Unlike the `ExtraFileDescriptors` input property, `ExtraFileDescriptorNames` only contains names and not the file descriptors.

`ManagedOOMMemoryPressureDurationUSec` implements the destination parameter of the unit file setting `ManagedOOMMemoryPressureDurationSec=` listed in [systemd.resource-control(5)](../systemd.resource-control.5.md). Note the time unit is expressed in `μs`.

`ProtectControlGroupsEx` implements the destination parameter of the unit file setting `ProtectControlGroups=` listed in [systemd.exec(5)](../systemd.exec.5.md). Unlike boolean `ProtectControlGroups`, `ProtectControlGroupsEx` is a string type.

`PrivatePIDs` implements the destination parameter of the unit file setting `PrivatePIDs=` listed in [systemd.exec(5)](../systemd.exec.5.md). Note `PrivatePIDs` is a string type to allow adding more values in the future.

`ProtectHostnameEx` implements the destination parameter of the unit file setting `ProtectHostname=` listed in [systemd.exec(5)](../systemd.exec.5.md). Unlike boolean `ProtectHostname`, `ProtectHostnameEx` is a pair of strings, the first one is a boolean string or special value `private`, and the second one is an optional private hostname that will be set in a new UTS namespace for the unit.
