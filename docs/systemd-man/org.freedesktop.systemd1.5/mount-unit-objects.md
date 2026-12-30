---
title: "org.freedesktop.systemd1(5): Mount Unit Objects"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/org.freedesktop.systemd1.html#Mount%20Unit%20Objects"
license: "LGPL-2.1-or-later"
summary: "The D-Bus interface of systemd"
part_of: "org.freedesktop.systemd1.5.md"
---

# org.freedesktop.systemd1(5): Mount Unit Objects

All mount unit objects implement the `org.freedesktop.systemd1.Mount` interface (described here) in addition to the generic `org.freedesktop.systemd1.Unit` interface (see above).

```
node /org/freedesktop/systemd1/unit/home_2emount {
  interface org.freedesktop.systemd1.Mount {
    methods:
      GetProcesses(out a(sus) processes);
      AttachProcesses(in  s subcgroup,
                      in  au pids);
      RemoveSubgroup(in  s subcgroup,
                     in  t flags);
    properties:
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly s Where = '...';
      readonly s What = '...';
      readonly s Options = '...';
      readonly s Type = '...';
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly t TimeoutUSec = ...;
      readonly u ControlPID = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly u DirectoryMode = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly b SloppyOptions = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly b LazyUnmount = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly b ForceUnmount = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("const")
      readonly b ReadWriteOnly = ...;
      readonly s Result = '...';
      readonly s ReloadResult = '...';
      readonly s CleanResult = '...';
      readonly u UID = ...;
      readonly u GID = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("invalidates")
      readonly a(sasbttttuii) ExecMount = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("invalidates")
      readonly a(sasbttttuii) ExecUnmount = [...];
      @org.freedesktop.DBus.Property.EmitsChangedSignal("invalidates")
      readonly a(sasbttttuii) ExecRemount = [...];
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

## Properties

Most of the properties map directly to the corresponding settings in mount unit files. As mount units invoke the `/usr/bin/mount` command, their bus objects include implicit `ExecMount` (and similar) fields which contain information about processes to execute. They also share most of the fields related to the execution context that Service objects expose (see above). In addition to these properties there are the following:

`ControlPID` contains the PID of the currently running `/usr/bin/mount` or `/usr/bin/umount` command if there is one running, otherwise 0.

`Result` contains a value explaining why a mount unit failed if it failed. It can take the values `success`, `resources`, `timeout`, `exit-code`, `signal`, or `core-dump` which have the identical meaning as the corresponding values of the corresponding field of service unit objects (see above).
