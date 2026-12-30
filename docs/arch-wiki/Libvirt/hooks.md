---
title: "libvirt: Hooks"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Libvirt#Hooks"
license: "GFDL-1.3-or-later"
aliases: ["Libvirtd"]
categories: ["Virtualization"]
revision: 887425
updated: "2026-10-09"
part_of: "Libvirt.md"
---

# libvirt: Hooks

Hooks are scripts that are triggered by different events happening while starting and running the libvirt daemon. They can be used to execute commands needed in preparation to launch a guest like setup networks or reserve memory.

The following hooks exists:

- daemon - occasions to trigger: start, shutdown, reload
- qemu - occasions to trigger: prepare, start, started, stopped, release, migrate, restore, reconnect, attach
- lxc - occasions to trigger: prepare, start, started, stopped, release, reconnect
- libxl - occasions to trigger: prepare, start, started, stopped, release migrate, reconnect
- network - occasions to trigger: start, started, stopped, port-created, updated, port-deleted

See [the libvirt Documentation](https://www.libvirt.org/hooks.html) for details about each hook and trigger.

## Create a hook

Hooks are represented by scripts located at `/etc/libvirt/hooks`. If the folder does not exist, you have to create it. Each hook is represented by a script in this folder with the same name (e.g. `/etc/libvirt/hooks/qemu`) or a sub-folder (e.g. `/etc/libvirt/hooks/qemu.d/`). The later can contain different scripts, which are all run at the trigger points. The scripts are run like any other scripts, so they need to start with the declaration of the command interpreter to use (e.g. `#!/bin/bash`) and be [executable](../Help/Reading.md#make-executable) by the libvirt user.

Every time a trigger point is met, the script is run. For example, the daemon script would run at least two times in a start/stop cycle of the system, at start and at shutdown. To run an command only at a given point, you have to implement conditions in the script. To do this, libvirt passes parameters which can be used to identify the current trigger condition.

According to the libvirt documentation these parameters are defined as follows:

- Parameter 1: The name of the object involved in the operation
- Parameter 2: The name of the operation being performed
- Parameter 3: Used if a sub-operation is to be named
- Parameter 4: An extra argument if needed

If one of the arguments is not applicable, a dash is passed.

> **Note:** If the hooks are not working after creating your script, try restarting the libvirt daemon. With the new modular daemons, the daemon to restart depends on the hook (e.g. `virtqemud` for the `qemu` hook).

### Example

To run an command every time you start an qemu guest, before any resources are allocated, you can use the qemu hook. At this point, libvirt runs the hooks like this: `/etc/libvirt/hooks/qemu <guest_name> prepare begin -` The script for this could like this:

`/etc/libvirt/hooks/qemu`
```
#!/bin/bash
guest_name="$1"
libvirt_task="$2"
if [ "$libvirt_task" = "prepare" ]; then
	<run some important code here>
fi
```

If the guest is stopped, the same script would be run, but this time the daemon would start the command like this: `/etc/libvirt/hooks/qemu <guest_name> stopped end -`
