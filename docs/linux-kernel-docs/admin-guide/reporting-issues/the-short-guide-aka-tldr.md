---
title: "Reporting issues: The short guide (aka TL;DR)"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/reporting-issues.html#the-short-guide-aka-tl-dr"
license: "GPL-2.0-or-later OR CC-BY-4.0"
part_of: "admin-guide/reporting-issues.md"
---

# Reporting issues: The short guide (aka TL;DR)

Are you facing a regression with vanilla kernels from the same stable or longterm series? One still supported? Then search the [LKML](https://lore.kernel.org/lkml/) and the [Linux stable mailing list](https://lore.kernel.org/stable/) archives for matching reports to join. If you don't find any, install [the latest release from that series](https://kernel.org/). If it still shows the issue, report it to the stable mailing list (<stable@vger.kernel.org>) and CC the regressions list (<regressions@lists.linux.dev>); ideally also CC the maintainer and the mailing list for the subsystem in question.

In all other cases try your best guess which kernel part might be causing the issue. Check the MAINTAINERS file for how its developers expect to be told about problems, which most of the time will be by email with a mailing list in CC. Check the destination's archives for matching reports; search the [LKML](https://lore.kernel.org/lkml/) and the web, too. If you don't find any to join, install [the latest mainline kernel](https://kernel.org/). If the issue is present there, send a report.

The issue was fixed there, but you would like to see it resolved in a still supported stable or longterm series as well? Then install its latest release. If it shows the problem, search for the change that fixed it in mainline and check if backporting is in the works or was discarded; if it's neither, ask those who handled the change for it.

**General remarks**: When installing and testing a kernel as outlined above, ensure it's vanilla (IOW: not patched and not using add-on modules). Also make sure it's built and running in a healthy environment and not already tainted before the issue occurs.

If you are facing multiple issues with the Linux kernel at once, report each separately. While writing your report, include all information relevant to the issue, like the kernel and the distro used. In case of a regression, CC the regressions mailing list (<regressions@lists.linux.dev>) to your report. Also try to pinpoint the culprit with a bisection; if you succeed, include its commit-id and CC everyone in the sign-off-by chain.

Once the report is out, answer any questions that come up and help where you can. That includes keeping the ball rolling by occasionally retesting with newer releases and sending a status update afterwards.
