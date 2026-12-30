---
title: "Firefox: Add-ons"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Firefox#Add-ons"
license: "GFDL-1.3-or-later"
categories: ["Web browser", "Mozilla"]
revision: 888111
updated: "2026-10-17"
part_of: "Firefox.md"
---

# Firefox: Add-ons

Firefox is well known for its large library of add-ons which can be used to add new features or modify the behavior of existing features. Firefox's "Add-ons Manager" is used to manage installed add-ons or find new ones.

For instructions on how to install add-ons and a list of add-ons, see [Browser extensions](../Browser_extensions.md).

## Adding search engines

Search engines may be added to Firefox by creating bookmarks:

- Press the star on the address bar or `Ctrl+d`.
- Right click on the bookmark you have created, then press *Edit Bookmark...*
- Complete the *URL* field with search URLs. Complete the place of the query with `%s`. Complete the *Keyword* field with user-defined characters. Like this:

```
URL:
https://duckduckgo.com/html/?q=%s
Keyword:
d
```

> **Note:** Older versions use "Location" instead of "URL".

Searches are performed by pre-pending the search term with the keyword of the specified search engine: `d archwiki` will query DuckDuckGo using the search term `archwiki`

Search engines may also be added to Firefox through add-on extensions; see [this page](https://addons.mozilla.org/firefox/search-tools/) for a list of available search tools and engines.

A very extensive list of search engines can be found at the [Mycroft Project](https://mycroftproject.com/).

### firefox-extension-arch-search

[Install](../Help/Reading.md#installation-of-packages) the [firefox-extension-arch-search](https://aur.archlinux.org/packages/firefox-extension-arch-search/) (AUR) package to add Arch-specific searches (AUR, wiki, forum, packages, etc) to the Firefox search toolbar.
