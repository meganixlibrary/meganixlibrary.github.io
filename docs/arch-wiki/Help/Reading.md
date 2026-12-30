---
title: "Help:Reading"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Help:Reading"
license: "GFDL-1.3-or-later"
categories: ["Help"]
revision: 889209
updated: "2026-10-31"
---

# Help:Reading

**Related articles**

- [Help:Browsing](https://wiki.archlinux.org/title/Help:Browsing)
- [Help:Style](https://wiki.archlinux.org/title/Help:Style)

Because the vast majority of the ArchWiki contains indications that may need clarification for users new to Arch Linux (or GNU/Linux in general), this rundown of basic procedures was written both to avoid confusion in the assimilation of the articles and to deter repetition in the content itself.

## Organization

Most articles on the ArchWiki do not attempt to provide a holistic introduction to a single topic; they are instead written in adherence to the ["Don't Repeat Yourself"](http://c2.com/cgi/wiki?DontRepeatYourself) principle, under the assumption that the user will seek out and read any supporting material that they do not yet understand. Where possible, such supporting material is indicated in the article via special formatting, see [#Formatting](Reading.md#formatting).

Because of this organization, it may be necessary to examine several related sources in order to fully understand an ArchWiki article. In particular, users who are new to Arch (or GNU/Linux in general) should expect to end up reading a great number of articles even when solving simple problems. It is especially important to study the supporting material before seeking additional help from other users.

## Formatting

- link to a section in the current article: [#Organization](Reading.md#organization)
- link to [another ArchWiki article](https://wiki.archlinux.org/title/Main_page)
- link to an [external web page](https://en.wikipedia.org/wiki/)
- link to a [man page](../Man_page.md): [intro(1)](https://man.archlinux.org/man/intro.1)
- a [man page](../Man_page.md) that's only available offline: foo(1)
- link to a package in the [official repositories](https://wiki.archlinux.org/title/Official_repositories): [foobar](https://archlinux.org/packages/?name=foobar)
- link to a package in the [AUR](https://wiki.archlinux.org/title/Arch_User_Repository): [foobar](https://aur.archlinux.org/packages/foobar/) (AUR)

## Root, regular user or another user

Some lines are written like so:

```
# mkinitcpio -p linux
```

Others have a different prefix:

```
$ makepkg -s
```

The numeral or hash sign (`#`) indicates that the command needs to be run as *root*, whereas the dollar sign (`$`) shows that the command should be run as a *regular user*.

> **Note:** The commands prefixed with `#` are intended to be executed from a *root shell*, which can for example be easily accessed with `sudo -i`. Running `sudo command` from an unprivileged shell instead of `command` from a root shell will also work in most cases, with some notable exceptions such as [redirection](https://en.wikipedia.org/wiki/Redirection_%28computing%29) and [command substitution](https://en.wikipedia.org/wiki/Command_substitution), which strictly require a root shell. See [sudo#Login shell](../Sudo.md#login-shell).

When the commands need to run as a specific user, they will be prefixed by the username in square brackets, for example:

```
[postgres]$ initdb -D /var/lib/postgres/data
```

This means you should use a [privilege elevation tool](../List_of_applications/Security.md#privilege-elevation), e.g. with [sudo](../Sudo.md):

```
$ sudo -u postgres initdb -D /var/lib/postgres/data
```

A notable exception to watch out for:

```
# This alias makes ls colorize the listing
alias ls='ls --color=auto'
```

In this example, the context surrounding the numeral sign communicates that this is not to be run as a command; it should be edited into a file instead. So in this case, the numeral sign denotes a *comment*. A comment can be explanatory text that will not be interpreted by the associated program. [Bash](../Bash.md) scripts denotation for comments happens to coincide with the root *PS1*.

After further examination, "give away" signs include the uppercase character following the `#` sign. Usually, Unix commands are not written this way and most of the time they are short abbreviations instead of full-blown English words (e.g., *Copy* becomes *cp*).

Regardless, most articles make this easy to discern by notifying the reader:

*Append* to `~/path/to/file`:

```
# This alias makes ls colorize the listing
alias ls='ls --color=auto'
```

## Append, add, create, edit

When prompted to *append to*, *add to*, *create*, or *edit* one or more files, it is implied that you should use one of the following methods.

To create or modify multiline files, it is suggested to use a [text editor](../List_of_applications/Documents/text-editors.md). For example, using the [nano](../Nano.md) command to edit the file `/etc/bash.bashrc` is:

```
# nano /etc/bash.bashrc
```

> **Note:** Text files must end with a newline because [a line](https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1_chap03.html#tag_03_185) is terminated with a newline. Most text editors insert an ending newline by default.

To create or overwrite a file from a string, it may be simpler to use [output redirection](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/V3_chap02.html#tag_19_07_02). The following example creates or overwrites the contents of the file `/etc/hostname` with the text `myhostname`.

```
# echo myhostname > /etc/hostname
```

Output redirection can also be used to append a string to a file. The following example appends the text `[custom-repo]` to the file `/etc/pacman.conf`.

```
# echo "[custom-repo]" >> /etc/pacman.conf
```

When prompted to create [directories](https://en.wikipedia.org/wiki/Directory_%28computing%29), use the [mkdir](../Core_utilities.md#essentials) command:

```
# mkdir /mnt/boot
```

### Make executable

After creating a file, if it is meant to be run as a script (whether manually or called by another program), it needs to be set as *executable*, for example with:

```
$ chmod +x script
```

See [chmod](../File_permissions_and_attributes.md#changing-permissions). Some applications such as [file managers](../File_manager_functionality.md) may provide graphical interfaces to do the same.

## Source

Some applications, notably [command-line shells](../Command-line_shell.md), use scripts for their configuration: after modifying them, they must be *sourced* in order for the changes to be applied. In the case of [bash](../Bash.md), for example, this is done by running (you can also replace `source` with `.`):

```
$ source ~/.bashrc
```

When the wiki suggests modifying such a configuration script, it will not explicitly remind you to source the file, and only in some cases will it point to this section with a reminder link.

## Installation of packages

When an article invites you to install some packages in the conventional way, it will not indicate the detailed instructions to do so; instead, it will simply mention the names of the packages to be installed.

> **Note:** Frequently, the [install](Reading.md#installation-of-packages) or [installed](Reading.md#installation-of-packages) links are used to point to this article section.
> - [JavaScript](https://en.wikipedia.org/wiki/JavaScript) has to be enabled for these links to work.
> - [Lynx](../List_of_applications/Internet/web-browsers.md), which is officially supported by the [installation guide](https://wiki.archlinux.org/title/Installation_guide), does not support JavaScript.

### Official packages

For packages from the [official repositories](https://wiki.archlinux.org/title/Official_repositories), you will read something like:

Install the [foobar](https://archlinux.org/packages/?name=foobar) package.

This means that you have to run:

```
# pacman -S foobar
```

The [pacman](https://wiki.archlinux.org/title/Pacman) article and the [pacman(8)](https://man.archlinux.org/man/pacman.8) manual page contain detailed explanations to deal with package management in Arch Linux proficiently.

### Arch User Repository

For packages from the [Arch User Repository](https://wiki.archlinux.org/title/Arch_User_Repository) (AUR), you will read something like:

Install the [foobar](https://aur.archlinux.org/packages/foobar/) (AUR) package.

This means that in general you have to follow the [foobar](https://aur.archlinux.org/packages/foobar/) (AUR) link, download the PKGBUILD archive, extract it, **verify the content** and finally run, in the same folder:

```
$ makepkg -si
```

> **Note:** The [base-devel](https://archlinux.org/packages/?name=base-devel) meta package is required to build packages from the AUR or with the [Arch build system](https://wiki.archlinux.org/title/Arch_build_system).

The [Arch User Repository](https://wiki.archlinux.org/title/Arch_User_Repository) article contains all the detailed explanations and best practices to deal with AUR packages.

## Control of systemd units

When an article invites to perform an operation with a systemd unit (e.g. a service), it will not indicate the detailed instructions to do so, but instead you will read something like:

[Start](Reading.md#control-of-systemd-units) `example.service`.

This means you have to run the corresponding systemctl command (*start*, *enable*, etc.). For example:

```
# systemctl start example.service
```

> **Tip:**
> - The `--now` switch can be used in conjunction with `enable`, `disable`, `mask`, and `reenable` commands to start or stop the unit *immediately* rather than after rebooting.
> - A notable command that does not follow this exact pattern is `systemctl daemon-reload`, which will be called without arguments.

> **Note:** The [systemd#Using units](../Systemd.md#using-units) section contains a structured list of available actions (like *start*, *enable*, *enable and start*, etc.) with their corresponding *systemctl* commands.

## System-wide versus user-specific configuration

It is important to remember that there are two different kinds of configurations on a GNU/Linux system. **System-wide** configuration affects all users. Since system-wide settings are generally located in the `/etc` directory, root privileges are required in order to alter them. For example, to apply a Bash setting that affects all users, `/etc/bash.bashrc` should be modified.

**User-specific** configuration affects only a single user. *Dotfiles* are used for user-specific configuration. For example, the file `~/.bashrc` is the user-specific configuration file. The idea is that each user can define their own settings, such as aliases, functions and other interactive features like the prompt, without affecting other users' preferences.

> **Note:** `~/` and `$HOME` are shortcuts for the user's home directory, usually `/home/username/`.

### Common shell files

Bash and other Bourne-compatible shells, such as [Zsh](../Zsh.md), also source files depending on whether the shell is a *login shell* or an *interactive shell*. See [Bash#Configuration files](../Bash.md#configuration-files) and [Zsh#Startup/Shutdown files](../Zsh.md#startupshutdown-files) for details.

## Pseudo-variables in code examples

Some code blocks may contain so-called *pseudo-variables*, which, as the name says, are not actual variables used in the code. Instead they are generic placeholders and have to be manually replaced with system-specific configuration items **before** the code may be run or parsed. Common shells such as [bash](../Bash.md) and [zsh](../Zsh.md) provide [tab-completion](https://en.wikipedia.org/wiki/Command-line_completion) to auto-complete parameters for common commands such as *systemctl*.

In the articles that comply with [Help:Style/Formatting and punctuation](https://wiki.archlinux.org/title/Help:Style/Formatting_and_punctuation), *pseudo-variables* are formatted in italics. For example:

- [Enable](Reading.md#control-of-systemd-units) the `dhcpcd@interface_name.service` for the network interface identified from the output of the `ip link` command.

In this case `interface_name` is used as a *pseudo-variable* placeholder in a systemd template unit. All systemd template units, identifiable by the `@` sign, require a system-specific configuration item as argument. See [systemd#Using units](../Systemd.md#using-units).

- The command `dd if=data_source of=/dev/sdX bs=sector_size count=sector_number seek=partitions_start_sector` can be run as root to wipe a partition with the specific parameters.

In this case the *pseudo-variables* are used to describe the parameters that must be substituted for them. Details on how to gather them are elaborated in the section [Securely wipe disk#Calculate blocks to wipe manually](../Securely_wipe_disk.md#calculate-blocks-to-wipe-manually), which features the command.

> **This article or section needs expansion.** **Reason:** Mention other examples, ideally from other device categories (e.g. storage), with links to background articles. The examples are meant to avoid duplicating existing explanations in other articles. (Discuss in [Help talk:Reading](https://wiki.archlinux.org/title/Help_talk:Reading))

In case of file examples, pasting pseudo-variables in real configuration files might break the programs that use them.

### Ellipses

In most cases, ellipses (`...`) are not part of the actual file content or code output, and instead represent omitted or optional text that is not relevant for the discussed subject.

For example `HOOKS=(... encrypt ... filesystems ...)` or:

`/etc/X11/xorg.conf.d/50-synaptics.conf`
```
Section "InputClass"
    ...
    Option      "CircularScrolling"          "on"
    Option      "CircScrollTrigger"          "0"
    ...
EndSection
```

Be aware though that, in a few instances, ellipses may be a meaningful part of the code syntax: attentive users should be able to recognize these cases by the context.
