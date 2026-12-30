---
title: "fish"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Fish"
license: "GFDL-1.3-or-later"
categories: ["Command-line shells"]
revision: 884050
updated: "2026-08-30"
---

# fish

**Related articles**

- [Command-line shell](Command-line_shell.md)

[fish](https://fishshell.com), the ***f**riendly **i**nteractive **sh**ell*, is a [commandline shell](Command-line_shell.md) intended to be interactive and user-friendly.

*fish* is intentionally not fully [POSIX](https://en.wikipedia.org/wiki/POSIX) compliant, it aims at addressing POSIX inconsistencies (as perceived by the creators) with a simplified or a different syntax. This means that even simple POSIX compliant scripts may require some significant adaptation or even full rewriting to run with fish.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [fish](https://archlinux.org/packages/?name=fish) package.

Once installed, simply type `fish` to drop into the fish shell.

Documentation can be found by typing `help` from fish; it will be opened in a web browser. It is recommended to read at least the "Syntax overview" section, since fish's syntax is different from many other shells.

## System integration

One must decide whether fish is going to be the default user's shell, which means that the user falls directly in fish at login, or whether it is used in interactive terminal mode as a child process of the current default shell, here we will assume the latter is [Bash](Bash.md). To elaborate on these two setups:

- fish used as the **default shell**: this mode requires some basic understanding of the fish functioning and its scripting language. The user's current initialization scripts and environment variables need to be migrated to the new fish environment. To configure the system in this mode, follow [#Setting fish as default shell](Fish.md#setting-fish-as-default-shell).
- fish used as an **interactive shell only**: this is the less disruptive mode, all the Bash initialization scripts are run as usual and fish runs on top of Bash in interactive mode connected to a terminal. To setup fish in this mode, follow [#Setting fish as interactive shell only](Fish.md#setting-fish-as-interactive-shell-only).

### Setting fish as default shell

If you decide to set fish as the default user shell, the first step is to set the shell of this particular user to `/usr/bin/fish`. This can be done by following the instructions in [Command-line shell#Changing your default shell](Command-line_shell.md#changing-your-default-shell).

The next step is to port the current needed actions and configuration performed in the various Bash initialization scripts, namely `/etc/profile`, `~/.bash_profile`, `/etc/bash.bashrc` and `~/.bashrc`, into the fish framework.

In particular, the content of the `$PATH` environment variable, once directly logged under fish, should be checked and adjusted to one's need. In fish, `$PATH` is defined as a *global environment variable*: it has a *global* scope across all functions, it is lost upon reboot and it is an *environment variable* which means it is exported to child processes. The recommended way of adding additional locations to the path is by calling the [fish_add_path](https://fishshell.com/docs/current/cmds/fish_add_path.html) command from `config.fish`. For example:

```
$ fish_add_path -p /first/path /second/path /third/one
```

These three locations will be prepended to the path.

### Setting fish as interactive shell only

Not setting fish as system wide or user default allows the current Bash scripts to run on startup. It ensures the current user's environment variables are unchanged and are exported to fish which then runs as a Bash child. Below are several ways of running fish in interactive mode without setting it as the default shell.

#### Modify .bashrc to drop into fish

Keep Bash as the default shell and simply add the line `exec fish` to the appropriate [Bash#Configuration files](Bash.md#configuration-files), such as `.bashrc`. This will allow Bash to properly source `/etc/profile` and all files in `/etc/profile.d`. Because fish replaces the Bash process, exiting fish will also exit the terminal. Compared to the following options, this is the most universal solution, since it works both on a local machine and on a SSH server.

> **Tip:**
> - In this setup, use `bash --norc` to manually enter Bash without executing the commands from `~/.bashrc` which would run `exec fish` and drop back into fish.
> - Alternatively, you can add checks to drop into fish only if the parent process is not fish. This way you can quickly enter into bash by invoking `bash` command without losing `~/.bashrc` configuration.
> - You might also want to check the `$SHLVL` variable before dropping into fish. It will prevent unwanted "bash-fish alternation" when nesting shells (useful if you use programs like `nix-shell`). Note that, depending on how you start your GUI session (e.g. from [display manager](Display_manager.md) or [from tty](Xinit.md#autostart-x-at-login), with or without `exec`), `$SHLVL` might equal to `2` rather than `1`.
> - In order to let fish know whether it is a login shell, you can detect login shell status in `~/.bashrc` and pass on the `--login` option to fish. The fish shell command `status` can be used to show the status.
>
> To add this logic to your `~/.bashrc`, you can use the following:
>
> > **The factual accuracy of this article or section is disputed.** **Reason:** This script seems to contain unjustified code: does fish really need to know whether it's a login shell? Let's either remove that part (if it's actually unneeded) or add a little explanation. (Discuss in [Talk:Fish#provided\_.bashrc_is_questionable](https://wiki.archlinux.org/title/Talk:Fish#provided_.bashrc_is_questionable))
> ```
> if grep -qxv 'fish' /proc/$PPID/comm && [[ ${SHLVL} == [1,2] ]]
> then
> 	shopt -q login_shell && LOGIN_OPTION='--login' || LOGIN_OPTION=''
> 	exec fish $LOGIN_OPTION
> fi
> ```

#### Use terminal emulator options

Another option is to open your terminal emulator with a command line option that executes fish. For most terminals this is the `-e` switch, so for example, to open gnome-terminal using fish, change your shortcut to use:

```
gnome-terminal -e fish
```

With terminal emulators that do not support setting the shell, for example [lilyterm-git](https://aur.archlinux.org/packages/lilyterm-git/) (AUR), it would look like this:

```
SHELL=/usr/bin/fish lilyterm
```

Also, depending on the terminal, you may be able to set fish as the default shell in either the terminal configuration or the terminal profile, such as [kitty](Kitty.md):

`~/.config/kitty/kitty.conf`
```
shell /usr/bin/fish
```

#### Use terminal multiplexer options

To set fish as the shell started in [tmux](Tmux.md), put this into your `~/.tmux.conf`:

```
set-option -g default-shell "/usr/bin/fish"
```

Whenever you run *tmux*, you will be dropped into fish.

## Configuration

The configuration file runs at every login and is located at `~/.config/fish/config.fish`. Adding commands or functions to the file will execute/define them when opening a terminal, similar to `.bashrc`. Note that whenever a variable needs to be preserved, it should be set as *universal* rather than defined in the aforementioned configuration file.

The user's functions are located in the directory `~/.config/fish/functions` under the filenames `function_name.fish`.

### Web interface

The fish terminal colors, prompt, functions, variables, history, bindings and abbreviations can be set with the interactive web interface:

```
fish_config
```

It may fail to start if IPv6 has been disabled. See [\[1\]](https://github.com/fish-shell/fish-shell/issues/3857#issuecomment-281631629) and [IPv6#Disable IPv6](IPv6.md#disable-ipv6).

### Command completion

fish can generate autocompletions from man pages. Completions are written to `~/.cache/fish/generated_completions` (controlled by [XDG_CACHE_HOME](XDG_Base_Directory/specification.md#user-directories) environment variable) and can be generated by calling:

```
fish_update_completions
```

You can also define your own completions in `~/.config/fish/completions/`. See `/usr/share/fish/completions/` for a few examples.

Context-aware completions for Arch Linux-specific commands like *pacman*, *pacman-key*, *makepkg*, *pbget*, *pacmatic* are built into fish, since the policy of the fish development is to include all the existent completions in the upstream tarball. The memory management is clever enough to avoid any negative impact on resources.

## Tips and tricks

### Command substitution

*fish* does not implement Bash style history substitution (e.g. `sudo !!`), and the developers recommend in the [fish faq](https://fishshell.com/docs/current/faq.html#why-doesn-t-history-substitution-etc-work) to use the interactive history recall interface instead: the `Up` arrow recalls whole past lines and `Alt+Up` (or `Alt+.`) recalls individual arguments, while `Alt+s` prepends `sudo` to the existing line.

However some workarounds are described in the [fish wiki](https://github.com/fish-shell/fish-shell/wiki/Bash-Style-Command-Substitution-and-Chaining-%28!!-!$%29): while not providing complete history substitution, some functions replace `!!` with the previous command or `!$` with the previous last argument.

### Disable greeting

By default, fish prints a greeting message at startup. To disable it, run once:

```
$ set -U fish_greeting
```

This clears the universal `fish_greeting` variable, shared with all fish instances and which is preserved upon restart of the shell.

### Make su launch fish

If *su* starts with Bash because Bash is the target user's (*root* if no username is provided) default shell, one can define a function to redirect it to fish whatever the user's shell:

`~/.config/fish/functions/su.fish`
```
function su
   command su --shell=/usr/bin/fish $argv
end
```

### Start X at login

Add the following to the bottom of your `~/.config/fish/config.fish`.

```
# Start X at login
if status is-login
    if test -z "$DISPLAY" -a "$XDG_VTNR" = 1
        exec startx -- -keeptty
    end
end
```

For those running fish in interactive mode, replace `status is-login` with `status is-interactive` in the above code.

### Put git status in prompt

If you would like fish to display the branch and dirty status when you are in a git directory, you can define the following `fish_prompt` function:

`~/.config/fish/functions/fish_prompt.fish`
```
function fish_prompt
  set -l last_status $status

  if not set -q __fish_git_prompt_show_informative_status
    set -g __fish_git_prompt_show_informative_status 1
  end
  if not set -q __fish_git_prompt_color_branch
    set -g __fish_git_prompt_color_branch brmagenta
  end
  if not set -q __fish_git_prompt_showupstream
    set -g __fish_git_prompt_showupstream "informative"
  end
  if not set -q __fish_git_prompt_showdirtystate
    set -g __fish_git_prompt_showdirtystate "yes"
  end
  if not set -q __fish_git_prompt_color_stagedstate
    set -g __fish_git_prompt_color_stagedstate yellow
  end
  if not set -q __fish_git_prompt_color_invalidstate
    set -g __fish_git_prompt_color_invalidstate red
  end
  if not set -q __fish_git_prompt_color_cleanstate
    set -g __fish_git_prompt_color_cleanstate brgreen
  end

  printf '%s%s %s%s%s%s ' (set_color $fish_color_host) (prompt_hostname) (set_color $fish_color_cwd) (prompt_pwd) (set_color normal) (fish_git_prompt)

  if not test $last_status -eq 0
    set_color $fish_color_error
  end
  echo -n '$ '
  set_color normal
end
```

### Color the hostname in the prompt in SSH

To color the hostname in the prompt dynamically whenever connected through SSH, add the following lines in either the `fish_prompt` function or the fish configuration file, here using the red color:

`~/.config/fish/functions/fish_prompt.fish`
```
...
if set -q SSH_TTY
  set -g fish_color_host brred
end
...
```

Note that the default fish prompt colors the hostname yellow when connected through SSH; additional modification to the prompt is not required for this functionality.

### Evaluate ssh-agent

In fish, `eval (ssh-agent)` generate errors due to how variables are set. To work around this, use the csh-style option `-c`:

```
$ eval (ssh-agent -c)
```

### Evaluate keychain

Because `keychain --eval` uses the `SHELL` environment variable to format output, it should work with fish as the default shell. However, if using fish as an interactive shell only, this variable must be set:

```
$   SHELL=/bin/fish keychain --eval --quiet -Q id_ed25519 | source
```

### The "command not found" hook

Fish includes a "command not found" hook that will automatically search the official repositories, when entering an unrecognized command. This hook will be run using [pkgfile](https://archlinux.org/packages/?name=pkgfile), falling back to `pacman -F` if it is not installed.

Since 3.2.2, "command not found" will not fallback to `pacman -F` by default due to its [bad performance](https://github.com/fish-shell/fish-shell/issues/7841).

If the delay this behavior introduces is undesirable, this hook can be overridden by redefining `fish_command_not_found` so that it only prints an error message:

```
$ function fish_command_not_found
      __fish_default_command_not_found_handler $argv[1]
  end
```

To make this change permanent, the `funcsave` built-in can be used:

```
$ funcsave fish_command_not_found
```

### Remove a process from the list of jobs

*fish* terminates any jobs put into the background when fish terminates. To keep a job running after fish terminates, first use the `disown` builtin. For example, the following starts `firefox` in the background and then disowns it:

```
$ firefox &
$ disown
```

This means firefox will not be closed when the fish process is closed. See disown(1) in *fish* for more details.

### Set a persistent alias

To quickly make a persistent alias, one can simply use the method showed in this example:

```
$ alias lsl "ls -l"
$ funcsave lsl
```

*alias* supports the `-s`/`--save` option since fish version 3.0:

```
$ alias -s lsl "ls -l"
```

This will create the function:

```
function lsl
    ls -l $argv
end
```

and will set the alias as a persistent shell function. To see all functions and/or edit them, one can simply use `fish_config` and look into the *Function* tab in the web configuration page.

For more detailed information, see [alias - create a function — fish-shell](https://fishshell.com/docs/current/cmds/alias.html).

### Source /etc/profile on login

Unlike `bash`, `fish` does not source `/etc/profile` on a tty login. If you need to source this file for the environment variables appended and declared in the `/etc/profile.d` directory, you can add the following to your config:

`~/.config/fish/config.fish`
```
# source /etc/profile with bash
if status is-login
    if not set -q __sourced_profile
        set -x __sourced_profile 1
        exec bash -c "\
            test -e /etc/profile && source /etc/profile
            test -e $HOME/.bash_profile && source $HOME/.bash_profile
            exec fish --login
        "
    end
    
    # put your other configs below
    
    #
    
    set -e __sourced_profile
end
```

This allows you to run `fish` as your login shell, while still having all the environment variables you would typically have in a `bash` login session.

> **Note:** This approach prevents passing extra arguments to the shell invocation. I.e. commands like `fish --login -c 'echo test'` will be reduced to just `fish --login`.

## See also

- <https://fishshell.com/> - Home page
- <https://fishshell.com/docs/current/> - Documentation
- <https://hyperpolyglot.org/unix-shells> - Shell grammar correspondence table ("shell rosetta")
- <https://github.com/fish-shell/fish-shell> - fish on GitHub
