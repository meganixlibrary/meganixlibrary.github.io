---
title: "Reporting issues: Reference section: Reporting issues to the kernel maintainers: Ensure a healthy environment"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/reporting-issues.html#ensure-a-healthy-environment"
license: "GPL-2.0-or-later OR CC-BY-4.0"
part_of: "admin-guide/reporting-issues/reference-section-reporting-issues-to-the-kernel-maintainers.md"
---

# Reporting issues: Reference section: Reporting issues to the kernel maintainers: Ensure a healthy environment

> *Make sure it's not the kernel's surroundings that are causing the issue you face.*

Problems that look a lot like a kernel issue are sometimes caused by build or runtime environment. It's hard to rule out that problem completely, but you should minimize it:

> - Use proven tools when building your kernel, as bugs in the compiler or the binutils can cause the resulting kernel to misbehave.
> - Ensure your computer components run within their design specifications; that's especially important for the main processor, the main memory, and the motherboard. Therefore, stop undervolting or overclocking when facing a potential kernel issue.
> - Try to make sure it's not faulty hardware that is causing your issue. Bad main memory for example can result in a multitude of issues that will manifest itself in problems looking like kernel issues.
> - If you're dealing with a filesystem issue, you might want to check the file system in question with `fsck`, as it might be damaged in a way that leads to unexpected kernel behavior.
> - When dealing with a regression, make sure it's not something else that changed in parallel to updating the kernel. The problem for example might be caused by other software that was updated at the same time. It can also happen that a hardware component coincidentally just broke when you rebooted into a new kernel for the first time. Updating the systems BIOS or changing something in the BIOS Setup can also lead to problems that on look a lot like a kernel regression.
