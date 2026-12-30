---
title: "The kernel's command-line parameters: crash_kexec_post_notifiers"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=crash_kexec_post_notifiers,-Only"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: crash_kexec_post_notifiers

```
crash_kexec_post_notifiers
                Only jump to kdump kernel after running the panic
                notifiers and dumping kmsg. This option increases
                the risks of a kdump failure, since some panic
                notifiers can make the crashed kernel more unstable.
                In configurations where kdump may not be reliable,
                running the panic notifiers could allow collecting
                more data on dmesg, like stack traces from other CPUS
                or extra data dumped by panic_print. Note that some
                configurations enable this option unconditionally,
                like Hyper-V, PowerPC (fadump) and AMD SEV-SNP.
```
