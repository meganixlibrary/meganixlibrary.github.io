---
title: "The kernel's command-line parameters: console="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=console%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: console=

```
console=        [KNL] Output console device and options.

        tty<n>  Use the virtual console device <n>.

        ttyS<n>[,options]
        ttyUSB0[,options]
                Use the specified serial port.  The options are of
                the form "bbbbpnf", where "bbbb" is the baud rate,
                "p" is parity ("n", "o", or "e"), "n" is number of
                bits, and "f" is flow control ("r" for RTS or
                omit it).  Default is "9600n8".

                See Documentation/admin-guide/serial-console.rst for more
                information.  See
                Documentation/networking/netconsole.rst for an
                alternative.

        <DEVNAME>:<n>.<n>[,options]
                Use the specified serial port on the serial core bus.
                The addressing uses DEVNAME of the physical serial port
                device, followed by the serial core controller instance,
                and the serial port instance. The options are the same
                as documented for the ttyS addressing above.

                The mapping of the serial ports to the tty instances
                can be viewed with:

                $ ls -d /sys/bus/serial-base/devices/*:*.*/tty/*
                /sys/bus/serial-base/devices/00:04:0.0/tty/ttyS0

                In the above example, the console can be addressed with
                console=00:04:0.0. Note that a console addressed this
                way will only get added when the related device driver
                is ready. The use of an earlycon parameter in addition to
                the console may be desired for console output early on.

        uart[8250],io,<addr>[,options]
        uart[8250],mmio,<addr>[,options]
        uart[8250],mmio16,<addr>[,options]
        uart[8250],mmio32,<addr>[,options]
        uart[8250],0x<addr>[,options]
                Start an early, polled-mode console on the 8250/16550
                UART at the specified I/O port or MMIO address,
                switching to the matching ttyS device later.
                MMIO inter-register address stride is either 8-bit
                (mmio), 16-bit (mmio16), or 32-bit (mmio32).
                If none of [io|mmio|mmio16|mmio32], <addr> is assumed
                to be equivalent to 'mmio'. 'options' are specified in
                the same format described for ttyS above; if unspecified,
                the h/w is not re-initialized.

        hvc<n>  Use the hypervisor console device <n>. This is for
                both Xen and PowerPC hypervisors.

        { null | "" }
                Use to disable console output, i.e., to have kernel
                console messages discarded.
                This must be the only console= parameter used on the
                kernel command line.

        If the device connected to the port is not a TTY but a braille
        device, prepend "brl," before the device type, for instance
                console=brl,ttyS0
        For now, only VisioBraille is supported.
```
