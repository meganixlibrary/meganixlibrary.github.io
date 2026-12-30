---
title: "The kernel's command-line parameters: intel_pstate="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=intel_pstate%3D,-%5BX86%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: intel_pstate=

```
intel_pstate=   [X86,EARLY]
                disable
                  Do not enable intel_pstate as the default
                  scaling driver for the supported processors
                active
                  Use intel_pstate driver to bypass the scaling
                  governors layer of cpufreq and provides it own
                  algorithms for p-state selection. There are two
                  P-state selection algorithms provided by
                  intel_pstate in the active mode: powersave and
                  performance.  The way they both operate depends
                  on whether or not the hardware managed P-states
                  (HWP) feature has been enabled in the processor
                  and possibly on the processor model.
                passive
                  Use intel_pstate as a scaling driver, but configure it
                  to work with generic cpufreq governors (instead of
                  enabling its internal governor).  This mode cannot be
                  used along with the hardware-managed P-states (HWP)
                  feature.
                force
                  Enable intel_pstate on systems that prohibit it by default
                  in favor of acpi-cpufreq. Forcing the intel_pstate driver
                  instead of acpi-cpufreq may disable platform features, such
                  as thermal controls and power capping, that rely on ACPI
                  P-States information being indicated to OSPM and therefore
                  should be used with caution. This option does not work with
                  processors that aren't supported by the intel_pstate driver
                  or on platforms that use pcc-cpufreq instead of acpi-cpufreq.
                no_hwp
                  Do not enable hardware P state control (HWP)
                  if available.
                hwp_only
                  Only load intel_pstate on systems which support
                  hardware P state control (HWP) if available.
                support_acpi_ppc
                  Enforce ACPI _PPC performance limits. If the Fixed ACPI
                  Description Table, specifies preferred power management
                  profile as "Enterprise Server" or "Performance Server",
                  then this feature is turned on by default.
                per_cpu_perf_limits
                  Allow per-logical-CPU P-State performance control limits using
                  cpufreq sysfs interface
                no_cas
                  Do not enable capacity-aware scheduling (CAS) on
                  hybrid systems
```
