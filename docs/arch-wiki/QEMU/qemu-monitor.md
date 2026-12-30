---
title: "QEMU: QEMU monitor"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/QEMU#QEMU_monitor"
license: "GFDL-1.3-or-later"
categories: ["Emulation", "Hypervisors"]
revision: 887944
updated: "2026-10-15"
part_of: "QEMU.md"
---

# QEMU: QEMU monitor

While QEMU is running, a monitor console is provided in order to provide several ways to interact with the virtual machine running. The QEMU monitor offers interesting capabilities such as obtaining information about the current virtual machine, hotplugging devices, creating snapshots of the current state of the virtual machine, etc. To see the list of all commands, run `help` or `?` in the QEMU monitor console or review the relevant section of the [official QEMU documentation](https://www.qemu.org/docs/master/system/monitor.html).

## Accessing the monitor console

### Graphical view

When using the `std` default graphics option, one can access the QEMU monitor by pressing `Ctrl+Alt+2` or by clicking *View > compatmonitor0* in the QEMU window. To return to the virtual machine graphical view either press `Ctrl+Alt+1` or click *View > VGA*.

However, the standard method of accessing the monitor is not always convenient and does not work in all graphic outputs QEMU supports.

### Telnet

To enable [telnet](../Telnet.md), run QEMU with the `-monitor telnet:127.0.0.1:port,server,nowait` parameter. When the virtual machine is started you will be able to access the monitor via telnet:

```
$ telnet 127.0.0.1 port
```

> **Note:** If `127.0.0.1` is specified as the IP to listen it will be only possible to connect to the monitor from the same host QEMU is running on. If connecting from remote hosts is desired, QEMU must be told to listen `0.0.0.0` as follows: `-monitor telnet:0.0.0.0:port,server,nowait`. Keep in mind that it is recommended to have a [firewall](../Category/Firewalls.md) configured in this case or make sure your local network is completely trustworthy since this connection is completely unauthenticated and unencrypted.

### UNIX socket

Run QEMU with the `-monitor unix:socketfile,server,nowait` parameter. Then you can connect with either [socat](https://archlinux.org/packages/?name=socat), [nmap](https://archlinux.org/packages/?name=nmap) or [openbsd-netcat](https://archlinux.org/packages/?name=openbsd-netcat).

For example, if QEMU is run via:

```
$ qemu-system-x86_64 -monitor unix:/tmp/monitor.sock,server,nowait [...]
```

It is possible to connect to the monitor with:

```
$ socat - UNIX-CONNECT:/tmp/monitor.sock
```

Or with:

```
$ nc -U /tmp/monitor.sock
```

Alternatively with [nmap](https://archlinux.org/packages/?name=nmap):

```
$ ncat -U /tmp/monitor.sock
```

### TCP

You can expose the monitor over TCP with the argument `-monitor tcp:127.0.0.1:port,server,nowait`. Then connect with [openbsd-netcat](https://archlinux.org/packages/?name=openbsd-netcat) by running:

```
$ nc 127.0.0.1 port
```

> **Note:** In order to be able to connect to the tcp socket from other devices other than the same host QEMU is being run on you need to listen to `0.0.0.0` like explained in the telnet case. The same security warnings apply in this case as well.

### Standard I/O

It is possible to access the monitor automatically from the same terminal QEMU is being run by running it with the argument `-monitor stdio`.

## Sending keyboard presses to the virtual machine using the monitor console

Some combinations of keys may be difficult to perform on virtual machines due to the host intercepting them instead in some configurations (a notable example is the `Ctrl+Alt+F*` key combinations, which change the active tty). To avoid this problem, the problematic combination of keys may be sent via the monitor console instead. Switch to the monitor and use the `sendkey` command to forward the necessary keypresses to the virtual machine. For example:

```
(qemu) sendkey ctrl-alt-f2
```

## Creating and managing snapshots via the monitor console

> **Note:** This feature will **only** work when the virtual machine disk image is in *qcow2* format. It will not work with *raw* images.

It is sometimes desirable to save the current state of a virtual machine and having the possibility of reverting the state of the virtual machine to that of a previously saved snapshot at any time. The QEMU monitor console provides the user with the necessary utilities to create snapshots, manage them, and revert the machine state to a saved snapshot.

- Use `savevm name` in order to create a snapshot with the tag *name*.
- Use `loadvm name` to revert the virtual machine to the state of the snapshot *name*.
- Use `delvm name` to delete the snapshot tagged as *name*.
- Use `info snapshots` to see a list of saved snapshots. Snapshots are identified by both an auto-incremented ID number and a text tag (set by the user on snapshot creation).

## Running the virtual machine in immutable mode

It is possible to run a virtual machine in a frozen state so that all changes will be discarded when the virtual machine is powered off just by running QEMU with the `-snapshot` parameter. When the disk image is written by the guest, changes will be saved in a temporary file in `/tmp` and will be discarded when QEMU halts.

However, if a machine is running in frozen mode it is still possible to save the changes to the disk image if it is afterwards desired by using the monitor console and running the following command:

```
(qemu) commit all
```

If snapshots are created when running in frozen mode they will be discarded as soon as QEMU is exited unless changes are explicitly commited to disk, as well.

## Pause and power options via the monitor console

Some operations of a physical machine can be emulated by QEMU using some monitor commands:

- `system_powerdown` will send an ACPI shutdown request to the virtual machine. This effect is similar to the power button in a physical machine.
- `system_reset` will reset the virtual machine similarly to a reset button in a physical machine. This operation can cause data loss and file system corruption since the virtual machine is not cleanly restarted.
- `stop` will pause the virtual machine.
- `cont` will resume a virtual machine previously paused.

## Taking screenshots of the virtual machine

Screenshots of the virtual machine graphic display can be obtained in the PPM format by running the following command in the monitor console:

```
(qemu) screendump file.ppm
```
