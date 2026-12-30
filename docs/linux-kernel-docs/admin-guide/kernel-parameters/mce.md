---
title: "The kernel's command-line parameters: mce="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=mce%3D,-%5BX86%2D%7B32%2C64%7D%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: mce=

```
mce=            [X86-{32,64}]

                Please see Documentation/arch/x86/x86_64/machinecheck.rst for sysfs runtime tunables.

        off
                disable machine check

        no_cmci
                disable CMCI(Corrected Machine Check Interrupt) that
                Intel processor supports.  Usually this disablement is
                not recommended, but it might be handy if your
                hardware is misbehaving.

                Note that you'll get more problems without CMCI than
                with due to the shared banks, i.e. you might get
                duplicated error logs.

        dont_log_ce
                don't make logs for corrected errors.  All events
                reported as corrected are silently cleared by OS. This
                option will be useful if you have no interest in any
                of corrected errors.

        ignore_ce
                disable features for corrected errors, e.g.
                polling timer and CMCI.  All events reported as
                corrected are not cleared by OS and remained in its
                error banks.

                Usually this disablement is not recommended, however
                if there is an agent checking/clearing corrected
                errors (e.g. BIOS or hardware monitoring
                applications), conflicting with OS's error handling,
                and you cannot deactivate the agent, then this option
                will be a help.

        no_lmce
                do not opt-in to Local MCE delivery. Use legacy method
                to broadcast MCEs.

        bootlog
                enable logging of machine checks left over from
                booting. Disabled by default on AMD Fam10h and older
                because some BIOS leave bogus ones.

                If your BIOS doesn't do that it's a good idea to
                enable though to make sure you log even machine check
                events that result in a reboot. On Intel systems it is
                enabled by default.

        nobootlog
                disable boot machine check logging.

        monarchtimeout (number)
                sets the time in us to wait for other CPUs on machine
                checks. 0 to disable.

        bios_cmci_threshold
                don't overwrite the bios-set CMCI threshold. This boot
                option prevents Linux from overwriting the CMCI
                threshold set by the bios.  Without this option, Linux
                always sets the CMCI threshold to 1. Enabling this may
                make memory predictive failure analysis less effective
                if the bios sets thresholds for memory errors since we
                will not see details for all errors.

        recovery
                force-enable recoverable machine check code paths

                Everything else is in sysfs now.
```
