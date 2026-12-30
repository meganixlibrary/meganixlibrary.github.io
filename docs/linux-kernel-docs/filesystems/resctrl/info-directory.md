---
title: "User Interface for Resource Control feature (resctrl): Info directory"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/filesystems/resctrl.html#info-directory"
license: "GPL-2.0-only"
part_of: "filesystems/resctrl.md"
---

# User Interface for Resource Control feature (resctrl): Info directory

The 'info' directory contains information about the enabled resources. Each resource has its own subdirectory. The subdirectory names reflect the resource names.

Each subdirectory contains the following files with respect to allocation:

Cache resource(L3/L2) subdirectory contains the following files related to allocation:

- **"num_closids":**

  The number of CLOSIDs which are valid for this resource. The kernel uses the smallest number of CLOSIDs of all enabled resources as limit.

- **"cbm_mask":**

  The bitmask which is valid for this resource. This mask is equivalent to 100%.

- **"min_cbm_bits":**

  The minimum number of consecutive bits which must be set when writing a mask.

- **"shareable_bits":**

  Bitmask of shareable resource with other executing entities (e.g. I/O). User can use this when setting up exclusive cache partitions. Note that some platforms support devices that have their own settings for cache use which can over-ride these bits.

- **"bit_usage":**

  Annotated capacity bitmasks showing how all instances of the resource are used. The legend is:

  > - **"0":**
  >
  >   Corresponding region is unused. When the system's resources have been allocated and a "0" is found in "bit_usage" it is a sign that resources are wasted.
  >
  > - **"H":**
  >
  >   Corresponding region is used by hardware only but available for software use. If a resource has bits set in "shareable_bits" but not all of these bits appear in the resource groups' schematas then the bits appearing in "shareable_bits" but no resource group will be marked as "H".
  >
  > - **"X":**
  >
  >   Corresponding region is available for sharing and used by hardware and software. These are the bits that appear in "shareable_bits" as well as a resource group's allocation.
  >
  > - **"S":**
  >
  >   Corresponding region is used by software and available for sharing.
  >
  > - **"E":**
  >
  >   Corresponding region is used exclusively by one resource group. No sharing allowed.
  >
  > - **"P":**
  >
  >   Corresponding region is pseudo-locked. No sharing allowed.

- **"sparse_masks":**

  Indicates if non-contiguous 1s value in CBM is supported.

  > - **"0":**
  >
  >   Only contiguous 1s value in CBM is supported.
  >
  > - **"1":**
  >
  >   Non-contiguous 1s value in CBM is supported.

Memory bandwidth(MB) subdirectory contains the following files with respect to allocation:

- **"min_bandwidth":**

  The minimum memory bandwidth percentage which user can request.

- **"bandwidth_gran":**

  The granularity in which the memory bandwidth percentage is allocated. The allocated b/w percentage is rounded off to the next control step available on the hardware. The available bandwidth control steps are: min_bandwidth + N \* bandwidth_gran.

- **"delay_linear":**

  Indicates if the delay scale is linear or non-linear. This field is purely informational only.

- **"thread_throttle_mode":**

  Indicator on Intel systems of how tasks running on threads of a physical core are throttled in cases where they request different memory bandwidth percentages:

  - **"max":**

    the smallest percentage is applied to all threads

  - **"per-thread":**

    bandwidth percentages are directly applied to the threads running on the core

If RDT monitoring is available there will be an "L3_MON" directory with the following files:

- **"num_rmids":**

  The number of RMIDs available. This is the upper bound for how many "CTRL_MON" + "MON" groups can be created.

- **"mon_features":**

  Lists the monitoring events if monitoring is enabled for the resource. Example:

  ```
  # cat /sys/fs/resctrl/info/L3_MON/mon_features
  llc_occupancy
  mbm_total_bytes
  mbm_local_bytes
  ```

  If the system supports Bandwidth Monitoring Event Configuration (BMEC), then the bandwidth events will be configurable. The output will be:

  ```
  # cat /sys/fs/resctrl/info/L3_MON/mon_features
  llc_occupancy
  mbm_total_bytes
  mbm_total_bytes_config
  mbm_local_bytes
  mbm_local_bytes_config
  ```

- **"mbm_total_bytes_config", "mbm_local_bytes_config":**

  Read/write files containing the configuration for the mbm_total_bytes and mbm_local_bytes events, respectively, when the Bandwidth Monitoring Event Configuration (BMEC) feature is supported. The event configuration settings are domain specific and affect all the CPUs in the domain. When either event configuration is changed, the bandwidth counters for all RMIDs of both events (mbm_total_bytes as well as mbm_local_bytes) are cleared for that domain. The next read for every RMID will report "Unavailable" and subsequent reads will report the valid value.

  Following are the types of events supported:

  | Bits | Description                                              |
  |------|----------------------------------------------------------|
  | 6    | Dirty Victims from the QOS domain to all types of memory |
  | 5    | Reads to slow memory in the non-local NUMA domain        |
  | 4    | Reads to slow memory in the local NUMA domain            |
  | 3    | Non-temporal writes to non-local NUMA domain             |
  | 2    | Non-temporal writes to local NUMA domain                 |
  | 1    | Reads to memory in the non-local NUMA domain             |
  | 0    | Reads to memory in the local NUMA domain                 |

  By default, the mbm_total_bytes configuration is set to 0x7f to count all the event types and the mbm_local_bytes configuration is set to 0x15 to count all the local memory events.

  Examples:

  - To view the current configuration:: :

    ```
    # cat /sys/fs/resctrl/info/L3_MON/mbm_total_bytes_config
    0=0x7f;1=0x7f;2=0x7f;3=0x7f

    # cat /sys/fs/resctrl/info/L3_MON/mbm_local_bytes_config
    0=0x15;1=0x15;3=0x15;4=0x15
    ```

  - To change the mbm_total_bytes to count only reads on domain 0, the bits 0, 1, 4 and 5 needs to be set, which is 110011b in binary (in hexadecimal 0x33): :

    ```
    # echo  "0=0x33" > /sys/fs/resctrl/info/L3_MON/mbm_total_bytes_config

    # cat /sys/fs/resctrl/info/L3_MON/mbm_total_bytes_config
    0=0x33;1=0x7f;2=0x7f;3=0x7f
    ```

  - To change the mbm_local_bytes to count all the slow memory reads on domain 0 and 1, the bits 4 and 5 needs to be set, which is 110000b in binary (in hexadecimal 0x30): :

    ```
    # echo  "0=0x30;1=0x30" > /sys/fs/resctrl/info/L3_MON/mbm_local_bytes_config

    # cat /sys/fs/resctrl/info/L3_MON/mbm_local_bytes_config
    0=0x30;1=0x30;3=0x15;4=0x15
    ```

- **"mbm_assign_mode":**

  The supported counter assignment modes. The enclosed brackets indicate which mode is enabled. The MBM events associated with counters may reset when "mbm_assign_mode" is changed. :

  ```
  # cat /sys/fs/resctrl/info/L3_MON/mbm_assign_mode
  [mbm_event]
  default
  ```

  "mbm_event":

  mbm_event mode allows users to assign a hardware counter to an RMID, event pair and monitor the bandwidth usage as long as it is assigned. The hardware continues to track the assigned counter until it is explicitly unassigned by the user. Each event within a resctrl group can be assigned independently.

  In this mode, a monitoring event can only accumulate data while it is backed by a hardware counter. Use "mbm_L3_assignments" found in each CTRL_MON and MON group to specify which of the events should have a counter assigned. The number of counters available is described in the "num_mbm_cntrs" file. Changing the mode may cause all counters on the resource to reset.

  Moving to mbm_event counter assignment mode requires users to assign the counters to the events. Otherwise, the MBM event counters will return 'Unassigned' when read.

  The mode is beneficial for AMD platforms that support more CTRL_MON and MON groups than available hardware counters. By default, this feature is enabled on AMD platforms with the ABMC (Assignable Bandwidth Monitoring Counters) capability, ensuring counters remain assigned even when the corresponding RMID is not actively used by any processor.

  "default":

  In default mode, resctrl assumes there is a hardware counter for each event within every CTRL_MON and MON group. On AMD platforms, it is recommended to use the mbm_event mode, if supported, to prevent reset of MBM events between reads resulting from hardware re-allocating counters. This can result in misleading values or display "Unavailable" if no counter is assigned to the event.

  - To enable "mbm_event" counter assignment mode: :

    ```
    # echo "mbm_event" > /sys/fs/resctrl/info/L3_MON/mbm_assign_mode
    ```

  - To enable "default" monitoring mode: :

    ```
    # echo "default" > /sys/fs/resctrl/info/L3_MON/mbm_assign_mode
    ```

- **"num_mbm_cntrs":**

  The maximum number of counters (total of available and assigned counters) in each domain when the system supports mbm_event mode.

  For example, on a system with maximum of 32 memory bandwidth monitoring counters in each of its L3 domains: :

  ```
  # cat /sys/fs/resctrl/info/L3_MON/num_mbm_cntrs
  0=32;1=32
  ```

- **"available_mbm_cntrs":**

  The number of counters available for assignment in each domain when mbm_event mode is enabled on the system.

  For example, on a system with 30 available [hardware] assignable counters in each of its L3 domains: :

  ```
  # cat /sys/fs/resctrl/info/L3_MON/available_mbm_cntrs
  0=30;1=30
  ```

- **"event_configs":**

  Directory that exists when "mbm_event" counter assignment mode is supported. Contains a sub-directory for each MBM event that can be assigned to a counter.

  Two MBM events are supported by default: mbm_local_bytes and mbm_total_bytes. Each MBM event's sub-directory contains a file named "event_filter" that is used to view and modify which memory transactions the MBM event is configured with. The file is accessible only when "mbm_event" counter assignment mode is enabled.

  List of memory transaction types supported:

  | Name | Description |
  |----|----|
  | dirty_victim_writes_all | Dirty Victims from the QOS domain to all types of memory |
  | remote_reads_slow_memory | Reads to slow memory in the non-local NUMA domain |
  | local_reads_slow_memory | Reads to slow memory in the local NUMA domain |
  | remote_non_temporal_writes | Non-temporal writes to non-local NUMA domain |
  | local_non_temporal_writes | Non-temporal writes to local NUMA domain |
  | remote_reads | Reads to memory in the non-local NUMA domain |
  | local_reads | Reads to memory in the local NUMA domain |

  For example:

  ```
  # cat /sys/fs/resctrl/info/L3_MON/event_configs/mbm_total_bytes/event_filter
  local_reads,remote_reads,local_non_temporal_writes,remote_non_temporal_writes,
  local_reads_slow_memory,remote_reads_slow_memory,dirty_victim_writes_all

  # cat /sys/fs/resctrl/info/L3_MON/event_configs/mbm_local_bytes/event_filter
  local_reads,local_non_temporal_writes,local_reads_slow_memory
  ```

  Modify the event configuration by writing to the "event_filter" file within the "event_configs" directory. The read/write "event_filter" file contains the configuration of the event that reflects which memory transactions are counted by it.

  For example:

  ```
  # echo "local_reads, local_non_temporal_writes" >
    /sys/fs/resctrl/info/L3_MON/event_configs/mbm_total_bytes/event_filter

  # cat /sys/fs/resctrl/info/L3_MON/event_configs/mbm_total_bytes/event_filter
   local_reads,local_non_temporal_writes
  ```

- **"mbm_assign_on_mkdir":**

  Exists when "mbm_event" counter assignment mode is supported. Accessible only when "mbm_event" counter assignment mode is enabled.

  Determines if a counter will automatically be assigned to an RMID, MBM event pair when its associated monitor group is created via mkdir. Enabled by default on boot, also when switched from "default" mode to "mbm_event" counter assignment mode. Users can disable this capability by writing to the interface.

  - **"0":**

    Auto assignment is disabled.

  - **"1":**

    Auto assignment is enabled.

  Example:

  ```
  # echo 0 > /sys/fs/resctrl/info/L3_MON/mbm_assign_on_mkdir
  # cat /sys/fs/resctrl/info/L3_MON/mbm_assign_on_mkdir
  0
  ```

- **"max_threshold_occupancy":**

  Read/write file provides the largest value (in bytes) at which a previously used LLC_occupancy counter can be considered for re-use.

Finally, in the top level of the "info" directory there is a file named "last_cmd_status". This is reset with every "command" issued via the file system (making new directories or writing to any of the control files). If the command was successful, it will read as "ok". If the command failed, it will provide more information that can be conveyed in the error returns from file operations. E.g. :

```
# echo L3:0=f7 > schemata
bash: echo: write error: Invalid argument
# cat info/last_cmd_status
mask f7 has non-consecutive 1-bits
```
