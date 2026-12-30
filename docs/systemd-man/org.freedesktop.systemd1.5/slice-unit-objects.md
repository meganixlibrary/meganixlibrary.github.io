---
title: "org.freedesktop.systemd1(5): Slice Unit Objects"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/org.freedesktop.systemd1.html#Slice%20Unit%20Objects"
license: "LGPL-2.1-or-later"
summary: "The D-Bus interface of systemd"
part_of: "org.freedesktop.systemd1.5.md"
---

# org.freedesktop.systemd1(5): Slice Unit Objects

All slice unit objects implement the `org.freedesktop.systemd1.Slice` interface (described here) in addition to the generic `org.freedesktop.systemd1.Unit` interface (see above).

```
node /org/freedesktop/systemd1/unit/system_2eslice {
  interface org.freedesktop.systemd1.Slice {
    methods:
      GetProcesses(out a(sus) processes);
      AttachProcesses(in  s subcgroup,
                      in  au pids);
      RemoveSubgroup(in  s subcgroup,
                     in  t flags);
    properties:
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly u ConcurrencyHardMax = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly u ConcurrencySoftMax = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly u ActivatingConcurrencyMax = ...;
      @org.freedesktop.DBus.Property.EmitsChangedSignal("false")
      readonly u NCurrentlyActive = ...;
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
  };
  interface org.freedesktop.DBus.Peer { ... };
  interface org.freedesktop.DBus.Introspectable { ... };
  interface org.freedesktop.DBus.Properties { ... };
  interface org.freedesktop.systemd1.Unit { ... };
};
```

## Properties

Most properties correspond directly with the matching settings in slice unit files.

`ManagedOOMMemoryPressureDurationUSec` implements the destination parameter of the unit file setting `ManagedOOMMemoryPressureDurationSec=` listed in [systemd.resource-control(5)](../systemd.resource-control.5.md). Note the time unit is expressed in `μs`.
