---
title: "Console TDM"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Console_TDM"
license: "GFDL-1.3-or-later"
categories: ["Display managers"]
revision: 857732
updated: "2025-12-20"
---

# Console TDM

**Related articles**

- [Display manager](Display_manager.md)
- [CDM](CDM.md)

[Console TDM](https://github.com/dopsi/console-tdm) is an extension for xorg-xinit written in pure bash. It is inspired by [CDM](https://github.com/evertiro/cdm), which aimed to be a replacement of display managers such as GDM.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [console-tdm](https://aur.archlinux.org/packages/console-tdm/) (AUR) package.

Now ensure no other display managers get started by [disabling](Help/Reading.md#control-of-systemd-units) their systemd services.

After installing Console TDM, you should modify your `~/.bash_profile`, and add a line:

```
source /usr/bin/tdm
```

If you use [zsh](Zsh.md), add to your `~/.zprofile` the following line:

```
bash /usr/bin/tdm
```

or

```
tdm
```

> **Tip:** Since version 1.3.0, `tdm` may be forced to start if X is already running by adding the `--disable-xrunning-check` flag to the first call of `tdm`.

Regardless of which shell is used you should edit `~/.xinitrc` and replace your existing `exec` line with:

```
exec tdm --xstart
```

## Configuration

> **Note:** Since version 1.3.0, `tdm` follows the XDG base directory specification. By default, `$XDG_CONFIG_HOME` is set to `$HOME/.config`.

> **Warning:** Since support for `~/.tdm` will eventually be dropped, consider moving your configuration to `$XDG_CONFIG_HOME/tdm`. You can use `tdmctl migrate` to automatically migrate your configuration.

You should copy the links to your WM/DE starter to `$XDG_CONFIG_HOME/tdm/sessions`, and links to non-X programs to `$XDG_CONFIG_HOME/tdm/extra`. For convenience, you can just run `tdmctl init`.

The use of the program `tdmctl` is much like `systemctl`, and it is a powerful tool to configure Console TDM.

You can customize Console TDM by editing `$XDG_CONFIG_HOME/tdm/tdminit` (sourced before the user is prompted for a session) and `$XDG_CONFIG_HOME/tdm/tdmexit` (sourced before the session is actually started).

## See also

- [Homepage](https://dopsi.github.io/console-tdm/)
