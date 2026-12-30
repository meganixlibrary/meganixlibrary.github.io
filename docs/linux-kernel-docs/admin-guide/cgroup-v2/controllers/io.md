---
title: "Control Group v2: Controllers: IO"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/cgroup-v2.html#io"
license: "GPL-2.0-only"
part_of: "admin-guide/cgroup-v2/controllers.md"
---

# Control Group v2: Controllers: IO

The "io" controller regulates the distribution of IO resources. This controller implements both weight based and absolute bandwidth or IOPS limit distribution; however, weight based distribution is available only if cfq-iosched is in use and neither scheme is available for blk-mq devices.

## IO Interface Files

> - **io.stat**
>
>   A read-only nested-keyed file.
>
>   Lines are keyed by \$MAJ:$MIN device numbers and not ordered. The following nested keys are defined.
>
>   > |        |                       |
>   > |--------|-----------------------|
>   > | rbytes | Bytes read            |
>   > | wbytes | Bytes written         |
>   > | rios   | Number of read IOs    |
>   > | wios   | Number of write IOs   |
>   > | dbytes | Bytes discarded       |
>   > | dios   | Number of discard IOs |
>
>   An example read output follows:
>
>   ```
>   8:16 rbytes=1459200 wbytes=314773504 rios=192 wios=353 dbytes=0 dios=0
>   8:0 rbytes=90430464 wbytes=299008000 rios=8950 wios=1252 dbytes=50331648 dios=3021
>   ```
>
> - **io.cost.qos**
>
>   A read-write nested-keyed file which exists only on the root cgroup.
>
>   This file configures the Quality of Service of the IO cost model based controller (CONFIG_BLK_CGROUP_IOCOST) which currently implements "io.weight" proportional control. Lines are keyed by \$MAJ:$MIN device numbers and not ordered. The line for a given device is populated on the first write for the device on "io.cost.qos" or "io.cost.model". The following nested keys are defined.
>
>   > |        |                                         |
>   > |--------|-----------------------------------------|
>   > | enable | Weight-based control enable             |
>   > | ctrl   | "auto" or "user"                        |
>   > | rpct   | Read latency percentile [0, 100]      |
>   > | rlat   | Read latency threshold                  |
>   > | wpct   | Write latency percentile [0, 100]     |
>   > | wlat   | Write latency threshold                 |
>   > | min    | Minimum scaling percentage [1, 10000] |
>   > | max    | Maximum scaling percentage [1, 10000] |
>
>   The controller is disabled by default and can be enabled by setting "enable" to 1. "rpct" and "wpct" parameters default to zero and the controller uses internal device saturation state to adjust the overall IO rate between "min" and "max".
>
>   When a better control quality is needed, latency QoS parameters can be configured. For example:
>
>   ```
>   8:16 enable=1 ctrl=auto rpct=95.00 rlat=75000 wpct=95.00 wlat=150000 min=50.00 max=150.0
>   ```
>
>   shows that on sdb, the controller is enabled, will consider the device saturated if the 95th percentile of read completion latencies is above 75ms or write 150ms, and adjust the overall IO issue rate between 50% and 150% accordingly.
>
>   The lower the saturation point, the better the latency QoS at the cost of aggregate bandwidth. The narrower the allowed adjustment range between "min" and "max", the more conformant to the cost model the IO behavior. Note that the IO issue base rate may be far off from 100% and setting "min" and "max" blindly can lead to a significant loss of device capacity or control quality. "min" and "max" are useful for regulating devices which show wide temporary behavior changes - e.g. a ssd which accepts writes at the line speed for a while and then completely stalls for multiple seconds.
>
>   When "ctrl" is "auto", the parameters are controlled by the kernel and may change automatically. Setting "ctrl" to "user" or setting any of the percentile and latency parameters puts it into "user" mode and disables the automatic changes. The automatic mode can be restored by setting "ctrl" to "auto".
>
> - **io.cost.model**
>
>   A read-write nested-keyed file which exists only on the root cgroup.
>
>   This file configures the cost model of the IO cost model based controller (CONFIG_BLK_CGROUP_IOCOST) which currently implements "io.weight" proportional control. Lines are keyed by \$MAJ:$MIN device numbers and not ordered. The line for a given device is populated on the first write for the device on "io.cost.qos" or "io.cost.model". The following nested keys are defined.
>
>   > |       |                                  |
>   > |-------|----------------------------------|
>   > | ctrl  | "auto" or "user"                 |
>   > | model | The cost model in use - "linear" |
>
>   When "ctrl" is "auto", the kernel may change all parameters dynamically. When "ctrl" is set to "user" or any other parameters are written to, "ctrl" become "user" and the automatic changes are disabled.
>
>   When "model" is "linear", the following model parameters are defined.
>
>   > |                  |                                          |
>   > |------------------|------------------------------------------|
>   > | [r|w]bps      | The maximum sequential IO throughput     |
>   > | [r|w]seqiops  | The maximum 4k sequential IOs per second |
>   > | [r|w]randiops | The maximum 4k random IOs per second     |
>
>   From the above, the builtin linear model determines the base costs of a sequential and random IO and the cost coefficient for the IO size. While simple, this model can cover most common device classes acceptably.
>
>   The IO cost model isn't expected to be accurate in absolute sense and is scaled to the device behavior dynamically.
>
>   If needed, tools/cgroup/iocost_coef_gen.py can be used to generate device-specific coefficients.
>
> - **io.weight**
>
>   A read-write flat-keyed file which exists on non-root cgroups. The default is "default 100".
>
>   The first line is the default weight applied to devices without specific override. The rest are overrides keyed by \$MAJ:$MIN device numbers and not ordered. The weights are in the range [1, 10000] and specifies the relative amount IO time the cgroup can use in relation to its siblings.
>
>   The default weight can be updated by writing either "default \$WEIGHT" or simply "\$WEIGHT". Overrides can be set by writing "\$MAJ:\$MIN \$WEIGHT" and unset by writing "\$MAJ:$MIN default".
>
>   An example read output follows:
>
>   ```
>   default 100
>   8:16 200
>   8:0 50
>   ```
>
> - **io.max**
>
>   A read-write nested-keyed file which exists on non-root cgroups.
>
>   BPS and IOPS based IO limit. Lines are keyed by \$MAJ:$MIN device numbers and not ordered. The following nested keys are defined.
>
>   > |       |                                    |
>   > |-------|------------------------------------|
>   > | rbps  | Max read bytes per second          |
>   > | wbps  | Max write bytes per second         |
>   > | riops | Max read IO operations per second  |
>   > | wiops | Max write IO operations per second |
>
>   When writing, any number of nested key-value pairs can be specified in any order. "max" can be specified as the value to remove a specific limit. If the same key is specified multiple times, the outcome is undefined.
>
>   BPS and IOPS are measured in each IO direction and IOs are delayed if limit is reached. Temporary bursts are allowed.
>
>   Setting read limit at 2M BPS and write at 120 IOPS for 8:16:
>
>   ```
>   echo "8:16 rbps=2097152 wiops=120" > io.max
>   ```
>
>   Reading returns the following:
>
>   ```
>   8:16 rbps=2097152 wbps=max riops=max wiops=120
>   ```
>
>   Write IOPS limit can be removed by writing the following:
>
>   ```
>   echo "8:16 wiops=max" > io.max
>   ```
>
>   Reading now returns the following:
>
>   ```
>   8:16 rbps=2097152 wbps=max riops=max wiops=max
>   ```
>
> - **io.pressure**
>
>   A read-only nested-keyed file.
>
>   Shows pressure stall information for IO. See Documentation/accounting/psi.rst for details.

## Writeback

Page cache is dirtied through buffered writes and shared mmaps and written asynchronously to the backing filesystem by the writeback mechanism. Writeback sits between the memory and IO domains and regulates the proportion of dirty memory by balancing dirtying and write IOs.

The io controller, in conjunction with the memory controller, implements control of page cache writeback IOs. The memory controller defines the memory domain that dirty memory ratio is calculated and maintained for and the io controller defines the io domain which writes out dirty pages for the memory domain. Both system-wide and per-cgroup dirty memory states are examined and the more restrictive of the two is enforced.

cgroup writeback requires explicit support from the underlying filesystem. Currently, cgroup writeback is implemented on ext2, ext4, btrfs, f2fs, and xfs. On other filesystems, all writeback IOs are attributed to the root cgroup.

There are inherent differences in memory and writeback management which affects how cgroup ownership is tracked. Memory is tracked per page while writeback per inode. For the purpose of writeback, an inode is assigned to a cgroup and all IO requests to write dirty pages from the inode are attributed to that cgroup.

As cgroup ownership for memory is tracked per page, there can be pages which are associated with different cgroups than the one the inode is associated with. These are called foreign pages. The writeback constantly keeps track of foreign pages and, if a particular foreign cgroup becomes the majority over a certain period of time, switches the ownership of the inode to that cgroup.

While this model is enough for most use cases where a given inode is mostly dirtied by a single cgroup even when the main writing cgroup changes over time, use cases where multiple cgroups write to a single inode simultaneously are not supported well. In such circumstances, a significant portion of IOs are likely to be attributed incorrectly. As memory controller assigns page ownership on the first use and doesn't update it until the page is released, even if writeback strictly follows page ownership, multiple cgroups dirtying overlapping areas wouldn't work as expected. It's recommended to avoid such usage patterns.

The sysctl knobs which affect writeback behavior are applied to cgroup writeback as follows.

> - **vm.dirty_background_ratio, vm.dirty_ratio**
>
>   These ratios apply the same to cgroup writeback with the amount of available memory capped by limits imposed by the memory controller and system-wide clean memory.
>
> - **vm.dirty_background_bytes, vm.dirty_bytes**
>
>   For cgroup writeback, this is calculated into ratio against total available memory and applied the same way as vm.dirty[\_background]\_ratio.

## IO Latency

This is a cgroup v2 controller for IO workload protection. You provide a group with a latency target, and if the average latency exceeds that target the controller will throttle any peers that have a lower latency target than the protected workload.

The limits are only applied at the peer level in the hierarchy. This means that in the diagram below, only groups A, B, and C will influence each other, and groups D and F will influence each other. Group G will influence nobody:

```
[root]
/          |            \
A          B            C
/  \        |
D    F       G
```

So the ideal way to configure this is to set io.latency in groups A, B, and C. Generally you do not want to set a value lower than the latency your device supports. Experiment to find the value that works best for your workload. Start at higher than the expected latency for your device and watch the avg_lat value in io.stat for your workload group to get an idea of the latency you see during normal operation. Use the avg_lat value as a basis for your real setting, setting at 10-15% higher than the value in io.stat.

## How IO Latency Throttling Works

io.latency is work conserving; so as long as everybody is meeting their latency target the controller doesn't do anything. Once a group starts missing its target it begins throttling any peer group that has a higher target than itself. This throttling takes 2 forms:

- Queue depth throttling. This is the number of outstanding IO's a group is allowed to have. We will clamp down relatively quickly, starting at no limit and going all the way down to 1 IO at a time.
- Artificial delay induction. There are certain types of IO that cannot be throttled without possibly adversely affecting higher priority groups. This includes swapping and metadata IO. These types of IO are allowed to occur normally, however they are "charged" to the originating group. If the originating group is being throttled you will see the use_delay and delay fields in io.stat increase. The delay value is how many microseconds that are being added to any process that runs in this group. Because this number can grow quite large if there is a lot of swapping or metadata IO occurring we limit the individual delay events to 1 second at a time.

Once the victimized group starts meeting its latency target again it will start unthrottling any peer groups that were throttled previously. If the victimized group simply stops doing IO the global counter will unthrottle appropriately.

## IO Latency Interface Files

> - **io.latency**
>
>   This takes a similar format as the other controllers.
>
>   > "MAJOR:MINOR target=\<target time in microseconds>"
>
> - **io.stat**
>
>   If the controller is enabled you will see extra stats in io.stat in addition to the normal ones.
>
>   > - **depth**
>   >
>   >   This is the current queue depth for the group.
>   >
>   > - **avg_lat**
>   >
>   >   This is an exponential moving average with a decay rate of 1/exp bound by the sampling interval. The decay rate interval can be calculated by multiplying the win value in io.stat by the corresponding number of samples based on the win value.
>   >
>   > - **win**
>   >
>   >   The sampling window size in milliseconds. This is the minimum duration of time between evaluation events. Windows only elapse with IO activity. Idle periods extend the most recent window.

## IO Priority

A single attribute controls the behavior of the I/O priority cgroup policy, namely the io.prio.class attribute. The following values are accepted for that attribute:

> - **no-change**
>
>   Do not modify the I/O priority class.
>
> - **promote-to-rt**
>
>   For requests that have a non-RT I/O priority class, change it into RT. Also change the priority level of these requests to 4. Do not modify the I/O priority of requests that have priority class RT.
>
> - **restrict-to-be**
>
>   For requests that do not have an I/O priority class or that have I/O priority class RT, change it into BE. Also change the priority level of these requests to 0. Do not modify the I/O priority class of requests that have priority class IDLE.
>
> - **idle**
>
>   Change the I/O priority class of all requests into IDLE, the lowest I/O priority class.
>
> - **none-to-rt**
>
>   Deprecated. Just an alias for promote-to-rt.

The following numerical values are associated with the I/O priority policies:

|                |     |
|----------------|-----|
| no-change      | 0   |
| promote-to-rt  | 1   |
| restrict-to-be | 2   |
| idle           | 3   |

The numerical value that corresponds to each I/O priority class is as follows:

|                               |     |
|-------------------------------|-----|
| IOPRIO_CLASS_NONE             | 0   |
| IOPRIO_CLASS_RT (real-time)   | 1   |
| IOPRIO_CLASS_BE (best effort) | 2   |
| IOPRIO_CLASS_IDLE             | 3   |

The algorithm to set the I/O priority class for a request is as follows:

- If I/O priority class policy is promote-to-rt, change the request I/O priority class to IOPRIO_CLASS_RT and change the request I/O priority level to 4.
- If I/O priority class policy is not promote-to-rt, translate the I/O priority class policy into a number, then change the request I/O priority class into the maximum of the I/O priority class policy number and the numerical I/O priority class.
