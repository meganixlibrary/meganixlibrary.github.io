---
title: "LanguageTool"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/LanguageTool"
license: "GFDL-1.3-or-later"
categories: ["Dictionaries"]
revision: 888406
updated: "2026-10-20"
---

# LanguageTool

[LanguageTool](https://github.com/languagetool-org/languagetool) is an open-source grammar checker that is marketed with a [freemium](https://en.wikipedia.org/wiki/freemium) model. The paid version offers a separate API endpoint with additional rules. This article explains how to run it locally.

## Installation

[Install](Help/Reading.md#installation-of-packages) [languagetool](https://archlinux.org/packages/?name=languagetool) and [start/enable](Help/Reading.md#control-of-systemd-units) the `languagetool.service`.

## Usage

To see if it works, run:

```
# curl -s -d "language=en-US" -d "text=This are a test. He edit the wiki yesterday." http://localhost:8081/v2/check | jq -r '.matches[] | "\(.rule.id): \(.message)"'
```

### Supported applications

- [LibreOffice#Grammar checking with LanguageTool](LibreOffice.md#grammar-checking-with-languagetool)
- [Firefox](Firefox.md) and [Thunderbird](Thunderbird.md) via the official add-ons
- [TeXstudio#Language checking](TeXstudio.md#language-checking)
- [kmail](https://archlinux.org/packages/?name=kmail) via [ktextaddons](https://archlinux.org/packages/?name=ktextaddons)

## Configuration

Use [systemctl edit](https://wiki.archlinux.org/title/Systemctl_edit) to add a configuration file to the `languagetool.service`:

`/etc/systemd/system/languagetool.service.d/override.conf`
```
[Service]
ExecStart=
ExecStart=/usr/bin/languagetool --http --port 8081 --allow-origin "*" --config /etc/languagetool/server.properties
```

### FastText

Optional, but recommended are [fasttext](https://aur.archlinux.org/packages/fasttext/) (AUR) and [fasttext-langid-models](https://aur.archlinux.org/packages/fasttext-langid-models/) (AUR) for [language detection](https://dev.languagetool.org/http-server#starting-from-command-line):

`/etc/languagetool/server.properties`
```
fasttextModel=/usr/share/fastext/lid.176.bin
fasttextBinary=/usr/bin/fasttext
```

### N-gram

The tool can use [N-gram](https://dev.languagetool.org/finding-errors-using-n-gram-data) data sets to improve the grammar detection at the expense of memory usage.

Install the languages you are interested in:

- [languagetool-ngrams-de](https://aur.archlinux.org/packages/languagetool-ngrams-de/) (AUR)
- [languagetool-ngrams-es](https://aur.archlinux.org/packages/languagetool-ngrams-es/) (AUR)
- [languagetool-ngrams-en](https://aur.archlinux.org/packages/languagetool-ngrams-en/) (AUR)
- [languagetool-ngrams-fr](https://aur.archlinux.org/packages/languagetool-ngrams-fr/) (AUR)
- [languagetool-ngrams-he](https://aur.archlinux.org/packages/languagetool-ngrams-he/) (AUR)
- [languagetool-ngrams-it](https://aur.archlinux.org/packages/languagetool-ngrams-it/) (AUR)
- [languagetool-ngrams-nl](https://aur.archlinux.org/packages/languagetool-ngrams-nl/) (AUR)
- [languagetool-ngrams-ru](https://aur.archlinux.org/packages/languagetool-ngrams-ru/) (AUR)
- [languagetool-ngrams-zh](https://aur.archlinux.org/packages/languagetool-ngrams-zh/) (AUR)

Then, edit the configuration file, adding:

`/etc/languagetool/server.properties`
```
languageModel=/usr/share/ngrams/
```

## See also

- [Languagetool Documentation](https://dev.languagetool.org/)
