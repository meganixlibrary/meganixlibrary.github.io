---
title: "lf"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Lf"
license: "GFDL-1.3-or-later"
categories: ["File managers", "Console applications"]
revision: 847881
updated: "2025-10-02"
---

# lf

**Related articles**

- [File manager functionality](File_manager_functionality.md)
- [Midnight Commander](Midnight_Commander.md)
- [nnn](Nnn.md)
- [ranger](Ranger.md)
- [Vifm](Vifm.md)

[lf](https://github.com/gokcehan/lf?tab=readme-ov-file#lf) (as in "list files") is a [terminal file manager](https://github.com/gokcehan/lf/wiki/FAQ#why-should-i-use-a-terminal-file-manager) written in [Go](Go.md) with a [heavy inspiration](https://github.com/gokcehan/lf/wiki/FAQ#how-is-lf-different-than-ranger) from *ranger*.

Outstanding [features](https://github.com/gokcehan/lf?tab=readme-ov-file#features) are server/client architecture (so you can cut in one terminal window and paste in another) and high customization.

Unlike *ranger*, some features like tabs or windows are [intentionally](https://github.com/gokcehan/lf?tab=readme-ov-file#non-features) not included and instead left to be handled by [window managers](Window_manager.md) or [terminal multiplexers](Category/Terminal_multiplexers.md).

## Installation

[Install](Help/Reading.md#installation-of-packages) the [lf](https://archlinux.org/packages/?name=lf) package.

## Configuration

Copy the default configuration at `/usr/share/doc/lf/lfrc.example` to `~/.config/lf/lfrc` to use as a template for further customization. Some common features are already included as comments in the configuration example.

For more extensive configurations see the [lf(1)](https://man.archlinux.org/man/lf.1), also see the project [wiki](https://github.com/gokcehan/lf/wiki/).

## Usage

The default keybindings are similar to those of [vim](Vim.md) with some difference from *ranger'*s default, see [lf(1) § QUICK REFERENCE](https://man.archlinux.org/man/lf.1#QUICK_REFERENCE).

Also see the [screencast](https://github.com/gokcehan/lf/wiki/Tutorial#basics).

## Tips and tricks

### Transition from ranger to lf

For users who are already used to *ranger* as a file manager, moving to *lf* means less default features and a slightly different behavior.

The *lf* project wiki includes a step by step [guide](https://github.com/gokcehan/lf/wiki/Ranger) on how to configure *lf* to add features and defaults from *ranger*.

### Using rifle file opener

*lf* can use the file opener *rifle* which is included in the [ranger](https://archlinux.org/packages/?name=ranger) package.

Set an environment variable to automatically use *rifle* to open files in the related applications:

```
export OPENER='rifle'
```

For editing file, you can also set your default editor:

```
export EDITOR='vim'
```

### Previewing files

To automatically preview contents from currently selected files, set a custom previewer script in `~/.config/lf/lfrc`. It is possible to [add a wrapper](https://github.com/gokcehan/lf/wiki/Ranger#scope) for the `scope.sh` script from ranger which serves as a good template for customization. There are many other [previewers](https://github.com/gokcehan/lf/wiki/Previews) that can be used with *lf*.

### Sandboxing previews

While the default lf configuration only previews text files, using more complex preview parsers is somewhat dangerous. In case there is a vulnerability in a preview parser like pdftotext, it is possible to use this simple script to sandbox the previewer using [bubblewrap](https://archlinux.org/packages/?name=bubblewrap) :

`~/.config/lf/previewSandbox.sh`
```
#!/bin/bash
set -euo pipefail
(
    exec bwrap \
     --ro-bind /usr/bin /usr/bin \
     --ro-bind /usr/share/ /usr/share/ \
     --ro-bind /usr/lib /usr/lib \
     --ro-bind /usr/lib64 /usr/lib64 \
     --symlink /usr/bin /bin \
     --symlink /usr/bin /sbin \
     --symlink /usr/lib /lib \
     --symlink /usr/lib64 /lib64 \
     --proc /proc \
     --dev /dev \
     --ro-bind /etc /etc \
     --ro-bind ~/.config ~/.config \
     --ro-bind ~/.cache ~/.cache \
     --ro-bind "$PWD" "$PWD" \
     --unshare-all \
     --new-session \
     bash ~/.config/lf/preview.sh "$@"
)
```

Set your previewer to the sandbox script and have your real preview script at `~/.config/lf/preview.sh`:

```
set previewer ~/.config/lf/previewSandbox.sh
```
