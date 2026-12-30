---
title: "Reporting issues: Reference section: Reporting issues to the kernel maintainers: Reference for \"Reporting issues only occurring in older kernel version lines\""
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/reporting-issues.html#reference-for-reporting-issues-only-occurring-in-older-kernel-version-lines"
license: "GPL-2.0-or-later OR CC-BY-4.0"
part_of: "admin-guide/reporting-issues/reference-section-reporting-issues-to-the-kernel-maintainers.md"
---

# Reporting issues: Reference section: Reporting issues to the kernel maintainers: Reference for "Reporting issues only occurring in older kernel version lines"

This section provides details for the steps you need to take if you could not reproduce your issue with a mainline kernel, but want to see it fixed in older version lines (aka stable and longterm kernels).

## Some fixes are too complex

> *Prepare yourself for the possibility that going through the next few steps might not get the issue solved in older releases: the fix might be too big or risky to get backported there.*

Even small and seemingly obvious code-changes sometimes introduce new and totally unexpected problems. The maintainers of the stable and longterm kernels are very aware of that and thus only apply changes to these kernels that are within rules outlined in [Documentation/process/stable-kernel-rules.rst](https://www.kernel.org/doc/html/v6.18/process/stable-kernel-rules.html).

Complex or risky changes for example do not qualify and thus only get applied to mainline. Other fixes are easy to get backported to the newest stable and longterm kernels, but too risky to integrate into older ones. So be aware the fix you are hoping for might be one of those that won't be backported to the version line your care about. In that case you'll have no other choice then to live with the issue or switch to a newer Linux version, unless you want to patch the fix into your kernels yourself.

## Common preparations

> *Perform the first three steps in the section "Reporting issues only occurring in older kernel version lines" above.*

You need to carry out a few steps already described in another section of this guide. Those steps will let you:

> - Check if the kernel developers still maintain the Linux kernel version line you care about.
> - Search the Linux stable mailing list for exiting reports.
> - Check with the latest release.

## Check code history and search for existing discussions

> *Search the Linux kernel version control system for the change that fixed the issue in mainline, as its commit message might tell you if the fix is scheduled for backporting already. If you don't find anything that way, search the appropriate mailing lists for posts that discuss such an issue or peer-review possible fixes; then check the discussions if the fix was deemed unsuitable for backporting. If backporting was not considered at all, join the newest discussion, asking if it's in the cards.*

In a lot of cases the issue you deal with will have happened with mainline, but got fixed there. The commit that fixed it would need to get backported as well to get the issue solved. That's why you want to search for it or any discussions abound it.

> - First try to find the fix in the Git repository that holds the Linux kernel sources. You can do this with the web interfaces [on kernel.org](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/) or its mirror [on GitHub](https://github.com/torvalds/linux); if you have a local clone you alternatively can search on the command line with `git log --grep=<pattern>`.
>
>   If you find the fix, look if the commit message near the end contains a 'stable tag' that looks like this:
>
>   > Cc: \<stable@vger.kernel.org> # 5.4+
>
>   If that's case the developer marked the fix safe for backporting to version line 5.4 and later. Most of the time it's getting applied there within two weeks, but sometimes it takes a bit longer.
>
> - If the commit doesn't tell you anything or if you can't find the fix, look again for discussions about the issue. Search the net with your favorite internet search engine as well as the archives for the [Linux kernel developers mailing list](https://lore.kernel.org/lkml/). Also read the section Locate kernel area that causes the issue above and follow the instructions to find the subsystem in question: its bug tracker or mailing list archive might have the answer you are looking for.
>
> - If you see a proposed fix, search for it in the version control system as outlined above, as the commit might tell you if a backport can be expected.
>
>   - Check the discussions for any indicators the fix might be too risky to get backported to the version line you care about. If that's the case you have to live with the issue or switch to the kernel version line where the fix got applied.
>   - If the fix doesn't contain a stable tag and backporting was not discussed, join the discussion: mention the version where you face the issue and that you would like to see it fixed, if suitable.

## Ask for advice

> *One of the former steps should lead to a solution. If that doesn't work out, ask the maintainers for the subsystem that seems to be causing the issue for advice; CC the mailing list for the particular subsystem as well as the stable mailing list.*

If the previous three steps didn't get you closer to a solution there is only one option left: ask for advice. Do that in a mail you sent to the maintainers for the subsystem where the issue seems to have its roots; CC the mailing list for the subsystem as well as the stable mailing list (<stable@vger.kernel.org>).
