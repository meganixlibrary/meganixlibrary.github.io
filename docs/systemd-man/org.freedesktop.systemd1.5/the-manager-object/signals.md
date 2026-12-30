---
title: "org.freedesktop.systemd1(5): The Manager Object: Signals"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/org.freedesktop.systemd1.html#Signals"
license: "LGPL-2.1-or-later"
summary: "The D-Bus interface of systemd"
part_of: "org.freedesktop.systemd1.5/the-manager-object.md"
---

# org.freedesktop.systemd1(5): The Manager Object: Signals

Note that most signals are sent out only after `Subscribe()` has been invoked by at least one client. Make sure to invoke this method when subscribing to these signals!

`UnitNew()` and `UnitRemoved()` are sent out each time a new unit is loaded or unloaded. Note that this has little to do with whether a unit is available on disk or not, and simply reflects the units that are currently loaded into memory. The signals take two parameters: the primary unit name and the object path.

`JobNew()` and `JobRemoved()` are sent out each time a new job is queued or dequeued. Both signals take the numeric job ID, the bus path and the primary unit name for this job as arguments. `JobRemoved()` also includes a result string which is one of `done`, `canceled`, `timeout`, `failed`, `dependency`, or `skipped`. `done` indicates successful execution of a job. `canceled` indicates that a job has been canceled (via `CancelJob()` above) before it finished execution (this does not necessarily mean though that the job operation is actually cancelled too, see above). `timeout` indicates that the job timeout was reached. `failed` indicates that the job failed. `dependency` indicates that a job this job depended on failed and the job hence was removed as well. `skipped` indicates that a job was skipped because it did not apply to the unit's current state.

`StartupFinished()` is sent out when startup finishes. It carries six microsecond timespan values, each indicating how much boot time has been spent in the firmware (if known), in the boot loader (if known), in the kernel initialization phase, in the initrd (if known), in userspace and in total. These values may also be calculated from the `FirmwareTimestampMonotonic`, `LoaderTimestampMonotonic`, `InitRDTimestampMonotonic`, `UserspaceTimestampMonotonic`, and `FinishTimestampMonotonic` properties (see below).

`UnitFilesChanged()` is sent out each time the list of enabled or masked unit files on disk have changed.

`Reloading()` is sent out immediately before a daemon reload is done (with the boolean parameter set to True) and after a daemon reload is completed (with the boolean parameter set to False). This may be used by UIs to optimize UI updates.
