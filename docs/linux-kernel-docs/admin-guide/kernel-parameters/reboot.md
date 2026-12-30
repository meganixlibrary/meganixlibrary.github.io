---
title: "The kernel's command-line parameters: reboot="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=reboot%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: reboot=

```
reboot=         [KNL]
                Format (x86 or x86_64):
                        [w[arm] | c[old] | h[ard] | s[oft] | g[pio]] | d[efault] \
                        [[,]s[mp]#### \
                        [[,]b[ios] | a[cpi] | k[bd] | t[riple] | e[fi] | p[ci]] \
                        [[,]f[orce]
                Where reboot_mode is one of warm (soft) or cold (hard) or gpio
                                (prefix with 'panic_' to set mode for panic
                                reboot only),
                      reboot_type is one of bios, acpi, kbd, triple, efi, or pci,
                      reboot_force is either force or not specified,
                      reboot_cpu is s[mp]#### with #### being the processor
                                to be used for rebooting.

        acpi
                Use the ACPI RESET_REG in the FADT. If ACPI is not
                configured or the ACPI reset does not work, the reboot
                path attempts the reset using the keyboard controller.

        bios
                Use the CPU reboot vector for warm reset

        cold
                Set the cold reboot flag

        default
                There are some built-in platform specific "quirks"
                - you may see: "reboot: <name> series board detected.
                Selecting <type> for reboots." In the case where you
                think the quirk is in error (e.g. you have newer BIOS,
                or newer board) using this option will ignore the
                built-in quirk table, and use the generic default
                reboot actions.

        efi
                Use efi reset_system runtime service. If EFI is not
                configured or the EFI reset does not work, the reboot
                path attempts the reset using the keyboard controller.

        force
                Don't stop other CPUs on reboot. This can make reboot
                more reliable in some cases.

        kbd
                Use the keyboard controller. cold reset (default)

        pci
                Use a write to the PCI config space register 0xcf9 to
                trigger reboot.

        triple
                Force a triple fault (init)

        warm
                Don't set the cold reboot flag

                Using warm reset will be much faster especially on big
                memory systems because the BIOS will not go through
                the memory check.  Disadvantage is that not all
                hardware will be completely reinitialized on reboot so
                there may be boot problems on some systems.
```
