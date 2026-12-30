---
title: "The kernel's command-line parameters: acpica_no_return_repair"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=acpica_no_return_repair,-%5BHW%2C"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: acpica_no_return_repair

```
acpica_no_return_repair [HW, ACPI]
                Disable AML predefined validation mechanism
                This mechanism can repair the evaluation result to make
                the return objects more ACPI specification compliant.
                This option is useful for developers to identify the
                root cause of an AML interpreter issue when the issue
                has something to do with the repair mechanism.
```
