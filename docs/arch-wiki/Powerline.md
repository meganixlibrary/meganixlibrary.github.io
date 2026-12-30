---
title: "Powerline"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Powerline"
license: "GFDL-1.3-or-later"
categories: ["Eye candy", "Development"]
revision: 873605
updated: "2026-05-11"
---

# Powerline

[Powerline](https://powerline.readthedocs.io/en/master/index.html) is a statusline plugin for Vim, and provides statuslines and prompts for several other applications, including zsh, bash, fish, tmux, IPython, Awesome, i3 and Qtile.

## Installation

[Install](Help/Reading.md#installation-of-packages) [powerline](https://archlinux.org/packages/?name=powerline) and [powerline-fonts](https://archlinux.org/packages/?name=powerline-fonts).

> **Note:** Installing [powerline-fonts](https://archlinux.org/packages/?name=powerline-fonts) does not provide any of the patched fonts from [powerline-fonts-git](https://aur.archlinux.org/packages/powerline-fonts-git/) (AUR)

## Usage

### Bash

Add the following to your [bashrc](Bash.md#configuration-files):

`~/.bashrc`
```
powerline-daemon -q
POWERLINE_BASH_CONTINUATION=1
POWERLINE_BASH_SELECT=1
. /usr/share/powerline/bindings/bash/powerline.sh
```

Close and reopen your terminal and it should be working. If not, check the [Powerline bash prompt](https://powerline.readthedocs.io/en/latest/usage/shell-prompts.html#bash-prompt) usage instructions to ensure that it has not changed.

> **Tip:** You can also [source](Help/Reading.md#source) it afterwards if you do not want to close and re-open your terminal.

### Zsh

Add the following to your [zshrc](Zsh.md#configure-zsh):

`~/.zshrc`
```
powerline-daemon -q
. /usr/share/powerline/bindings/zsh/powerline.zsh
```

> **Note:** If you are using [oh-my-zsh](https://ohmyz.sh), you should delete or comment out the `ZSH_THEME=oh-my-zsh theme"` line in your `~/.zshrc`. Similarly if you are using [grml-zsh-config](https://archlinux.org/packages/?name=grml-zsh-config), do not forget to insert `prompt off` before the above addition.

### Fish

Add the following to your [config.fish](Fish.md#configuration):

`~/.config/fish/config.fish`
```
set fish_function_path $fish_function_path "/usr/share/powerline/bindings/fish"
source /usr/share/powerline/bindings/fish/powerline-setup.fish
powerline-setup
```

This will activate the next time you enter Fish.

### Tmux

Add the following to your [tmux.conf](Tmux.md#configuration):

`~/.config/tmux/tmux.conf`
```
 source /usr/share/powerline/bindings/tmux/powerline.conf
```

> **Note:**
> - It is sufficient to just add this to the tmux configuration: adding anything to your shell configuration is not necessary.
> - Watch out for interfering styles in the tmux configuration (i.e. `window-status-format`).

### Vim

Install [vim-powerline](https://archlinux.org/packages/?name=vim-powerline).

> **Note:** If you have more than one version of python installed, add `let g:powerline_pycmd="py3"` or `let g:powerline_pycmd="py"` to your `.vimrc`.

> **Tip:**
> - By default, the statusline (and therefore Powerline) only appears when there are multiple windows open. To show it all the time, use `:set laststatus=2`
> - This package installs Powerline to `/usr/share/vim/vimfiles/plugin`, which vim is configured to check by default, meaning this will install Powerline in vim for all users and may require additional configuration. If this is not intended, consider either using a vim plugin manager, or installing the [powerline](https://archlinux.org/packages/?name=powerline) package and adding `set rtp+=/usr/share/powerline/bindings/vim` to your `.vimrc`.

### Detailed usage

For detailed usage instructions, such as configuring your system to use Powerline with other shells, window manager widgets, etc., please refer to the [Usage section](https://powerline.readthedocs.io/en/latest/usage.html#usage) of the [Powerline documentation](https://powerline.readthedocs.io/en/latest/index.html).

## Customizing

The official [Powerline documentation](https://powerline.readthedocs.io/en/master/configuration.html#configuration-and-customization) refers to `powerline_root`, which for Arch Linux is the following:

```
/usr/lib/python3.x/site-packages/powerline
```

To customize Powerline, copy a default configuration to `$XDG_CONFIG_HOME/powerline/...`. Then edit the file to your liking.

Example to customize Powerline for *tmux*:

```
$ mkdir -p ~/.config/powerline/themes/tmux/
$ cp /usr/lib/python3.x/site-packages/powerline/config_files/themes/tmux/default.json ~/.config/powerline/themes/tmux/default.json
```

## Tips and tricks

### Alternative installation

#### Using python-pip

- [Install](Help/Reading.md#installation-of-packages) [python-pip](https://archlinux.org/packages/?name=python-pip)
- Please refer to the [Powerline installation guide](https://powerline.readthedocs.io/en/master/installation.html) for additional python-pip instructions

#### Using a vim plugin manager

There are many vim plugin managers available which are able to install and update Powerline, assuming you are using a version of vim with Python support or you install [python](https://archlinux.org/packages/?name=python). For example, using [vim-plug](https://aur.archlinux.org/packages/vim-plug/) (AUR), add the following to your `.vimrc` file:

`~/.vimrc`
```
call plug#begin('path/to/vim/plugins/directory')

Plug 'powerline/powerline'

call plug#end()
```

Substitute `path/to/vim/plugins/directory` with the actual directory, such as `~/.vim/plugged`, and run the vim-plug command `:PlugInstall` within vim. This will download Powerline from the [Powerline GitHub page](https://github.com/powerline/powerline) to the specified plugin directory and add it to vim.

> **Note:** Powerline does not support Neovim yet: see [Add support for NeoVim](https://github.com/powerline/powerline/issues/1287).

### Alternative fonts

A reduced set of fonts for the text console are available in [powerline-console-fonts](https://aur.archlinux.org/packages/powerline-console-fonts/) (AUR).

### Alternative package

There is currently one known alternative to Powerline — [Vim-airline](https://github.com/vim-airline). It is a part of [vim-plugins](https://archlinux.org/groups/x86_64/vim-plugins/) and can be installed separately as [vim-airline](https://aur.archlinux.org/packages/vim-airline/) (AUR). Optionally, install [vim-airline-themes](https://aur.archlinux.org/packages/vim-airline-themes/) (AUR).

## Troubleshooting

### Fonts: glyphs missing

If you installed [powerline-fonts](https://archlinux.org/packages/?name=powerline-fonts) but you notice missing glyphs, make sure your [locale](Locale.md) is set. Restart your session to see the changes.
