---
title: "Helix"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Helix"
license: "GFDL-1.3-or-later"
categories: ["Text editors", "Console applications"]
revision: 887660
updated: "2026-10-13"
---

# Helix

**Related articles**

- [Kakoune](Kakoune.md)
- [Neovim](Neovim.md)
- [List of applications/Documents#Vi-style text editors](List_of_applications/Documents/text-editors.md#vi-style-text-editors)

[Helix](https://github.com/helix-editor/helix) is a modal text editor written in Rust and inspired by [Neovim](Neovim.md) and [Kakoune](Kakoune.md). It implements changes to the traditional Vim workflow similar to Kakoune's, like selection-based editing and multi-cursor support. Helix bundles and enables many features out of the box. It does have adding [custom language support](https://docs.helix-editor.com/languages.html) and [#Plugins](Helix.md#plugins) support.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [helix](https://archlinux.org/packages/?name=helix) package.

## Configuration

> **Note:** The launcher binary is renamed as 'helix', due to conflicts with the package [hex](https://archlinux.org/packages/?name=hex). Users wishing to use hx instead of helix need to make an [alias](Bash.md#aliases)

Helix reads an optional `~/.config/helix/config.toml` configuration file. See [this](https://docs.helix-editor.com/configuration.html) page of the official documentation for a list of available options.

## Usage

For a basic overview on how to use *helix*, follow the *helix tutorial* by running either *helix --tutor* or *:tutor*.

### Syntax highlighting

To enable [syntax highlighting](https://docs.helix-editor.com/languages.html) for many programming languages: install an [lsp](Language_Server_Protocol.md) then edit `~/.config/helix/languages.toml` to include it

### Indentation

Helix will detect the indentation used in the file, or otherwise defaults to the language indentation configured in languages.toml, with a fallback to tabs if it is not specified.

example:

```
name = "javascript"
indent = { tab-width = 4, unit = "    " }
```

### Using the mouse

*helix* has the ability to make use of the mouse already set to true by default, To disable this feature, add this line into `~/.config/helix/config.toml`:

```
mouse = false
```

## Tips and tricks

### Line numbers

By default absolute line numbers are shown, relative numbers can be enabled with `:line-number` or in the config `~/.config/helix/config.toml`.

Jumping to a specific line is possible with `:line number` or `line numbergg`.

### Language Server Protocol

Helix contains a built-in [Language Server Protocol](https://microsoft.github.io/language-server-protocol) client. To enable it, follow the [wiki](https://github.com/helix-editor/helix/wiki/Language-Server-Configurations)

See [Language Server Protocol](Language_Server_Protocol.md) for a list of Arch packages.

## Plugins

As of march 2026, the plugin system hasn't been merged into mainline, you can try this fork at [helix-steel-git](https://aur.archlinux.org/packages/helix-steel-git/) (AUR).

Adding plugins to *Helix* can increase your productivity by extending *Helix* features. Plugins can alter *Helix* UI, add new commands, enable code completion support, integrate other programs and utilities with *Helix*, add support for additional languages and more.

## See also

- [Github repository](https://github.com/helix-editor/helix)
- [Official documentation](https://docs.helix-editor.com/title-page.html)
- [Migrating from Vim](https://github.com/helix-editor/helix/wiki/Migrating-from-Vim)
