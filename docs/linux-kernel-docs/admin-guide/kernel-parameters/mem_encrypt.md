---
title: "The kernel's command-line parameters: mem_encrypt="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=mem_encrypt%3D,-%5BX86%2D64%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: mem_encrypt=

```
mem_encrypt=    [X86-64] AMD Secure Memory Encryption (SME) control
                Valid arguments: on, off
                Default: off
                mem_encrypt=on:         Activate SME
                mem_encrypt=off:        Do not activate SME

                Refer to Documentation/virt/kvm/x86/amd-memory-encryption.rst
                for details on when memory encryption can be activated.
```
