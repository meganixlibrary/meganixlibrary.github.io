---
title: "The kernel's command-line parameters: fw_devlink.sync_state"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=fw_devlink.sync_state,-%3D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: fw_devlink.sync_state

```
fw_devlink.sync_state =
                [KNL,EARLY] When all devices that could probe have finished
                probing, this parameter controls what to do with
                devices that haven't yet received their sync_state()
                calls.
                Format: { strict | timeout }
                strict -- Default. Continue waiting on consumers to
                        probe successfully.
                timeout -- Give up waiting on consumers and call
                        sync_state() on any devices that haven't yet
                        received their sync_state() calls after
                        deferred_probe_timeout has expired or by
                        late_initcall() if !CONFIG_MODULES.
```
