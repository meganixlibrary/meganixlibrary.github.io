---
title: "The kernel's command-line parameters: trusted.dcp_skip_zk_test"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=trusted.dcp_skip_zk_test,-This"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: trusted.dcp_skip_zk_test

```
trusted.dcp_skip_zk_test
                This is intended to be used in combination with
                trusted.source=dcp and will disable the check if the
                blob key is all zeros. This is helpful for situations where
                having this key zero'ed is acceptable. E.g. in testing
                scenarios.
```
