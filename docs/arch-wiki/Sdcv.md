---
title: "sdcv"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Sdcv"
license: "GFDL-1.3-or-later"
categories: ["Dictionaries", "Console applications"]
revision: 884139
updated: "2026-08-31"
---

# sdcv

[Sdcv](https://dushistov.github.io/sdcv/) is a command line dictionary. It provides access to dictionaries in [StarDict](https://en.wikipedia.org/wiki/StarDict)'s format.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [sdcv](https://archlinux.org/packages/?name=sdcv) package.

## Usage

[sdcv](https://archlinux.org/packages/?name=sdcv) can be started from the command line:

```
$ sdcv
```

This gives you a 'shell-like' command-line from which you can query the database.

## Adding dictionaries

> **This article or section needs expansion.** **Reason:** Mention [AUR packages](https://aur.archlinux.org/packages?O=0&SeB=nd&K=stardict-&outdated=&SB=p&SO=d&PP=50&submit=Go). (Discuss in [Talk:Sdcv](https://wiki.archlinux.org/title/Talk:Sdcv))

There are various places on the web where you can download StarDict dictionaries (e.g. <https://web.archive.org/web/20200702000038/http://download.huzheng.org/>).

Once you have the appropriate files you can extract them into `/usr/share/stardict/dic`.

If you do not have root permission, you can set the `STARDICT_DATA_DIR` [environment variable](Environment_variables.md):

```
STARDICT_DATA_DIR=$XDG_DATA_HOME
```

sdcv will look in the `dic` subdirectory so make sure that it is created and then place your dictionary files inside it.

If all is done correctly, sdcv should be able to output definitions for words passed into it.

## Tips and tricks

### Output Formatting

You can use a wrapper around sdcv to conveniently format its output ([Source](https://owenh.net/stardict)):

```
function def() {
	sdcv -n --utf8-output --color "$@" 2>&1 | \
	fold --width=$(tput cols) | \
	less --quit-if-one-screen -RX
}
```

An [environment variable](Environment_variables.md) can achieve similar formatting functionality without the need of a wrapper, affecting all normal calls of `sdcv`:

```
SDCV_PAGER='less --quit-if-one-screen -RX'
```

Piping also works:

```
SDCV_PAGER='lolcat -f | less --quit-if-one-screen -RX'
```

## See also

- [Official web site](https://sdcv.sourceforge.net/)
- [owenh.net - StarDict Dictionaries](https://owenh.net/stardict)
- [Post on askubuntu.com](https://askubuntu.com/a/191268)
