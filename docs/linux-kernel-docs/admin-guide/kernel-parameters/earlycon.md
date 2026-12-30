---
title: "The kernel's command-line parameters: earlycon="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=earlycon%3D,-%5BKNL%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: earlycon=

```
earlycon=       [KNL,EARLY] Output early console device and options.

                When used with no options, the early console is
                determined by stdout-path property in device tree's
                chosen node or the ACPI SPCR table if supported by
                the platform.

        cdns,<addr>[,options]
                Start an early, polled-mode console on a Cadence
                (xuartps) serial port at the specified address. Only
                supported option is baud rate. If baud rate is not
                specified, the serial port must already be setup and
                configured.

        uart[8250],io,<addr>[,options[,uartclk]]
        uart[8250],mmio,<addr>[,options[,uartclk]]
        uart[8250],mmio32,<addr>[,options[,uartclk]]
        uart[8250],mmio32be,<addr>[,options[,uartclk]]
        uart[8250],0x<addr>[,options]
                Start an early, polled-mode console on the 8250/16550
                UART at the specified I/O port or MMIO address.
                MMIO inter-register address stride is either 8-bit
                (mmio) or 32-bit (mmio32 or mmio32be).
                If none of [io|mmio|mmio32|mmio32be], <addr> is assumed
                to be equivalent to 'mmio'. 'options' are specified
                in the same format described for "console=ttyS<n>"; if
                unspecified, the h/w is not initialized. 'uartclk' is
                the uart clock frequency; if unspecified, it is set
                to 'BASE_BAUD' * 16.

        pl011,<addr>
        pl011,mmio32,<addr>
                Start an early, polled-mode console on a pl011 serial
                port at the specified address. The pl011 serial port
                must already be setup and configured. Options are not
                yet supported.  If 'mmio32' is specified, then only
                the driver will use only 32-bit accessors to read/write
                the device registers.

        liteuart,<addr>
                Start an early console on a litex serial port at the
                specified address. The serial port must already be
                setup and configured. Options are not yet supported.

        meson,<addr>
                Start an early, polled-mode console on a meson serial
                port at the specified address. The serial port must
                already be setup and configured. Options are not yet
                supported.

        msm_serial,<addr>
                Start an early, polled-mode console on an msm serial
                port at the specified address. The serial port
                must already be setup and configured. Options are not
                yet supported.

        msm_serial_dm,<addr>
                Start an early, polled-mode console on an msm serial
                dm port at the specified address. The serial port
                must already be setup and configured. Options are not
                yet supported.

        owl,<addr>
                Start an early, polled-mode console on a serial port
                of an Actions Semi SoC, such as S500 or S900, at the
                specified address. The serial port must already be
                setup and configured. Options are not yet supported.

        rda,<addr>
                Start an early, polled-mode console on a serial port
                of an RDA Micro SoC, such as RDA8810PL, at the
                specified address. The serial port must already be
                setup and configured. Options are not yet supported.

        sbi
                Use RISC-V SBI (Supervisor Binary Interface) for early
                console.

        smh     Use ARM semihosting calls for early console.

        s3c2410,<addr>
        s3c2412,<addr>
        s3c2440,<addr>
        s3c6400,<addr>
        s5pv210,<addr>
        exynos4210,<addr>
                Use early console provided by serial driver available
                on Samsung SoCs, requires selecting proper type and
                a correct base address of the selected UART port. The
                serial port must already be setup and configured.
                Options are not yet supported.

        lantiq,<addr>
                Start an early, polled-mode console on a lantiq serial
                (lqasc) port at the specified address. The serial port
                must already be setup and configured. Options are not
                yet supported.

        lpuart,<addr>
        lpuart32,<addr>
                Use early console provided by Freescale LP UART driver
                found on Freescale Vybrid and QorIQ LS1021A processors.
                A valid base address must be provided, and the serial
                port must already be setup and configured.

        ec_imx21,<addr>
        ec_imx6q,<addr>
                Start an early, polled-mode, output-only console on the
                Freescale i.MX UART at the specified address. The UART
                must already be setup and configured.

        ar3700_uart,<addr>
                Start an early, polled-mode console on the
                Armada 3700 serial port at the specified
                address. The serial port must already be setup
                and configured. Options are not yet supported.

        qcom_geni,<addr>
                Start an early, polled-mode console on a Qualcomm
                Generic Interface (GENI) based serial port at the
                specified address. The serial port must already be
                setup and configured. Options are not yet supported.

        efifb,[options]
                Start an early, unaccelerated console on the EFI
                memory mapped framebuffer (if available). On cache
                coherent non-x86 systems that use system memory for
                the framebuffer, pass the 'ram' option so that it is
                mapped with the correct attributes.

        linflex,<addr>
                Use early console provided by Freescale LINFlexD UART
                serial driver for NXP S32V234 SoCs. A valid base
                address must be provided, and the serial port must
                already be setup and configured.
```
