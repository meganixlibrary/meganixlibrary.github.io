---
title: "Ghostty"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Ghostty"
license: "GFDL-1.3-or-later"
categories: ["Terminal emulators"]
revision: 871694
updated: "2026-04-19"
---

# Ghostty

> **This article is being considered for redirection to [List of applications/Utilities#Terminal](List_of_applications/Utilities/terminal.md).** **Notes:** Duplicates [ghostty(5)](https://man.archlinux.org/man/ghostty.5). (Discuss in [Talk:Ghostty](https://wiki.archlinux.org/title/Talk:Ghostty))

**Related articles**

- [List_of_applications/Utilities#Terminal](List_of_applications/Utilities/terminal.md)

[Project's Website](https://ghostty.org): Ghostty is a fast, feature-rich, and cross-platform [terminal emulator](List_of_applications/Utilities/terminal.md#terminal-emulators) that uses platform-native UI and GPU acceleration.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [ghostty](https://archlinux.org/packages/?name=ghostty) package.

## Configuration

> **Note:** See [ghostty(5)](https://man.archlinux.org/man/ghostty.5) or [Ghostty official documentation](https://ghostty.org/docs/config) for a more in-depth look.

The configuration file, `config`, is loaded from these locations in the following order. Configuration is optional and if no configuration file is found, Ghostty will use its defaults.

1. `$XDG_CONFIG_HOME/ghostty/config`
2. `$HOME/.config/ghostty/config` if XDG_CONFIG_HOME is not defined

The full default configuration, `ghostty +show-config --default --docs`. Best viewed with the `less` command.

```
$ ghostty +show-config --default --docs | less
```

### Basic syntax

```
# The syntax is "key = value". The whitespace around the
# equals does not matter.
background = 282c34
background=282c34
background =282c34
background= 282c34

# Comments start with a `#`

# Empty values reset the configuration to the default value
font-family =
```

### Font

```
font-size = 15

font-family = "Monospace"
font-family-bold = "Monospace"
```
