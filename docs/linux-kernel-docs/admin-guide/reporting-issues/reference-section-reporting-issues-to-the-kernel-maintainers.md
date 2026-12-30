---
title: "Reporting issues: Reference section: Reporting issues to the kernel maintainers"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/reporting-issues.html#reference-section-reporting-issues-to-the-kernel-maintainers"
license: "GPL-2.0-or-later OR CC-BY-4.0"
part_of: "admin-guide/reporting-issues.md"
---

# Reporting issues: Reference section: Reporting issues to the kernel maintainers

The detailed guides above outline all the major steps in brief fashion, which should be enough for most people. But sometimes there are situations where even experienced users might wonder how to actually do one of those steps. That's what this section is for, as it will provide a lot more details on each of the above steps. Consider this as reference documentation: it's possible to read it from top to bottom. But it's mainly meant to skim over and a place to look up details how to actually perform those steps.

A few words of general advice before digging into the details:

> - The Linux kernel developers are well aware this process is complicated and demands more than other FLOSS projects. We'd love to make it simpler. But that would require work in various places as well as some infrastructure, which would need constant maintenance; nobody has stepped up to do that work, so that's just how things are for now.
> - A warranty or support contract with some vendor doesn't entitle you to request fixes from developers in the upstream Linux kernel community: such contracts are completely outside the scope of the Linux kernel, its development community, and this document. That's why you can't demand anything such a contract guarantees in this context, not even if the developer handling the issue works for the vendor in question. If you want to claim your rights, use the vendor's support channel instead. When doing so, you might want to mention you'd like to see the issue fixed in the upstream Linux kernel; motivate them by saying it's the only way to ensure the fix in the end will get incorporated in all Linux distributions.
> - If you never reported an issue to a FLOSS project before you should consider reading [How to Report Bugs Effectively](https://www.chiark.greenend.org.uk/~sgtatham/bugs.html), [How To Ask Questions The Smart Way](http://www.catb.org/esr/faqs/smart-questions.html), and [How to ask good questions](https://jvns.ca/blog/good-questions/).

With that off the table, find below the details on how to properly report issues to the Linux kernel developers.

## Parts of this page

- [Make sure you're using the upstream Linux kernel](reference-section-reporting-issues-to-the-kernel-maintainers/make-sure-youre-using-the-upstream-linux-kernel.md)
- [Search for existing reports, first run](reference-section-reporting-issues-to-the-kernel-maintainers/search-for-existing-reports-first-run.md)
- [Issue of high priority?](reference-section-reporting-issues-to-the-kernel-maintainers/issue-of-high-priority.md)
- [Ensure a healthy environment](reference-section-reporting-issues-to-the-kernel-maintainers/ensure-a-healthy-environment.md)
- [Prepare for emergencies](reference-section-reporting-issues-to-the-kernel-maintainers/prepare-for-emergencies.md)
- [Make sure your kernel doesn't get enhanced](reference-section-reporting-issues-to-the-kernel-maintainers/make-sure-your-kernel-doesnt-get-enhanced.md)
- [Check 'taint' flag](reference-section-reporting-issues-to-the-kernel-maintainers/check-taint-flag.md)
- [Document how to reproduce issue](reference-section-reporting-issues-to-the-kernel-maintainers/document-how-to-reproduce-issue.md)
- [Regression in stable or longterm kernel?](reference-section-reporting-issues-to-the-kernel-maintainers/regression-in-stable-or-longterm-kernel.md)
- [Check where you need to report your issue](reference-section-reporting-issues-to-the-kernel-maintainers/check-where-you-need-to-report-your-issue.md)
- [Search for existing reports, second run](reference-section-reporting-issues-to-the-kernel-maintainers/search-for-existing-reports-second-run.md)
- [Install a fresh kernel for testing](reference-section-reporting-issues-to-the-kernel-maintainers/install-a-fresh-kernel-for-testing.md)
- [Check 'taint' flag](reference-section-reporting-issues-to-the-kernel-maintainers/check-taint-flag-2.md)
- [Reproduce issue with the fresh kernel](reference-section-reporting-issues-to-the-kernel-maintainers/reproduce-issue-with-the-fresh-kernel.md)
- [Optimize description to reproduce issue](reference-section-reporting-issues-to-the-kernel-maintainers/optimize-description-to-reproduce-issue.md)
- [Decode failure messages](reference-section-reporting-issues-to-the-kernel-maintainers/decode-failure-messages.md)
- [Special care for regressions](reference-section-reporting-issues-to-the-kernel-maintainers/special-care-for-regressions.md)
- [Write and send the report](reference-section-reporting-issues-to-the-kernel-maintainers/write-and-send-the-report.md)
- [Duties after the report went out](reference-section-reporting-issues-to-the-kernel-maintainers/duties-after-the-report-went-out.md)
- [Reference for "Reporting regressions within a stable and longterm kernel line"](reference-section-reporting-issues-to-the-kernel-maintainers/reference-for-reporting-regressions-within-a-stable-and-longterm-kernel-line.md)
- [Reference for "Reporting issues only occurring in older kernel version lines"](reference-section-reporting-issues-to-the-kernel-maintainers/reference-for-reporting-issues-only-occurring-in-older-kernel-version-lines.md)
