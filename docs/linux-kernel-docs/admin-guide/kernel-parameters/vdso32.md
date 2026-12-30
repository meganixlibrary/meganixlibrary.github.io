---
title: "The kernel's command-line parameters: vdso32="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=vdso32%3D,-%5BX86%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: vdso32=

```
vdso32=         [X86] Control the 32-bit vDSO
                vdso32=1: enable 32-bit VDSO
                vdso32=0 or vdso32=2: disable 32-bit VDSO

                See the help text for CONFIG_COMPAT_VDSO for more
                details.  If CONFIG_COMPAT_VDSO is set, the default is
                vdso32=0; otherwise, the default is vdso32=1.

                For compatibility with older kernels, vdso32=2 is an
                alias for vdso32=0.

                Try vdso32=0 if you encounter an error that says:
                dl_main: Assertion `(void *) ph->p_vaddr == _rtld_local._dl_sysinfo_dso' failed!
```
