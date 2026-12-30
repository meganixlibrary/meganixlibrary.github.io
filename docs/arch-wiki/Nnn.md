---
title: "nnn"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Nnn"
license: "GFDL-1.3-or-later"
categories: ["File managers", "Console applications"]
revision: 847856
updated: "2025-10-02"
---

# nnn

**Related articles**

- [File manager functionality](File_manager_functionality.md)
- [lf](Lf.md)
- [Midnight Commander](Midnight_Commander.md)
- [ranger](Ranger.md)
- [Vifm](Vifm.md)

[nnn](https://github.com/jarun/nnn) (also stylized as n³) is a portable terminal file manager written in C. It is easily extensible via its flat text plugin system where you can add your own language-agnostic scripts alongside already available plugins, including a [(neo)vim](https://github.com/mcchrish/nnn.vim) plugin.

*nnn* features native archiving/decompression to and from commonly installed formats such as *xz*, disk usage analysis and a fuzzy app launcher, a batch file renamer and a file picker through its plugin architecture. *nnn* supports instant *search-as-you-type* with regex (or simple string) filters and a *navigate-as-you-type* mode for continuous navigation in filter mode with directory auto-select. Also supported are contexts, bookmarks, multiple sorting options, SSHFS, batch operations on selections (a group of selected files) and a lot more.

Despite its capabilities, *nnn* is designed to be easy to use and is configured by way of [environment variables](Environment_variables.md) without the use of a configuration file.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [nnn](https://archlinux.org/packages/?name=nnn) package.

### Usage

*nnn* can be controlled with the *vi-*like keys `hjkl` or the `arrow keys`. Do not memorize keys: arrows, `/` and `q` suffice. Press `?` for help on keyboard shortcuts anytime.

### Configuration

*nnn* is configured via [environment variables](Environment_variables.md). For detailed information on these settings, see [nnn(1)](https://man.archlinux.org/man/nnn.1) as well as the [nnn wiki](https://github.com/jarun/nnn/wiki).

```
NNN_BMS='d:~/Documents;u:/home/user/Cam Uploads;D:~/Downloads/'
NNN_SSHFS="sshfs -o follow_symlinks"        # make sshfs follow symlinks on the remote
NNN_COLORS="2136"                           # use a different color for each context
NNN_TRASH=1                                 # trash (needs trash-cli) instead of delete
```

> **Note:** If you start *nnn* via `nnn.desktop` from a desktop environment started from a [display manager](Display_manager.md), `.bashrc` may not be sourced. In this case, see the upstream instructions for [desktop integration](https://github.com/jarun/nnn/wiki/Advanced-use-cases#desktop-integration).

One of the more useful settings is the `NNN_BMS` variable which lets you choose shortcuts to quickly jump to your bookmarked directories. They are reached with `b` followed by one of the letters that you have specified. In the example configuration hitting the keys `bD` would result in *nnn* jumping into `~/Downloads`. But all of these are optional, *nnn* will consistently behave the same on all of your machines.

#### Get selected files in terminal

To get a list of the files you have selected in *nnn* one could create the following alias:

`~/.bashrc`
```
alias ncp="cat ${NNN_SEL:-${XDG_CONFIG_HOME:-$HOME/.config}/nnn/.selection} | tr '\0' '\n'"
```

which later could be used to pipe the selected files to other tools.

#### Indicate depth level within nnn shells

If you use `!` to spawn a shell in the current directory, it could be nice to add:

`~/.bashrc`
```
[ -n "$NNNLVL" ] && PS1="N$NNNLVL $PS1"
```

To have your prompt indicate that you are within a shell that will return you to *nnn* when you are done.

This together with [#cd on quit (Ctrl-G)](Nnn.md#cd-on-quit-ctrl-g) becomes a powerful combination.

#### cd on quit (Ctrl-G)

Add the following to your `.bashrc`/`.zshrc`

`~/.bashrc or ~/.zshrc`
```
if [ -f /usr/share/nnn/quitcd/quitcd.bash_sh_zsh ]; then
    source /usr/share/nnn/quitcd/quitcd.bash_sh_zsh
fi
```

And run the `n` command instead of `nnn` (more precisely the n bash function).

Also see the [nnn wiki](https://github.com/jarun/nnn/wiki/Basic-use-cases#configure-cd-on-quit).

#### Add your own plugins

You can run your own plugins by putting them in `${XDG_CONFIG_HOME:-$HOME/.config}/nnn/plugins`. For example you could create a executable shell script

`${XDG_CONFIG_HOME:-$HOME/.config}/nnn/plugins/git-changes`
```
#!/usr/bin/env sh
git log -p -- "$@"
```

Set the [environment variable](Environment_variables.md) `NNN_PLUG='R:git-changes'` and then trigger it by pressing `;R` and selecting `git-changes` which will conveniently show the git log of changes to the particular file along with the code for a quick and easy review.

## See also

- [nnn's official repository](https://github.com/jarun/nnn)
- [Guides for additional configuration of nnn](https://github.com/jarun/nnn/wiki/Basic-use-cases)
- [Introduction to nnn video](https://www.youtube.com/watch?v=U2n5aGqou9E)
