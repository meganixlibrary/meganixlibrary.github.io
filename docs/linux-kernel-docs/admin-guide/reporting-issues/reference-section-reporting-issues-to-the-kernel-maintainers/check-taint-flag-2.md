---
title: "Reporting issues: Reference section: Reporting issues to the kernel maintainers: Check 'taint' flag"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/reporting-issues.html#id4"
license: "GPL-2.0-or-later OR CC-BY-4.0"
part_of: "admin-guide/reporting-issues/reference-section-reporting-issues-to-the-kernel-maintainers.md"
---

# Reporting issues: Reference section: Reporting issues to the kernel maintainers: Check 'taint' flag

> *Ensure the kernel you just installed does not 'taint' itself when running.*

As outlined above in more detail already: the kernel sets a 'taint' flag when something happens that can lead to follow-up errors that look totally unrelated. That's why you need to check if the kernel you just installed does not set this flag. And if it does, you in almost all the cases needs to eliminate the reason for it before you reporting issues that occur with it. See the section above for details how to do that.
