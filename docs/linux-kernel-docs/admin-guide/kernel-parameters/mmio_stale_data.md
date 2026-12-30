---
title: "The kernel's command-line parameters: mmio_stale_data="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=mmio_stale_data%3D,-%5BX86%2CINTEL%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: mmio_stale_data=

```
mmio_stale_data=
                [X86,INTEL,EARLY] Control mitigation for the Processor
                MMIO Stale Data vulnerabilities.

                Processor MMIO Stale Data is a class of
                vulnerabilities that may expose data after an MMIO
                operation. Exposed data could originate or end in
                the same CPU buffers as affected by MDS and TAA.
                Therefore, similar to MDS and TAA, the mitigation
                is to clear the affected CPU buffers.

                This parameter controls the mitigation. The
                options are:

                full       - Enable mitigation on vulnerable CPUs

                full,nosmt - Enable mitigation and disable SMT on
                             vulnerable CPUs.

                off        - Unconditionally disable mitigation

                On MDS or TAA affected machines,
                mmio_stale_data=off can be prevented by an active
                MDS or TAA mitigation as these vulnerabilities are
                mitigated with the same mechanism so in order to
                disable this mitigation, you need to specify
                mds=off and tsx_async_abort=off too.

                Not specifying this option is equivalent to
                mmio_stale_data=full.

                For details see:
                Documentation/admin-guide/hw-vuln/processor_mmio_stale_data.rst
```
