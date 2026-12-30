---
title: "User Interface for Resource Control feature (resctrl): Resource alloc and monitor groups"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/filesystems/resctrl.html#resource-alloc-and-monitor-groups"
license: "GPL-2.0-only"
part_of: "filesystems/resctrl.md"
---

# User Interface for Resource Control feature (resctrl): Resource alloc and monitor groups

Resource groups are represented as directories in the resctrl file system. The default group is the root directory which, immediately after mounting, owns all the tasks and cpus in the system and can make full use of all resources.

On a system with RDT control features additional directories can be created in the root directory that specify different amounts of each resource (see "schemata" below). The root and these additional top level directories are referred to as "CTRL_MON" groups below.

On a system with RDT monitoring the root directory and other top level directories contain a directory named "mon_groups" in which additional directories can be created to monitor subsets of tasks in the CTRL_MON group that is their ancestor. These are called "MON" groups in the rest of this document.

Removing a directory will move all tasks and cpus owned by the group it represents to the parent. Removing one of the created CTRL_MON groups will automatically remove all MON groups below it.

Moving MON group directories to a new parent CTRL_MON group is supported for the purpose of changing the resource allocations of a MON group without impacting its monitoring data or assigned tasks. This operation is not allowed for MON groups which monitor CPUs. No other move operation is currently allowed other than simply renaming a CTRL_MON or MON group.

All groups contain the following files:

- **"tasks":**

  Reading this file shows the list of all tasks that belong to this group. Writing a task id to the file will add a task to the group. Multiple tasks can be added by separating the task ids with commas. Tasks will be assigned sequentially. Multiple failures are not supported. A single failure encountered while attempting to assign a task will cause the operation to abort and already added tasks before the failure will remain in the group. Failures will be logged to /sys/fs/resctrl/info/last_cmd_status.

  If the group is a CTRL_MON group the task is removed from whichever previous CTRL_MON group owned the task and also from any MON group that owned the task. If the group is a MON group, then the task must already belong to the CTRL_MON parent of this group. The task is removed from any previous MON group.

- **"cpus":**

  Reading this file shows a bitmask of the logical CPUs owned by this group. Writing a mask to this file will add and remove CPUs to/from this group. As with the tasks file a hierarchy is maintained where MON groups may only include CPUs owned by the parent CTRL_MON group. When the resource group is in pseudo-locked mode this file will only be readable, reflecting the CPUs associated with the pseudo-locked region.

- **"cpus_list":**

  Just like "cpus", only using ranges of CPUs instead of bitmasks.

When control is enabled all CTRL_MON groups will also contain:

- **"schemata":**

  A list of all the resources available to this group. Each resource has its own line and format - see below for details.

- **"size":**

  Mirrors the display of the "schemata" file to display the size in bytes of each allocation instead of the bits representing the allocation.

- **"mode":**

  The "mode" of the resource group dictates the sharing of its allocations. A "shareable" resource group allows sharing of its allocations while an "exclusive" resource group does not. A cache pseudo-locked region is created by first writing "pseudo-locksetup" to the "mode" file before writing the cache pseudo-locked region's schemata to the resource group's "schemata" file. On successful pseudo-locked region creation the mode will automatically change to "pseudo-locked".

- **"ctrl_hw_id":**

  Available only with debug option. The identifier used by hardware for the control group. On x86 this is the CLOSID.

When monitoring is enabled all MON groups will also contain:

- **"mon_data":**

  This contains a set of files organized by L3 domain and by RDT event. E.g. on a system with two L3 domains there will be subdirectories "mon_L3_00" and "mon_L3_01". Each of these directories have one file per event (e.g. "llc_occupancy", "mbm_total_bytes", and "mbm_local_bytes"). In a MON group these files provide a read out of the current value of the event for all tasks in the group. In CTRL_MON groups these files provide the sum for all tasks in the CTRL_MON group and all tasks in MON groups. Please see example section for more details on usage. On systems with Sub-NUMA Cluster (SNC) enabled there are extra directories for each node (located within the "mon_L3_XX" directory for the L3 cache they occupy). These are named "mon_sub_L3_YY" where "YY" is the node number.

  When the 'mbm_event' counter assignment mode is enabled, reading an MBM event of a MON group returns 'Unassigned' if no hardware counter is assigned to it. For CTRL_MON groups, 'Unassigned' is returned if the MBM event does not have an assigned counter in the CTRL_MON group nor in any of its associated MON groups.

- **"mon_hw_id":**

  Available only with debug option. The identifier used by hardware for the monitor group. On x86 this is the RMID.

When monitoring is enabled all MON groups may also contain:

- **"mbm_L3_assignments":**

  Exists when "mbm_event" counter assignment mode is supported and lists the counter assignment states of the group.

  The assignment list is displayed in the following format:

  \<Event>:\<Domain ID>=\<Assignment state>;\<Domain ID>=\<Assignment state>

  - **Event: A valid MBM event in the**

    /sys/fs/resctrl/info/L3_MON/event_configs directory.

  - **Domain ID: A valid domain ID. When writing, '\*' applies the changes**

    to all the domains.

  Assignment states:

  \_ : No counter assigned.

  e : Counter assigned exclusively.

  Example:

  To display the counter assignment states for the default group. :

  ```
  # cd /sys/fs/resctrl
  # cat /sys/fs/resctrl/mbm_L3_assignments
    mbm_total_bytes:0=e;1=e
    mbm_local_bytes:0=e;1=e
  ```

  Assignments can be modified by writing to the interface.

  Examples:

  To unassign the counter associated with the mbm_total_bytes event on domain 0: :

  ```
  # echo "mbm_total_bytes:0=_" > /sys/fs/resctrl/mbm_L3_assignments
  # cat /sys/fs/resctrl/mbm_L3_assignments
    mbm_total_bytes:0=_;1=e
    mbm_local_bytes:0=e;1=e
  ```

  To unassign the counter associated with the mbm_total_bytes event on all the domains: :

  ```
  # echo "mbm_total_bytes:*=_" > /sys/fs/resctrl/mbm_L3_assignments
  # cat /sys/fs/resctrl/mbm_L3_assignments
    mbm_total_bytes:0=_;1=_
    mbm_local_bytes:0=e;1=e
  ```

  To assign a counter associated with the mbm_total_bytes event on all domains in exclusive mode: :

  ```
  # echo "mbm_total_bytes:*=e" > /sys/fs/resctrl/mbm_L3_assignments
  # cat /sys/fs/resctrl/mbm_L3_assignments
    mbm_total_bytes:0=e;1=e
    mbm_local_bytes:0=e;1=e
  ```

When the "mba_MBps" mount option is used all CTRL_MON groups will also contain:

- **"mba_MBps_event":**

  Reading this file shows which memory bandwidth event is used as input to the software feedback loop that keeps memory bandwidth below the value specified in the schemata file. Writing the name of one of the supported memory bandwidth events found in /sys/fs/resctrl/info/L3_MON/mon_features changes the input event.

## Resource allocation rules

When a task is running the following rules define which resources are available to it:

1)  If the task is a member of a non-default group, then the schemata for that group is used.
2)  Else if the task belongs to the default group, but is running on a CPU that is assigned to some specific group, then the schemata for the CPU's group is used.
3)  Otherwise the schemata for the default group is used.

## Resource monitoring rules

1)  If a task is a member of a MON group, or non-default CTRL_MON group then RDT events for the task will be reported in that group.
2)  If a task is a member of the default CTRL_MON group, but is running on a CPU that is assigned to some specific group, then the RDT events for the task will be reported in that group.
3)  Otherwise RDT events for the task will be reported in the root level "mon_data" group.
