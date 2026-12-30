---
title: "Xournal++"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Xournal%2B%2B"
license: "GFDL-1.3-or-later"
categories: ["Note-taking software"]
revision: 819432
updated: "2024-10-22"
---

# Xournal++

[Xournal++](https://github.com/xournalpp/xournalpp) is an open source handwriting app written in C++ supporting annotation of PDF files, it is a rewrite of Xournal to be more efficient and to enhance the functionality, while remaining backwards compatible with Xournal and is able to read and edit Xournal files (*.xoj*).

## Installation

Xournal++ is provided by multiple packages, [install](Help/Reading.md#installation-of-packages) either:

- [xournalpp](https://archlinux.org/packages/?name=xournalpp) - Latest stable release.
- [xournalpp-git](https://aur.archlinux.org/packages/xournalpp-git/) (AUR) - Latest git commit, built from source.

## Troubleshooting

### Why has the PDF background disappeared after moving files?

Xournal++ currently does not support including the PDF within files, thus both the PDF and *.xopp* file must be kept together otherwise the PDF background will disappear. This is currently being worked on, find the issue on [Github](https://github.com/xournalpp/xournalpp/issues/937).

### Can Xournal read Xournal++ files (.xopp)?

Theoretically yes, according to the developers the file format is the same however *.xopp* store new features which are not included on Xournal, thus as long as only features supported in both Xournal and Xournal++ the file should be interchangeable between applications.

However, Xournal++ can export *.xopp* files as *.xoj* files to convert from Xournal++ to Xournal.

### Recorder could not be started

Check if the device set in Xournal++ preferences is an actual microphone.[\[1\]](https://github.com/xournalpp/xournalpp/issues/1826#issuecomment-608748390)
