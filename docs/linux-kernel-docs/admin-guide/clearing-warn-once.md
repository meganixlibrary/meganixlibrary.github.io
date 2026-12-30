---
title: "Clearing WARN_ONCE"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/clearing-warn-once.html"
license: "GPL-2.0-only"
---

# Clearing WARN_ONCE

WARN_ONCE / WARN_ON_ONCE / printk_once only emit a message once.

echo 1 > /sys/kernel/debug/clear_warn_once

clears the state and allows the warnings to print once again. This can be useful after test suite runs to reproduce problems.
