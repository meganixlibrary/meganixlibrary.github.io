---
title: "Neovim"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Neovim"
license: "GFDL-1.3-or-later"
categories: ["Text editors", "Console applications"]
revision: 883762
updated: "2026-08-22"
---

# Neovim

**Related articles**

- [List of applications/Documents#Vi-style text editors](List_of_applications/Documents/text-editors.md#vi-style-text-editors)

[Neovim](https://neovim.io/) is a fork of [Vim](Vim.md) aiming to improve the codebase, allowing for easier implementation of APIs, improved user experience and plugin implementation. Neovim inspired editors like [Helix](Helix.md).

## Installation

[Install](Help/Reading.md#installation-of-packages) the [neovim](https://archlinux.org/packages/?name=neovim) package, or [neovim-git](https://aur.archlinux.org/packages/neovim-git/) (AUR) for the latest development version, which strongly encourages the use of [Lua](Lua.md) as its main configuration language. To make the system clipboard work with Neovim, you may need to install [xclip](https://archlinux.org/packages/?name=xclip) (X11) or [wl-clipboard](https://archlinux.org/packages/?name=wl-clipboard) (Wayland).

> **Note:** With neovim, some of its features are delegated to external "providers". For Python providers, use [python-pynvim](https://archlinux.org/packages/?name=python-pynvim). For clipboard providers, see [provider-clipboard](https://neovim.io/doc/user/provider.html#provider-clipboard) or the `:help provider-clipboard` command.

It is also possible to install one of [many GUIs and other related projects](https://github.com/neovim/neovim/wiki/Related-projects):

- **FVim** — A cross platform Neovim front-end UI, built with F# + Avalonia.
  <https://github.com/yatli/fvim> || [fvim](https://aur.archlinux.org/packages/fvim/) (AUR)

- **Neoray** — A Go GUI using GLFW and OpenGL bindings.
  <https://github.com/hismailbulut/neoray> || [neoray-git](https://aur.archlinux.org/packages/neoray-git/) (AUR)

- **Neovide** — A simple Rust GUI for Neovim.
  <https://github.com/neovide/neovide> || [neovide](https://archlinux.org/packages/?name=neovide)

- **neovim-gtk** — A GTK UI for Neovim written in Rust using gtk-rs bindings.
  <https://github.com/Lyude/neovim-gtk> || [neovim-gtk](https://aur.archlinux.org/packages/neovim-gtk/) (AUR)

- **Neovim Qt** — A lightweight cross-platform Neovim GUI written in C++ with Qt.
  <https://github.com/equalsraf/neovim-qt> || [neovim-qt](https://archlinux.org/packages/?name=neovim-qt)

- **Uivonim** — An [inactive](https://aur.archlinux.org/packages/uivonim-git#comment-888471) fork of Veonim, "a simple modal IDE built on Neovim and VSCode extensions" written in Electron with WebGL GPU rendering and multithreading.
  <https://github.com/smolck/uivonim> || [uivonim-git](https://aur.archlinux.org/packages/uivonim-git/) (AUR)

## Configuration

Nvim stores configuration, data, and logs in [standard locations](https://neovim.io/doc/user/starting/#standard-path) conforming with the [XDG Base Directory](XDG_Base_Directory.md) specification. Plugins are encouraged but not required to follow this convention.

Nvim's user-level configuration file is named `init.lua` or `init.vim`. Only one can be used and must be located in the `$XDG_CONFIG_HOME/nvim/` directory. See the [Lua guide](https://neovim.io/doc/user/lua-guide/#lua-guide) for an introduction to the use of Lua in Nvim. When the system-wide configuration file does not exist, Nvim checks for `/usr/share/nvim/sysinit.vim`, which is not intended to be edited by users.[\[1\]](https://github.com/neovim/neovim/blob/master/runtime/doc/starting.txt#L439) By default, the former global configuration file does not exist. If you create the former file, you may wish to have it source the latter if you still want the functionality it provides, which is allowing pacman-installed Vim packages to work with Nvim.

Nvim is compatible with most of Vim's options. Options specific to Nvim can be found in Nvim's documentation, either [online](https://neovim.io/doc/user/options/) or by running `:help options` in Nvim.

### Migrating from Vim

If you wish to migrate your existing Vim configuration to Nvim, simply copy your `~/.vimrc` to `~/.config/nvim/init.vim`. If applicable, copy the contents of `~/.vim/autoload/` to `~/.local/share/nvim/site/autoload/`.

### Shared configuration between Vim and Nvim

Nvim uses `$XDG_CONFIG_HOME/nvim` instead of `~/.vim` as its main configuration directory and `$XDG_CONFIG_HOME/nvim/init.vim` instead of `~/.vimrc` as its main configuration file.

If you wish to continue using Vim and wish to source your existing Vim configuration in Nvim, see [nvim-from-vim](https://neovim.io/doc/user/nvim.html#nvim-from-vim) or the `:help nvim-from-vim` command.

#### Loading plugins

Vim/Nvim plugins installed from [official repositories](https://wiki.archlinux.org/title/Official_repositories) or [AUR](https://wiki.archlinux.org/title/Arch_User_Repository) get automatically sourced by `/etc/xdg/nvim/sysinit.vim`, so there is no need to take any extra steps. A vast amount of plugins can be found on both places, but the most recommended way to add plugins is by using a plugin manager, most commonly used are [vim-plug](https://aur.archlinux.org/packages/vim-plug/) (AUR) which works for both Vim and Nvim, and [lazy.nvim](https://github.com/folke/lazy.nvim) which only works on Nvim and is written in Lua. Both of them allow for expressive configurations, ranging from GitHub branch to runtime commands.

Nvim 0.12 [\[2\]](https://neovim.io/doc/user/news-0.12/#news-0.12) added [vim.pack](https://neovim.io/doc/user/pack/#vim.pack), a built-in plugin manager. It is considered experimental but stable enough for daily use.

Most plugins written for Vim work without much effort on Nvim, but not every plugin written for Nvim works for Vim, so if your intention is to ensure a compatible configuration, stick to a traditional `init.vim` or `.vimrc`

## Tips and tricks

### Replacing vi and vim with nvim

Setting `$VISUAL` and `$EDITOR` [environment variables](Environment_variables.md) should be sufficient in most cases.

Some applications may hardcode vi or vim as default editor; to use *nvim* in their place, install [neovim-symlinks](https://aur.archlinux.org/packages/neovim-symlinks/) (AUR).

### Symlinking init.vim to .vimrc

As Nvim is *mostly* compatible with standard Vim, you can symlink `nvim/init.vim` to your old `.vimrc` to keep old configuration options:

```
$ ln -s ~/.vimrc ~/.config/nvim/init.vim
```

If you want some lines to be specific to each version, you can use an `if` block:

`.vimrc`
```
if has('nvim')
    " Nvim specific commands
else
    " Standard Vim specific commands
endif
```

### True color support

The `READMEs` of [this project](https://github.com/CarloWood/neovim-true-color-scheme-editor) explain how to add 24-bits "True Color" support to your syntax highlighting and how to use a color picker to see how it looks in real-time. Comes with the syntax highlighting of the author (if installed) for C++.

### Lastplace cursor support

If you like to keep your last position of cursor to be saved, [lastplace.lua](https://github.com/neovim/neovim/issues/16339#issuecomment-1348133829) is quite useful. It just needs to be placed in `~/.config/nvim/plugin/` or in the system-wide directory `/usr/share/nvim/runtime/plugin/`.

### Language Server Protocol

Nvim contains a built-in [Language Server Protocol](https://microsoft.github.io/language-server-protocol) client and the [nvim-lspconfig](https://github.com/neovim/nvim-lspconfig) plugin provides common configurations for it.

See [Language Server Protocol](Language_Server_Protocol.md) for a list of Arch packages.

### Tree-sitter

Nvim uses the [Tree-sitter](https://en.wikipedia.org/wiki/Tree-sitter_%28parser_generator%29) library to parse source code into concrete syntax trees, allowing it to understand programming languages [\[3\]](https://neovim.io/doc/user/treesitter/). This enables better syntax highlighting, code folding, text objects, and other language-aware features that many plugins rely on.

It is recommended to use the [nvim-treesitter](https://github.com/nvim-treesitter/nvim-treesitter) plugin to manage [parsers](https://github.com/tree-sitter/tree-sitter/wiki/List-of-parsers).

See `:help treesitter-defaults` for `treesitter` default mappings, e.g. [incremental selection](https://neovim.io/doc/user/treesitter/#treesitter-incremental-selection).

### Use as a pager

You can use the `:Man` command to open manual pages. To open all manual pages with Nvim, set the `MANPAGER` [environment variable](Environment_variables.md) to `nvim +Man!`.

For other pager support, install either the [nvimpager](https://aur.archlinux.org/packages/nvimpager/) (AUR) or the [nvimpager-git](https://aur.archlinux.org/packages/nvimpager-git/) (AUR) package and set the `PAGER` [environment variable](Environment_variables.md) to `nvimpager`.

You can also try [page](https://github.com/I60R/page), packaged in [page-git](https://aur.archlinux.org/packages/page-git/) (AUR).

### Multiple isolated Nvim configurations

Several Nvim flavors can be installed side by side using the [NVIM_APPNAME](https://neovim.io/doc/user/starting.html#%24NVIM_APPNAME) environment variable. Create a directory in your `XDG_CONFIG_HOME`, e.g. `~/.config/foo` and put your new Nvim configuration into it.

To run Nvim using a specified configuration:

- Set the `NVIM_APPNAME` variable directly in your shell or configuration file with `export NVIM_APPNAME=foo`. Now the `nvim` command will automatically invoke the *foo* flavor. To restore the default behavior, unset the environment variable with `unset NVIM_APPNAME`.
- Define an alias, e.g. `alias v=' NVIM_APPNAME=foo nvim'`

#### Install LazyVim beside your native Nvim configuration

If you would like to install the popular [LazyVim](https://www.lazyvim.org/) flavor beside your *native* Nvim configuration, follow the [install instructions](https://www.lazyvim.org/installation). But keep in mind that you do not have to delete or move the following directories of your actual Nvim configuration: `~/.config/nvim`, `~/.local/share/nvim`, `~/.local/state/nvim` and `~/.cache/nvim`.

Hence, clone the starter repository to a directory name of your choice in your `.config` path. The commands below are using `nvimLazyvim` as target directory:

```
$ git clone https://github.com/LazyVim/starter ~/.config/nvimLazyvim
```

Do not forget to remove the `.git` directory:

```
$ rm -rf ~/.config/nvimLazyvim/.git
```

To invoke the new *flavor*, use the following command:

```
$ NVIM_APPNAME=nvimLazyvim nvim
```

An alias to shorten typing can be made in your [shell startup file](Command-line_shell.md#configuration-files) by appending following line:

```
alias v=' NVIM_APPNAME=nvimLazyvim nvim'
```

## Troubleshooting

### Cursor is not restored to previous state after exit

If the cursor keeps blinking after exiting Nvim, see the solution in the [Neovim FAQ](https://neovim.io/doc/user/faq/#_cursor-style-isn%27t-restored-after-exiting-or-suspending-and-resuming-nvim).

### Tree-sitter parser error after system upgrade

> **This article or section needs expansion.** **Reason:** This is useless without specifying the installed software. (Discuss in [Talk:Neovim](https://wiki.archlinux.org/title/Talk:Neovim))

After updating the system, it is advised to sync Nvim's packages, e.g `:Lazy sync`, then manually force update parsers by `:TSUpdate`. Removing Nvim's cache files in `~/.local/share/nvim` may fix issues.

### Tree-sitter executable not found

The [tree-sitter](https://archlinux.org/packages/?name=tree-sitter) package provides only the library. If the *tree-sitter* executable is needed, install [tree-sitter-cli](https://archlinux.org/packages/?name=tree-sitter-cli).

## See also

- [GitHub repository](https://github.com/neovim/neovim)
- [GitHub wiki](https://github.com/neovim/neovim/wiki)
