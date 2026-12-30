---
title: "Reporting issues: Reference section: Reporting issues to the kernel maintainers: Search for existing reports, second run"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/reporting-issues.html#search-for-existing-reports-second-run"
license: "GPL-2.0-or-later OR CC-BY-4.0"
part_of: "admin-guide/reporting-issues/reference-section-reporting-issues-to-the-kernel-maintainers.md"
---

# Reporting issues: Reference section: Reporting issues to the kernel maintainers: Search for existing reports, second run

> *Search the archives of the bug tracker or mailing list in question thoroughly for reports that might match your issue. If you find anything, join the discussion instead of sending a new report.*

As mentioned earlier already: reporting an issue that someone else already brought forward is often a waste of time for everyone involved, especially you as the reporter. That's why you should search for existing report again, now that you know where they need to be reported to. If it's mailing list, you will often find its archives on [lore.kernel.org](https://lore.kernel.org/).

But some list are hosted in different places. That for example is the case for the ath10k WiFi driver used as example in the previous step. But you'll often find the archives for these lists easily on the net. Searching for 'archive <ath10k@lists.infradead.org>' for example will lead you to the [Info page for the ath10k mailing list](https://lists.infradead.org/mailman/listinfo/ath10k), which at the top links to its [list archives](https://lists.infradead.org/pipermail/ath10k/). Sadly this and quite a few other lists miss a way to search the archives. In those cases use a regular internet search engine and add something like 'site:lists.infradead.org/pipermail/ath10k/' to your search terms, which limits the results to the archives at that URL.

It's also wise to check the internet, LKML and maybe bugzilla.kernel.org again at this point. If your report needs to be filed in a bug tracker, you may want to check the mailing list archives for the subsystem as well, as someone might have reported it only there.

For details how to search and what to do if you find matching reports see "Search for existing reports, first run" above.

Do not hurry with this step of the reporting process: spending 30 to 60 minutes or even more time can save you and others quite a lot of time and trouble.
