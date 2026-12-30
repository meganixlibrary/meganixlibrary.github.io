---
title: "Firefox: Installation"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Firefox#Installation"
license: "GFDL-1.3-or-later"
categories: ["Web browser", "Mozilla"]
revision: 888111
updated: "2026-10-17"
part_of: "Firefox.md"
---

# Firefox: Installation

[Install](../Help/Reading.md#installation-of-packages) the [firefox](https://archlinux.org/packages/?name=firefox) package.

Alternatively, install one of the following:

- **Firefox Beta** — Cutting-edge version.
  <https://www.firefox.com/channel/desktop/#beta> || [firefox-beta-bin](https://aur.archlinux.org/packages/firefox-beta-bin/) (AUR)

- **Firefox Developer Edition** — For developers.
  <https://www.firefox.com/channel/desktop/developer/> || [firefox-developer-edition](https://archlinux.org/packages/?name=firefox-developer-edition)

- **Firefox Extended Support Release** — Long-term support version.
  <https://www.firefox.com/browsers/enterprise/> || [firefox-esr](https://aur.archlinux.org/packages/firefox-esr/) (AUR)

- **Firefox Nightly** — Nightly builds for testing [experimental features](https://developer.mozilla.org/Firefox/Experimental_features).
  <https://www.firefox.com/en-US/channel/desktop/#nightly> || [firefox-nightly](https://aur.archlinux.org/packages/firefox-nightly/) (AUR)

On top of the different Mozilla build channels, a number of forks exist with more or less special features—see [List of applications/Internet#Gecko-based](../List_of_applications/Internet/web-browsers.md#gecko-based).

A number of language packs are available for Firefox, other than the standard English. Language packs are usually named as `firefox-i18n-languagecode` (where `languagecode` can be any language code, such as **de**, **ja**, **fr**, etc.). For a list of available language packs, see [firefox-i18n](https://archlinux.org/packages/extra/any/firefox-i18n/) for [firefox](https://archlinux.org/packages/?name=firefox), [firefox-developer-edition-i18n](https://archlinux.org/packages/extra/any/firefox-developer-edition-i18n/) for [firefox-developer-edition](https://archlinux.org/packages/?name=firefox-developer-edition) and [firefox-nightly-](https://aur.archlinux.org/packages/?K=firefox-nightly-) for [firefox-nightly](https://aur.archlinux.org/packages/firefox-nightly/) (AUR).

> **Note:** Language packs are disabled on *-nightly* and *-developer-edition* packages due to frequent string changes that may cause crashes. To force a change to the UI language, you may need to set `intl.locale.requested` in `about:config` [\[1\]](https://www.reddit.com/r/firefox/comments/lx3dp9/how_to_change_interface_language/gpovlsp/?context=8&depth=9). To display language settings in the setting page, set `intl.multilingual.enabled` to `true` in `about:config`.
