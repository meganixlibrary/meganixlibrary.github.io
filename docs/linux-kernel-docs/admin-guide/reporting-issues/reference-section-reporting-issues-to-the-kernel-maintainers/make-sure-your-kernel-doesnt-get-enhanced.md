---
title: "Reporting issues: Reference section: Reporting issues to the kernel maintainers: Make sure your kernel doesn't get enhanced"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/reporting-issues.html#make-sure-your-kernel-doesn-t-get-enhanced"
license: "GPL-2.0-or-later OR CC-BY-4.0"
part_of: "admin-guide/reporting-issues/reference-section-reporting-issues-to-the-kernel-maintainers.md"
---

# Reporting issues: Reference section: Reporting issues to the kernel maintainers: Make sure your kernel doesn't get enhanced

> *Ensure your system does not enhance its kernels by building additional kernel modules on-the-fly, which solutions like DKMS might be doing locally without your knowledge.*

The risk your issue report gets ignored or rejected dramatically increases if your kernel gets enhanced in any way. That's why you should remove or disable mechanisms like akmods and DKMS: those build add-on kernel modules automatically, for example when you install a new Linux kernel or boot it for the first time. Also remove any modules they might have installed. Then reboot before proceeding.

Note, you might not be aware that your system is using one of these solutions: they often get set up silently when you install Nvidia's proprietary graphics driver, VirtualBox, or other software that requires a some support from a module not part of the Linux kernel. That why your might need to uninstall the packages with such software to get rid of any 3rd party kernel module.
