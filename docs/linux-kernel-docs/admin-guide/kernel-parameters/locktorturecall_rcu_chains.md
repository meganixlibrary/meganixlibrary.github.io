---
title: "The kernel's command-line parameters: locktorture.call_rcu_chains="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=locktorture.call_rcu_chains%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: locktorture.call_rcu_chains=

```
locktorture.call_rcu_chains= [KNL]
                Specify the number of self-propagating call_rcu()
                chains to set up.  These are used to ensure that
                there is a high probability of an RCU grace period
                in progress at any given time.  Defaults to 0,
                which disables these call_rcu() chains.
```
