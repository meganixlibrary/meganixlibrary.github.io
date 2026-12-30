---
title: "org.freedesktop.systemd1(5): History"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/org.freedesktop.systemd1.html#History"
license: "LGPL-2.1-or-later"
summary: "The D-Bus interface of systemd"
part_of: "org.freedesktop.systemd1.5.md"
---

# org.freedesktop.systemd1(5): History

## The Manager Object

`RuntimeWatchdogPreUSec` and `RuntimeWatchdogPreGovernor` were added in version 251.

`WatchdogDevice`, `WatchdogLastPingTimestamp`, `WatchdogLastPingTimestampMonotonic`, `DefaultDeviceTimeoutUSec`, `DumpUnitsMatchingPatterns()`, and `DumpUnitsMatchingPatternsByFileDescriptor()` were added in version 252.

`GetUnitByPIDFD()` and `DisableUnitFilesWithFlagsAndInstallInfo()` were added in version 253.

`ConfidentialVirtualization`, `DefaultIOAccounting`, `DefaultIPAccounting`, `DefaultMemoryPressureThresholdUSec`, `DefaultMemoryPressureWatch`, `QueueSignalUnit()`, `SoftReboot()`, and `DumpUnitFileDescriptorStore()` were added in version 254.

`StartAuxiliaryScope()` was added in version 256, deprecated in version 257, removed in version 258.

`ShutdownStartTimestamp`, `ShutdownStartTimestampMonotonic`, and `SoftRebootsCount` were added in version 256.

`DefaultRestrictSUIDSGID`, `RemoveSubgroupFromUnit()`, and `KillUnitSubgroup()` were added in version 258.

`TransactionsWithOrderingCycle` was added in version 259.

`DefaultMemoryZSwapWriteback`, `DefaultCPUPressureThresholdUSec`, `DefaultCPUPressureWatch`, `DefaultIOPressureThresholdUSec`, `DefaultIOPressureWatch`, `ReloadCount`, `EventLoopRateLimitIntervalUSec`, and `EventLoopRateLimitBurst` were added in version 261.

`KExecCount`, `EnqueueUnitJobMany()`, `ShutdownFinishTimestamp`, `ShutdownFinishTimestampMonotonic`, `PreviousShutdownStartTimestamp`, `PreviousShutdownStartTimestampMonotonic`, `PreviousShutdownFinishTimestamp`, `PreviousShutdownFinishTimestampMonotonic`, `PreviousShutdownLateStartTimestamp`, `PreviousShutdownLateStartTimestampMonotonic`, `PreviousShutdownLateFinishTimestamp`, and `PreviousShutdownLateFinishTimestampMonotonic` were added in version 262.

## Unit Objects

`Upholds` and `UpheldBy` were added in version 251.

`AccessSELinuxContext` and `ActivationDetails` were added in version 252.

`QueueSignal()` was added in version 254.

`SurviveFinalKillSignal` was added in version 255.

`WantsMountsFor` was added in version 256.

`DebugInvocation`, and `CanLiveMount` were added in version 257.

## Service Unit Objects

`ControlGroupId` and `ExtensionDirectories` were added in version 251.

`OpenFile`, `ReloadSignal`, `MemoryZSwapMax`, and `LogFilterPatterns` were added in version 253.

`RestartMode`, `RestartSteps`, `RestartMaxDelayUSec`, `RestartUSecNext`, `FileDescriptorStorePreserve`, `DumpFileDescriptorStore()`, `DelegateSubgroup`, `DefaultStartupMemoryLow`, `StartupMemoryLow`, `StartupMemoryHigh`, `StartupMemoryMax`, `StartupMemorySwapMax`, `StartupMemoryZSwapMax`, `MemoryPressureWatch`, `MemoryPressureThresholdUSec`, `RootEphemeral`, `ImportCredential`, `MemoryKSM`, `RootImagePolicy`, `MountImagePolicy`, and `ExtensionImagePolicy` were added in version 254.

`NFTSet`, `SetLoginEnvironment`, `CoredumpReceive`, `MemoryPeak`, `MemorySwapCurrent`, `MemorySwapPeak`, and `MemoryZSwapCurrent` were added in version 255.

`EffectiveMemoryHigh`, `EffectiveMemoryMax`, `EffectiveTasksMax`, `MemoryZSwapWriteback`, `ExecMainHandoffTimestampMonotonic`, and `ExecMainHandoffTimestamp` were added in version 256.

`StatusBusError`, `StatusVarlinkError`, `LiveMountResult`, `PrivateTmpEx`, `ImportCredentialEx`, `ExtraFileDescriptorNames`, `ManagedOOMMemoryPressureDurationUSec`, `BindLogSockets`, `ProtectControlGroupsEx`, `PrivateUsersEx`, and `PrivatePIDs` were added in version 257.

`ProtectHostnameEx`, `DelegateNamespaces`, `PrivateBPF`, `BPFDelegateCommands`, `BPFDelegateMaps`, `BPFDelegatePrograms`, `BPFDelegateAttachments`, `RemoveSubGroup()`, `StateDirectoryQuota`, `StateDirectoryQuotaUsage`, `StateDirectoryAccounting`, `CacheDirectoryQuota`, `CacheDirectoryQuotaUsage`, `CacheDirectoryAccounting`, `LogsDirectoryQuota`, `LogsDirectoryQuotaUsage`, `LogsDirectoryAccounting`, and `KillSubgroup()` were added in version 258.

`UserNamespacePath`, `OOMKills`, `ManagedOOMKills`, `ExecReloadPost`, and `ExecReloadPostEx` were added in version 259.

`BindNetworkInterface`, `MemoryTHP`, `RefreshOnReload`, and `RootMStack` were added in version 260.

`CPUPressureThresholdUSec`, `CPUPressureWatch`, `IOPressureThresholdUSec`, `IOPressureWatch`, `CPUSetPartition`, and `OOMRules` were added in version 261.

`LUOSession` was added in version 262.

`RestartRandomizedDelayUSec` was added in version 262.

## Socket Unit Objects

`ControlGroupId` and `ExtensionDirectories` were added in version 251.

`MemoryZSwapMax` and `LogFilterPatterns` were added in version 253.

`DelegateSubgroup`, `DefaultStartupMemoryLow`, `StartupMemoryLow`, `StartupMemoryHigh`, `StartupMemoryMax`, `StartupMemorySwapMax`, `StartupMemoryZSwapMax`, `MemoryPressureWatch`, `MemoryPressureThresholdUSec`, `RootEphemeral`, `ImportCredential`, `MemoryKSM`, `RootImagePolicy`, `MountImagePolicy`, and `ExtensionImagePolicy` were added in version 254.

`PollLimitIntervalUSec`, `PollLimitBurst`, `NFTSet`, `SetLoginEnvironment`, `CoredumpReceive`, `MemoryPeak`, `MemorySwapCurrent`, `MemorySwapPeak`, and `MemoryZSwapCurrent` were added in version 255.

`EffectiveMemoryHigh`, `EffectiveMemoryMax`, `EffectiveTasksMax`, `MemoryZSwapWriteback`, and `PassFileDescriptorsToExec` were added in version 256.

`PrivateTmpEx`, `ImportCredentialEx`, `BindLogSockets`, `PrivateUsersEx`, `ManagedOOMMemoryPressureDurationUSec`, `ProtectControlGroupsEx`, and `PrivatePIDs` were added in version 257.

`ProtectHostnameEx`, `PassPIDFD`, `AcceptFileDescriptors`, `DelegateNamespaces`, `PrivateBPF`, `BPFDelegateCommands`, `BPFDelegateMaps`, `BPFDelegatePrograms`, `BPFDelegateAttachments`, `RemoveSubgroup()`, `DeferTrigger`, `DeferTriggerMaxUSec`, `StateDirectoryQuota`, `StateDirectoryQuotaUsage`, `StateDirectoryAccounting`, `CacheDirectoryQuota`, `CacheDirectoryQuotaUsage`, `CacheDirectoryAccounting`, `LogsDirectoryQuota`, `LogsDirectoryQuotaUsage`, `LogsDirectoryAccounting`, and `KillSubgroup()` were added in version 258.

`UserNamespacePath`, `OOMKills`, and `ManagedOOMKills` were added in 259.

`BindNetworkInterface` `MemoryTHP`, and `RootMStack` were added in version 260.

`CPUPressureThresholdUSec`, `CPUPressureWatch`, `IOPressureThresholdUSec`, `IOPressureWatch`, `CPUSetPartition`, and `OOMRules` were added in version 261.

`XAttrEntryPoint`, `XAttrListen`, and `XAttrAccept` were added in version 262.

## Mount Unit Objects

`ControlGroupId` and `ExtensionDirectories` were added in version 251.

`MemoryZSwapMax` and `LogFilterPatterns` were added in version 253.

`DelegateSubgroup`, `DefaultStartupMemoryLow`, `StartupMemoryLow`, `StartupMemoryHigh`, `StartupMemoryMax`, `StartupMemorySwapMax`, `StartupMemoryZSwapMax`, `MemoryPressureWatch`, `MemoryPressureThresholdUSec`, `RootEphemeral`, `ImportCredential`, `MemoryKSM`, `RootImagePolicy`, `MountImagePolicy`, and `ExtensionImagePolicy` were added in version 254.

`NFTSet`, `SetLoginEnvironment`, `CoredumpReceive`, `MemoryPeak`, `MemorySwapCurrent`, `MemorySwapPeak`, and `MemoryZSwapCurrent` were added in version 255.

`EffectiveMemoryHigh`, `EffectiveMemoryMax`, `EffectiveTasksMax`, and `MemoryZSwapWriteback` were added in version 256.

`PrivateTmpEx`, `ImportCredentialEx`, `BindLogSockets`, `PrivateUsersEx`, `ManagedOOMMemoryPressureDurationUSec`, `ProtectControlGroupsEx`, and `PrivatePIDs` were added in version 257.

`ProtectHostnameEx`, `DelegateNamespaces`, `PrivateBPF`, `BPFDelegateCommands`, `BPFDelegateMaps`, `BPFDelegatePrograms`, `BPFDelegateAttachments`, `RemoveSubgroup()`, `ReloadResult`, `CleanResult`, `StateDirectoryQuota`, `StateDirectoryQuotaUsage`, `StateDirectoryAccounting`, `CacheDirectoryQuota`, `CacheDirectoryQuotaUsage`, `CacheDirectoryAccounting`, `LogsDirectoryQuota`, `LogsDirectoryQuotaUsage`, `LogsDirectoryAccounting`, and `KillSubgroup()` were added in version 258.

`UserNamespacePath`, `OOMKills`, and `ManagedOOMKills` were added in 259.

`BindNetworkInterface` `MemoryTHP`, and `RootMStack` were added in version 260.

`CPUPressureThresholdUSec`, `CPUPressureWatch`, `IOPressureThresholdUSec`, `IOPressureWatch`, `CPUSetPartition`, and `OOMRules` were added in version 261.

## Swap Unit Objects

`ControlGroupId` and `ExtensionDirectories` were added in version 251.

`MemoryZSwapMax` and `LogFilterPatterns` were added in version 253.

`DelegateSubgroup`, `DefaultStartupMemoryLow`, `StartupMemoryLow`, `StartupMemoryHigh`, `StartupMemoryMax`, `StartupMemorySwapMax`, `StartupMemoryZSwapMax`, `MemoryPressureWatch`, `MemoryPressureThresholdUSec`, `RootEphemeral`, `ImportCredential`, `MemoryKSM`, `RootImagePolicy`, `MountImagePolicy`, and `ExtensionImagePolicy` were added in version 254.

`NFTSet`, `SetLoginEnvironment`, `CoredumpReceive`, `MemoryPeak`, `MemorySwapCurrent`, `MemorySwapPeak`, and `MemoryZSwapCurrent` were added in version 255.

`EffectiveMemoryHigh`, `EffectiveMemoryMax`, `EffectiveTasksMax`, and `MemoryZSwapWriteback` were added in version 256.

`PrivateTmpEx`, `ImportCredentialEx`, `BindLogSockets`, `PrivateUsersEx`, `ManagedOOMMemoryPressureDurationUSec`, `ProtectControlGroupsEx`, and `PrivatePIDs` were added in version 257.

`ProtectHostnameEx`, `DelegateNamespaces`, `PrivateBPF`, `BPFDelegateCommands`, `BPFDelegateMaps`, `BPFDelegatePrograms`, `BPFDelegateAttachments`, `RemoveSubgroup()`, `StateDirectoryQuota`, `StateDirectoryQuotaUsage`, `StateDirectoryAccounting`, `CacheDirectoryQuota`, `CacheDirectoryQuotaUsage`, `CacheDirectoryAccounting`, `LogsDirectoryQuota`, `LogsDirectoryQuotaUsage`, `LogsDirectoryAccounting`, and `KillSubgroup()` were added in version 258.

`UserNamespacePath`, `OOMKills`, and `ManagedOOMKills` were added in 259.

`BindNetworkInterface`, `MemoryTHP`, and `RootMStack` were added in version 260.

`CPUPressureThresholdUSec`, `CPUPressureWatch`, `IOPressureThresholdUSec`, `IOPressureWatch`, `CPUSetPartition`, and `OOMRules` were added in version 261.

## Slice Unit Objects

`ControlGroupId` was added in version 251.

`MemoryZSwapMax` was added in version 253.

`DelegateSubgroup`, `DefaultStartupMemoryLow`, `StartupMemoryLow`, `StartupMemoryHigh`, `StartupMemoryMax`, `StartupMemorySwapMax`, `StartupMemoryZSwapMax`, `MemoryPressureWatch`, and `MemoryPressureThresholdUSec` were added in version 254.

`NFTSet`, `CoredumpReceive`, `MemoryPeak`, `MemorySwapCurrent`, `MemorySwapPeak`, and `MemoryZSwapCurrent` were added in version 255.

`EffectiveMemoryHigh`, `EffectiveMemoryMax`, `EffectiveTasksMax`, and `MemoryZSwapWriteback` were added in version 256.

`ManagedOOMMemoryPressureDurationUSec` was added in version 257.

`ConcurrencyHardMax`, `ConcurrencySoftMax`, `NCurrentlyActive`, `RemoveSubgroup()`, and `KillSubgroup()` were added in version 258.

`OOMKills`, and `ManagedOOMKills` were added in 259.

`BindNetworkInterface` was added in version 260.

`CPUPressureThresholdUSec`, `CPUPressureWatch`, `IOPressureThresholdUSec`, `IOPressureWatch`, `CPUSetPartition`, and `OOMRules` were added in version 261.

`ActivatingConcurrencyMax` was added in version 262.

## Scope Unit Objects

`ControlGroupId` was added in version 251.

`OOMPolicy` and `MemoryZSwapMax` were added in version 253.

`DelegateSubgroup`, `DefaultStartupMemoryLow`, `StartupMemoryLow`, `StartupMemoryHigh`, `StartupMemoryMax`, `StartupMemorySwapMax`, `StartupMemoryZSwapMax`, `MemoryPressureWatch`, and `MemoryPressureThresholdUSec` were added in version 254.

`NFTSet`, `CoredumpReceive`, `MemoryPeak`, `MemorySwapCurrent`, `MemorySwapPeak`, and `MemoryZSwapCurrent` were added in version 255.

`EffectiveMemoryHigh`, `EffectiveMemoryMax`, `EffectiveTasksMax`, and `MemoryZSwapWriteback` were added in version 256.

`ManagedOOMMemoryPressureDurationUSec` was added in version 257.

`RemoveSubgroup()` and `KillSubgroup()` were added in version 258.

`OOMKills`, and `ManagedOOMKills` were added in 259.

`BindNetworkInterface` was added in version 260.

`CPUPressureThresholdUSec`, `CPUPressureWatch`, `IOPressureThresholdUSec`, `IOPressureWatch`, `CPUSetPartition`, and `OOMRules` were added in version 261.

## Job Objects

`ActivationDetails` was added in version 252.

## Timer Objects

`DeferReactivation` was added in version 257.

`RandomizedOffsetUSec` was added in version 258.
