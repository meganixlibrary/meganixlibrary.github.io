---
title: "TeXstudio"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/TeXstudio"
license: "GFDL-1.3-or-later"
categories: ["TeX"]
revision: 873892
updated: "2026-05-14"
---

# TeXstudio

[TeXstudio](https://texstudio.org) is a free [LaTeX](TeX_Live.md) [editor](List_of_applications/Documents/markup-languages.md#tex-editors). It offers multiple features to easily input special characters, edit tables, preview math mode snippets and language checking.

## Installation

If not already installed, install [TeX Live](TeX_Live.md) or similar. This is required for the compiling features to work.

[Install](Help/Reading.md#installation-of-packages) the [texstudio](https://archlinux.org/packages/?name=texstudio) package.

### Language checking

If you want to enable the language checking functions, install [hunspell](https://archlinux.org/packages/?name=hunspell) and at least [one of the corresponding dictionaries](https://archlinux.org/packages/?q=hunspell-). The selection of languages available in TeXstudio will match the hunspell dictionaries installed. If no dictionaries are installed, it is impossible to select a language in the application.

You can also install [languagetool](https://archlinux.org/packages/?name=languagetool) for a more advanced language check, or connect to a remote [LanguageTool](https://languagetool.org) server. In any case, you need to install the hunspell dictionary for your desired language, otherwise TeXstudio will not let you select it, even if your LanguageTool installation or server supports it.

## Troubleshooting

### Viewer does not work

Make sure that the output document type matches the viewer type under *Options > Configure TeXStudio > Build*.
