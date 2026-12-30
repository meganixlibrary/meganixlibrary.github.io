---
title: "Bash"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Bash"
license: "GFDL-1.3-or-later"
categories: ["Command-line shells", "GNU"]
revision: 866867
updated: "2026-02-22"
---

# Bash

**Related articles**

- [/Functions](Bash/Functions.md)
- [/Prompt customization](Bash/Prompt_customization.md)
- [Command-line shell](Command-line_shell.md)
- [Environment variables](Environment_variables.md)
- [Fortune](Fortune.md)
- [Pkgfile](https://wiki.archlinux.org/title/Pkgfile)
- [Readline](Readline.md)

[Bash](https://en.wikipedia.org/wiki/Bash_%28Unix_shell%29) (**B**ourne-**A**gain **SH**ell) is a [command-line shell](Command-line_shell.md)/programming language by the [GNU Project](GNU.md). Its name alludes to its predecessor, the long-deprecated [Bourne shell](https://en.wikipedia.org/wiki/Bourne_shell). Bash can be run on most [Unix-like](https://en.wikipedia.org/wiki/Unix-like) operating systems, including [GNU/Linux](https://en.wikipedia.org/wiki/GNU/Linux_naming_controversy).

[Bash](https://www.gnu.org/software/bash/) is the default command-line shell on [Arch Linux](https://wiki.archlinux.org/title/Arch_Linux).

## Invocation

Bash behaviour can be altered depending on how it is invoked. Some descriptions of different modes follow.

If Bash is spawned by `login` in a TTY, by an [SSH](Secure_Shell.md) daemon, or similar means, it is considered a **login shell**. This mode can also be engaged using the `-l`/`--login` command line option.

Bash is considered an **interactive shell** when its standard input, output and error are connected to a terminal (for example, when run in a terminal emulator), and it is not started with the `-c` option or [non-option](https://unix.stackexchange.com/a/96805) arguments (for example, `bash script`). All interactive shells source `/etc/bash.bashrc` and `~/.bashrc`, while interactive *login* shells also source `/etc/profile` and `~/.bash_profile`.

> **Note:** In Arch `/bin/sh` (which used to be the Bourne shell executable) is symlinked to `bash`. If Bash is invoked with the name `sh`, it tries to mimic the startup behavior of historical versions of `sh`, including POSIX compatibility.

### Configuration files

Bash will attempt to execute a set of startup files depending on how it was invoked. See the [Bash Startup Files](https://www.gnu.org/software/bash/manual/bash.html#Bash-Startup-Files) section of the GNU Bash manual for a complete description.

| File | Description | Login shells (see note) | Interactive, *non-login* shells |
|---|---|---|---|
| `/etc/profile` | [Sources](Help/Reading.md#source) application settings in `/etc/profile.d/*.sh` and `/etc/bash.bashrc`. | Yes | No |
| `~/.bash_profile` | Per-user, after `/etc/profile`. If this file does not exist, `~/.bash_login` and `~/.profile` are checked in that order. The skeleton file `/etc/skel/.bash_profile` also sources `~/.bashrc`. | Yes | No |
| `~/.bash_logout` | Per-user, after exit of a login shell. | Yes | No |
| `/etc/bash.bash_logout` | Depends on the `-DSYS_BASH_LOGOUT="/etc/bash.bash_logout"` compilation flag. After exit of a login shell. | Yes | No |
| `/etc/bash.bashrc` | Depends on the `-DSYS_BASHRC="/etc/bash.bashrc"` compilation flag. Sources `/usr/share/bash-completion/bash_completion`. | No | Yes |
| `~/.bashrc` | Per-user, after `/etc/bash.bashrc`. | No | Yes |

> **Note:**
> - Login shells can be non-interactive when called with the `--login` argument.
> - While interactive, *non-login* shells do **not** source `~/.bash_profile`, they still inherit the environment from their parent process (which may be a login shell). See [GregsWiki:ProcessManagement#On processes, environments and inheritance](https://mywiki.wooledge.org/ProcessManagement#On_processes.2C_environments_and_inheritance) for details.

### Shell and environment variables

The behavior of Bash and programs run by it can be influenced by a number of environment variables. [Environment variables](Environment_variables.md) are used to store useful values such as command search directories, or which browser to use. When a new shell or script is launched it inherits its parent's variables, thus starting with an internal set of shell variables[\[1\]](http://www.kingcomputerservices.com/unix_101/understanding_unix_shells_and_environment_variables.htm).

These shell variables in Bash can be exported in order to become environment variables:

```
VARIABLE=content
export VARIABLE
```

or with a shortcut

```
export VARIABLE=content
```

Environment variables are conventionally placed in `~/.profile` or `/etc/profile` so that other Bourne-compatible shells can use them.

See [Environment variables](Environment_variables.md) for more general information.

## Command line

Bash command line is managed by the separate library called [Readline](Readline.md). Readline provides [emacs](Emacs.md) and [vi](Vi.md) styles of shortcuts for interacting with the command line, i.e. moving back and forth on the word basis, deleting words etc. It is also Readline's responsibility to manage [history](Readline.md#history) of input commands. Last, but not least, it allows you to create [macros](Readline.md#macros).

### Tab completion

[Tab completion](https://en.wikipedia.org/wiki/Command-line_completion) is the option to auto-complete typed commands by pressing `Tab` (enabled by default).

#### Single-tab

It may require up to three tab-presses to show all possible completions for a command. To reduce the needed number of tab-presses, see [Readline#Faster completion](Readline.md#faster-completion).

#### Common programs and options

By default, Bash only tab-completes commands, filenames, and variables. The package [bash-completion](https://archlinux.org/packages/?name=bash-completion) extends this by adding more specialized tab completions for common commands and their options, which can be enabled by sourcing `/usr/share/bash-completion/bash_completion` (which has been already sourced in Arch's `/etc/bash.bashrc`). With [bash-completion](https://archlinux.org/packages/?name=bash-completion), normal completions (such as `ls file.*` `Tab` `Tab`) will behave differently; however, they can be re-enabled with `compopt -o bashdefault program` (see [\[2\]](https://bbs.archlinux.org/viewtopic.php?id=128471) and [\[3\]](https://www.gnu.org/software/bash/manual/html_node/Programmable-Completion-Builtins.html) for more detail).

#### Customize per-command

> **Note:** Using the `complete` builtin may cause conflicts with [bash-completion](https://archlinux.org/packages/?name=bash-completion).

By default, Bash only tab-completes file names following a command. You can change it to complete command names using `complete -c`:

`~/.bashrc`
```
complete -c man which
```

or complete command names and file names with `-cf`:

```
complete -cf sudo
```

See [bash(1) § Programmable Completion](https://man.archlinux.org/man/bash.1#Programmable_Completion) for more completion options.

### History

#### History completion

You can bind the up and down arrow keys to search through Bash's history (see: [Readline#History](Readline.md#history) and [Readline Init File Syntax](https://www.gnu.org/software/bash/manual/html_node/Readline-Init-File-Syntax.html)):

`~/.bashrc`
```
bind '"\e[A": history-search-backward'
bind '"\e[B": history-search-forward'
```

or to affect all readline programs:

`~/.inputrc`
```
"\e[A": history-search-backward
"\e[B": history-search-forward
```

#### History customization

The `HISTCONTROL` variable can prevent certain commands from being logged to the history.

To stop logging of consecutive identical commands:

`~/.bashrc`
```
export HISTCONTROL=ignoredups
```

To remove all but the last identical command:

`~/.bashrc`
```
export HISTCONTROL=erasedups
```

To avoid saving commands that start with a space:

`~/.bashrc`
```
export HISTCONTROL=ignorespace
```

To avoid saving consecutive identical commands, and commands that start with a space:

`~/.bashrc`
```
export HISTCONTROL=ignoreboth
```

To remove all but the last identical command, and commands that start with a space:

`~/.bashrc`
```
export HISTCONTROL="erasedups:ignorespace"
```

See [bash(1) § HISTCONTROL](https://man.archlinux.org/man/bash.1#HISTCONTROL) for details.

#### Disable history

To disable the bash history only temporarily:

```
$ set +o history
```

The commands entered now are not logged to the `$HISTFILE`.

For example, now you can hash passwords with `printf secret | sha256sum`, or hide GPG usage like `gpg -eaF secret-pubkey.asc` and your secret is not written to disk.

To enable history:

```
$ set -o history
```

To disable all bash history:

`~/.bashrc or /etc/profile`
```
export HISTSIZE=0
```

... and just to make sure, destroy your old histfile forever:

```
$ wipe -i -l2 -x4 -p4 "$HISTFILE"
$ ln -sv /dev/null "$HISTFILE"
```

### Mimic Zsh run-help ability

[Zsh](Zsh.md) can invoke the manual for the command preceding the cursor by pressing `Alt+h`. A similar behaviour is obtained in Bash using this [Readline](Readline.md) bind:

`~/.bashrc`
```
run-help() { help "$READLINE_LINE" 2>/dev/null || man "$READLINE_LINE"; }
bind -m vi-insert -x '"\eh": run-help'
bind -m emacs -x     '"\eh": run-help'
```

This assumes are you using the (default) Emacs [editing mode](Readline.md#editing-mode).

### Share bash history across machines

[atuin](https://archlinux.org/packages/?name=atuin) replaces your existing shell history with an SQLite database, and records additional context for your commands. Additionally, it provides optional and fully encrypted synchronization of your history between machines, via an Atuin server.

Enable bash history timestamps (`export HISTTIMEFORMAT="%F %T "`) before syncing. [Atuin](https://github.com/atuinsh/atuin) works well with tools like [blesh-git](https://aur.archlinux.org/packages/blesh-git/) (AUR) and [cmd-wrapped](https://github.com/YiNNx/cmd-wrapped) to provide an enhanced terminal experience across machines.

## Aliases

[alias](https://en.wikipedia.org/wiki/Alias_%28command%29) is a command, which enables a replacement of a word with another string. It is often used for abbreviating a system command, or for adding default arguments to a regularly used command.

Personal aliases can be stored in `~/.bashrc` or any separate file [sourced](Help/Reading.md#source) from `~/.bashrc`. System-wide aliases (which affect all users) belong in `/etc/bash.bashrc`. See [\[4\]](https://gist.github.com/anonymous/a9055e30f97bd19645c2) for example aliases.

For functions, see [Bash/Functions](Bash/Functions.md).

## Tips and tricks

### Prompt customization

See [Bash/Prompt customization](Bash/Prompt_customization.md).

### Syntax highlighting and autosuggestions

[ble.sh](https://github.com/akinomyoga/ble.sh) (Bash Line Editor), packed as [blesh-git](https://aur.archlinux.org/packages/blesh-git/) (AUR), is a command line editor written in pure Bash, which is an alternative to GNU Readline. It has many enhanced features like syntax highlighting, autosuggestions, menu-completion, abbreviations, [Vim](Vim.md) editing mode, and hook functions. Other interesting features include status line, history share, right prompt, transient prompt, and xterm title.

After installing it, [source](Help/Reading.md#source) it in an interactive session.

`~/.bashrc`
```
source /usr/share/blesh/ble.sh
```

Configurations are explained in depth in the [~/.blerc](https://github.com/akinomyoga/ble.sh#14-user-settings-blerc) file and at the [wiki](https://github.com/akinomyoga/ble.sh/wiki). The stable [blesh](https://aur.archlinux.org/packages/blesh/) (AUR) package is also available.

### Command not found

[pkgfile](https://wiki.archlinux.org/title/Pkgfile) includes a "command not found" hook that will automatically search the official repositories, when entering an unrecognized command.

You need to [source](Help/Reading.md#source) the hook to enable it, for example:

`~/.bashrc`
```
source /usr/share/doc/pkgfile/command-not-found.bash
```

Then attempting to run an unavailable command will show the following info:

`$ abiword`
```
abiword may be found in the following packages:
  extra/abiword 3.0.1-2	/usr/bin/abiword
```

> **Note:** The pkgfile database may need to be updated before this will work. See [pkgfile#Installation](https://wiki.archlinux.org/title/Pkgfile#Installation) for details.

### Disable Ctrl+z in terminal

You can disable the `Ctrl+z` feature (pauses/closes your application) by wrapping your command like this:

```
#!/bin/bash
trap "" 20
adom
```

Now, when you accidentally press `Ctrl+z` in [adom](https://aur.archlinux.org/packages/adom/) (AUR) instead of `Shift+z`, nothing will happen because `Ctrl+z` will be ignored.

### Clear the screen after logging out

To clear the screen after logging out on a virtual terminal:

`~/.bash_logout`
```
clear
reset
```

### Auto "cd" when entering just a path

Bash can automatically prepend `cd` when entering just a path in the shell. For example:

`$ /etc`
```
bash: /etc: Is a directory
```

But after adding one line into `.bashrc` file:

`~/.bashrc`
```
...
shopt -s autocd
...
```

You get:

```
[user@host ~]$ /etc
cd /etc
[user@host etc]$
```

### Autojump

[autojump-git](https://aur.archlinux.org/packages/autojump-git/) (AUR) is a python script which allows navigating the file system by searching for strings in a database with the user's most-visited paths.

[zoxide](https://archlinux.org/packages/?name=zoxide) is an alternative which has additional features and performance improvements compared to the original `autojump` and can serve as a drop-in replacement for autojump.

### Prevent overwrite of files

For the current session, to disallow existing regular files to be overwritten by redirection of shell output:

```
$ set -o noclobber
```

This is identical to `set -C`.

To make the changes persistent for your user:

`~/.bashrc`
```
...
set -o noclobber
```

To manually overwrite a file while `noclobber` is set:

```
$ echo "output" >| file.txt
```

### Use directory stack to navigate

`pushd` and `popd` can be used to push or pop directories to a stack while switching to them. This can be useful for "replaying" your navigation history.

```
[user@host ~] pushd /tmp/dir1
[user@host /tmp/dir1] pushd /var/lib
[user@host /var/lib] popd
[user@host /tmp/dir1] popd
[user@host ~]
```

See [bash(1) § DIRSTACK](https://man.archlinux.org/man/bash.1#DIRSTACK).

### Shell environment detection

See [Environment variables#Shell environment detection](Environment_variables.md#shell-environment-detection).

## Troubleshooting

### Line wrap on window resize

When resizing a [terminal emulator](List_of_applications/Utilities/terminal.md#terminal-emulators), Bash may not receive the resize signal. This will cause typed text to not wrap correctly and overlap the prompt. The `checkwinsize` shell option checks the window size after each command and, if necessary, updates the values of `LINES` and `COLUMNS`.

`~/.bashrc`
```
shopt -s checkwinsize
```

### Shell exits even if ignoreeof set

If you have set the `ignoreeof` option and you find that repeatedly hitting `ctrl-d` causes the shell to exit, it is because this option only allows 10 consecutive invocations of this keybinding (or 10 consecutive EOF characters, to be precise), before exiting the shell.

To allow higher values, you have to use the IGNOREEOF variable.

For example:

```
export IGNOREEOF=100
```

### Checking errors by analyzing scripts

The package [shellcheck](https://archlinux.org/packages/?name=shellcheck) analyzes bash (and other shell) scripts, prints possible errors, and suggests better coding.

There is also the web site [shellcheck.net](https://www.shellcheck.net) of the same purpose, based on this program.

## See also

- [Bash Reference Manual](https://www.gnu.org/software/bash/manual/bashref.html), or `/usr/share/doc/bash/bashref.html`
- [Readline Init File Syntax](https://www.gnu.org/software/bash/manual/html_node/Readline-Init-File-Syntax.html)
- [The Bourne-Again Shell](https://www.aosabook.org/en/bash.html) - The third chapter of *The Architecture of Open Source Applications*
- [PS1 generator](https://bash-prompt-generator.org/) - generate your .bashrc/PS1 bash prompt using an intuitive UI
- [Even more useful .bashrc commands](https://serverfault.com/questions/3743/what-useful-things-can-one-add-to-ones-bashrc)

### Tutorials

- [Greg's Wiki](https://mywiki.wooledge.org/)
- [GregsWiki:BashGuide](https://mywiki.wooledge.org/BashGuide)
- [GregsWiki:BashFAQ](https://mywiki.wooledge.org/BashFAQ)
- [Quote Tutorial](https://www.grymoire.com/Unix/Quote.html)

### Community

- [An active and friendly IRC channel for Bash](ircs://irc.libera.chat/bash)

### Examples

- [How to change the title of an xterm](https://tldp.org/HOWTO/Xterm-Title-4.html)
