---
title: "QEMU: QEMU machine protocol"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/QEMU#QEMU_machine_protocol"
license: "GFDL-1.3-or-later"
categories: ["Emulation", "Hypervisors"]
revision: 887944
updated: "2026-10-15"
part_of: "QEMU.md"
---

# QEMU: QEMU machine protocol

The QEMU machine protocol (QMP) is a JSON-based protocol which allows applications to control a QEMU instance. Similarly to the [#QEMU monitor](qemu-monitor.md) it offers ways to interact with a running machine and the JSON protocol allows to do it programmatically. The description of all the QMP commands can be found in [qmp-commands](https://raw.githubusercontent.com/coreos/qemu/master/qmp-commands.hx).

## Start QMP

The usual way to control the guest using the QMP protocol, is to open a TCP socket when launching the machine using the `-qmp` option. Here it is using for example the TCP port 4444:

```
$ qemu-system-x86_64 [...] -qmp tcp:localhost:4444,server,nowait
```

Then one way to communicate with the QMP agent is to use [netcat](../Network_tools.md#netcat):

`nc localhost 4444`
```
{"QMP": {"version": {"qemu": {"micro": 0, "minor": 1, "major": 3}, "package": ""}, "capabilities": []} } 
```

At this stage, the only command that can be recognized is `qmp_capabilities`, so that QMP enters into command mode. Type:

```
{"execute": "qmp_capabilities"}
```

Now, QMP is ready to receive commands, to retrieve the list of recognized commands, use:

```
{"execute": "query-commands"}
```

## Live merging of child image into parent image

It is possible to merge a running snapshot into its parent by issuing a `block-commit` command. In its simplest form the following line will commit the child into its parent:

```
{"execute": "block-commit", "arguments": {"device": "devicename"}}
```

Upon reception of this command, the handler looks for the base image and converts it from read only to read write mode and then runs the commit job.

Once the *block-commit* operation has completed, the event `BLOCK_JOB_READY` will be emitted, signalling that the synchronization has finished. The job can then be gracefully completed by issuing the command `block-job-complete`:

```
{"execute": "block-job-complete", "arguments": {"device": "devicename"}}
```

Until such a command is issued, the *commit* operation remains active. After successful completion, the base image remains in read write mode and becomes the new active layer. On the other hand, the child image becomes invalid and it is the responsibility of the user to clean it up.

> **Tip:** The list of device and their names can be retrieved by executing the command `query-block` and parsing the results. The device name is in the `device` field, for example `ide0-hd0` for the hard disk in this example:
>
> `{"execute": "query-block"}`
> ```
> {"return": [{"io-status": "ok", "device": "ide0-hd0", "locked": false, "removable": false, "inserted": {"iops_rd": 0, "detect_zeroes": "off", "image": {"backing-image": {"virtual-size": 27074281472, "filename": "parent.qcow2", ... }
> ```

## Live creation of a new snapshot

To create a new snapshot out of a running image, run the command:

```
{"execute": "blockdev-snapshot-sync", "arguments": {"device": "devicename","snapshot-file": "new_snapshot_name.qcow2"}}
```

This creates an overlay file named `new_snapshot_name.qcow2` which then becomes the new active layer.
