---
title: "GNU Screen"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/GNU_Screen"
license: "GFDL-1.3-or-later"
categories: ["Terminal multiplexers", "GNU"]
revision: 867431
updated: "2026-02-26"
---

# GNU Screen

**Related articles**

- [Ratpoison](Ratpoison.md)
- [Xpra](Xpra.md)
- [tmux](Tmux.md)

> **This article or section is a candidate for moving to [screen](Screen.md).** **Notes:** I want to replace [screen](Screen.md) disambiguation page content with GNU Screen one, and make GNU Screen a redirect to [screen](Screen.md). See also [Category talk:Disambiguation pages#Remove category](https://wiki.archlinux.org/title/Category_talk:Disambiguation_pages#Remove_category). (Discuss in [ArchWiki talk:Requests#Screen](https://wiki.archlinux.org/title/ArchWiki_talk:Requests#Screen))

[GNU Screen](https://www.gnu.org/software/screen/) is a full-screen window manager that multiplexes a physical terminal between several processes, typically interactive shells. Programs running in Screen continue to run when their window is currently not visible and even when the whole screen session is detached from the user's terminal.

See the official overview [GNU Screen manual](https://www.gnu.org/software/screen/manual/screen.html#Overview) for the description of the features.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [screen](https://archlinux.org/packages/?name=screen) package.

## Usage

Commands are entered pressing the "escape key" `Ctrl+a` and then the key binding.

Some users find the default escape key `Ctrl+a` inconvenient. The escape key can be changed to another key as described in [#Change the escape key](GNU_Screen.md#change-the-escape-key).

### Common Commands

- `Ctrl+a` `?` Displays commands and their defaults
- `Ctrl+a` `:` Enter to the command prompt of screen
- `Ctrl+a` `"` Window list
- `Ctrl+a` `0` opens window 0
- `Ctrl+a` `A` Rename the current window
- `Ctrl+a` `a` Sends `Ctrl+a` to the current window
- `Ctrl+a` `c` Create a new window (with shell)
- `Ctrl+a` `S` Split current region horizontally into two regions
- `Ctrl+a` `|` Split current region vertically into two regions
- `Ctrl+a` `tab` Switch the input focus to the next region
- `Ctrl+a` `Ctrl+a` Toggle between current and previous region
- `Ctrl+a` `Esc` Enter Copy Mode (use enter to select a range of text)
- `Ctrl+a` `]` Paste text
- `Ctrl+a` `Q` Close all regions but the current one
- `Ctrl+a` `X` Close the current region
- `Ctrl+a` `d` Detach from the current screen session, and leave it running. Use `screen -r` to resume

### Command Prompt Commands

- `Ctrl+a` `:quit` Closes all windows and closes screen session
- `Ctrl+a` `:source ~/.screenrc` Reloads screenrc configuration file (can alternatively use `/etc/screenrc`)

### Named sessions

To create a named session, run screen with the following command:

```
$ screen -S session_name
```

To (re)name an existing a session, run the following command while screen is running:

`Ctrl+a` `:sessionname session_name`

To print a list of *pid.tty.host* strings identifying your screen sessions:

```
$ screen -list
```

To attach to a named screen session, run this command:

```
$ screen -x session_name
```

or

```
$ screen -r session_name
```

### Customizing Screen

You can modify the default settings for Screen according to your preference either through a personal `.screenrc` file which contains commands to be executed at startup (e.g. `~/.screenrc`) or on the fly in command mode (e.g. `Ctrl+a` `:vbell off`).

## Tips and tricks

### Autostart with systemd

This service autostarts screen for the specified user (e.g. `systemctl enable screen@florian`). Running this as a system unit is important, because [systemd --user](Systemd/User.md) instance is not guaranteed to be running and will be killed when the last session for given the user is closed.

`/etc/systemd/system/screen@.service`
```
[Unit]
Description=screen
After=network.target

[Service]
Type=simple
User=%i
ExecStart=/usr/bin/screen -DmS autoscreen
ExecStop=/usr/bin/screen -S autoscreen -X quit

[Install]
WantedBy=multi-user.target
```

### Change the escape key

It can be a good idea to change the default escape key, not only because "a" is usually typed with the left pinky, but also because `Ctrl+a` is mapped to the common command `beginning-of-line` in [GNU Readline](Readline.md) and [Bash](Bash.md)-like shells.

The escape key can be changed with the `escape` option in `~/.screenrc`, or the `-e` option to `screen`.

For example, if you find that you rarely type `Ctrl+j` in your shell or editor, you could use `escape ^Jj` to set the escape key to `Ctrl+j`. The second "j" means that a literal `Ctrl+j` can be sent to the terminal via the sequence `Ctrl+j` `j`. For [Dvorak](Dvorak.md) keyboard users, `Ctrl+t` (`escape ^Tt`) might be more convenient.

More exotic options include ``` escape `` ``` which sets the escape key to `` ` ``, or `escape ^^^` which sets it to `Ctrl+^`.

The escape key is also called the "command character" in Screen documentation.

### Start at window 1

By default, the first screen window is 0. If you would rather never have a window 0 and start instead with 1, add the following lines on your configuration:

`~/.screenrc`
```
bind c screen 1
bind ^c screen 1
bind 0 select 10                                                            
screen 1
```

### Nested Screen Sessions

It is possible to get stuck in a nested screen session. A common scenario: you start an SSH session from within a screen session. Within the SSH session, you start screen. By default, the outer screen session that was launched first responds to `Ctrl+a` commands. To send a command to the inner screen session, use `Ctrl+a` `a`, followed by your command. For example:

- `Ctrl+a` `a` `d` Detaches the inner screen session.
- `Ctrl+a` `a` `K` Kills the inner screen session.

### Start Screen on every shell

For Bash and Zsh, add the following snippet to your `.bashrc` or `.zshrc` before your aliases:

`~/.bashrc or ~/.zshrc`
```
if [[ -z "$STY" ]]; then
   screen -xRR session_name
fi
```

### Use 256 colors

> **This article or section is out of date.**
>
> **Reason:** screen 4.4 sets `$TERM` to `screen.$TERM`, although [the manual](https://www.gnu.org/software/screen/manual/screen.html#Term) says something different. There should be no need to modify it in `~/.screenrc`. See also:
> - [Off-by-one in RGB truecolor escape sequence parameter indices](https://savannah.gnu.org/bugs/?52667)
> - [Incorrect use of tparm](https://savannah.gnu.org/bugs/?54989)
>
> (Discuss in [Talk:GNU Screen](https://wiki.archlinux.org/title/Talk:GNU_Screen))

By default, Screen uses an 8-color terminal emulator. To enable more colors, you need to be using a terminal that supports them and set the correct [term](https://aperiodic.net/screen/commands:term) value. This will use [terminfo](https://en.wikipedia.org/wiki/Terminfo) to describe how the [ANSI escape codes](https://en.wikipedia.org/wiki/ANSI_escape_code) will be interpreted. An entry in the terminfo database structure must exist, [ncurses](https://archlinux.org/packages/?name=ncurses) provides many common descriptions stored under `/usr/share/terminfo/`.

First try the generic value:

`~/.screenrc`
```
term screen-256color
```

If that does not work, try setting it based on your terminal. When using [xterm](Xterm.md)-based terminal:

`~/.screenrc`
```
term xterm-256color
```

When using [rxvt-unicode](Rxvt-unicode.md):

`~/.screenrc`
```
term rxvt-unicode-256color
```

> **Note:** `/usr/share/terminfo/r/rxvt-unicode-256color` is provided by [rxvt-unicode-terminfo](https://archlinux.org/packages/?name=rxvt-unicode-terminfo), which is installed as a dependency of [rxvt-unicode](https://archlinux.org/packages/?name=rxvt-unicode). However, if you log into a server via [SSH](Secure_Shell.md) and run *screen* there, this terminfo file might not be available on the server. In this case it is recommended to copy `/usr/share/terminfo/r/rxvt-unicode-256color` on the server, it can be saved in `~/.terminfo/`.

As a last resort, try setting [termcapinfo](https://aperiodic.net/screen/commands:termcapinfo) instead:

`~/.screenrc`
```
attrcolor b ".I"    # allow bold colors - necessary for some reason
termcapinfo xterm 'Co#256:AB=\E[48;5;%dm:AF=\E[38;5;%dm'   # tell screen how to set colors. AB = background, AF=foreground
defbce on    # use current bg color for erased chars
```

### Informative statusbar

The default statusbar may be a little lacking. You may find this one more helpful:

`~/.screenrc`
```
truecolor on
hardstatus off
hardstatus alwayslastline '%{#00ff00}[ %H ][%{#ffffff}%= %{7}%?%-Lw%?%{1;0}%{1}(%{15}%n%f%t%?(%u)%?%{1;0}%{1})%{7}%?%+Lw%? %=%{#00ff00}][ %{#00a5ff}%{6}%Y-%m-%d %{#ffffff}%{7}%0c%{#00ff00} ]'
```

statusbar at top:

`~/.screenrc`
```
hardstatus firstline 
```

### Turn welcome message off

`~/.screenrc`
```
startup_message off
```

### Turn your hardstatus line into a dynamic urxvt|xterm|aterm window title

This one is pretty simple; just switch your current `hardstatus` line into a `caption` line with notification, and edit accordingly:

`~/.screenrc`
```
termcapinfo rxvt* 'hs:ts=\E]2;:fs=\007:ds=\E]2;\007'
hardstatus string "screen (%n: %t)"
caption always '%{= 7;0}%Y-%m-%d %c %-Lw%{+b 2;0}[%n %t]%{-}%+Lw%=%{-}'
```

This will give you something like `screen (0 bash)` in the title of your terminal emulator. The caption supplies the date, current time, and colorizes your screen window collection.

### Use X scrolling mechanism

The scroll buffer of GNU Screen can be accessed with `Ctrl+a` `[`. However, this is very inconvenient. To use the scroll bar of e.g. xterm or Konsole, add the following line [\[1\]](https://unix.stackexchange.com/a/505703):

`~/.screenrc`
```
termcapinfo xterm*|rxvt*|kterm*|Eterm* ti@:te@
```

### Attach an existing running program to screen

If you started a program outside Screen, but now you would like it to be inside, you can use **reptyr** to reparent the process from its current TTY to one inside screen.

[Install](Help/Reading.md#installation-of-packages) the [reptyr](https://archlinux.org/packages/?name=reptyr) package.

Get the PID of the process (you can use `ps ax` for that). Now just enter the PID as argument to reptyr inside a screen window.

```
$ reptyr pid
```

### Setting a different bash prompt while in screen

If you want a different bash prompt when in a screen session, add the following to your `.bashrc`[\[2\]](https://serverfault.com/questions/257975/how-to-check-if-im-in-screen-session):

```
if [ -z $STY ]
then
        PS1="YOUR REGULAR PROMPT"
else  
        PS1="YOUR SCREEN PROMPT"
fi
```

### Turn off visual bell

With this setting, Screen will not make an ugly screen flash instead of a bell sound.

`~/.screenrc`
```
vbell off
```

### Getting rid of the vertical and horizontal bars

To get rid of the vertical bars:

`$ ~/.screenrc`
```
rendition so =00
```

To hide the horizontal bar, set the back and foreground color to default (d) and display a blank (" "):

`~/.screenrc`
```
caption string "%{03} "
```

If this does not work, try `caption string "%{00} "` instead. For the default caption in black and white, use `caption string "%{00}%3n %t"`.

## Troubleshooting

### Fix for residual editor text

When you open a text editor like [nano](Nano.md) in screen and then close it, the text may stay visible in your terminal. To fix this, put the following:

`~/.screenrc`
```
altscreen on
```

### Fix for Name column in windowlist only show "bash"

> **This article or section needs expansion.** **Reason:** Explain what does the command do. (Discuss in [Talk:GNU Screen](https://wiki.archlinux.org/title/Talk:GNU_Screen))

Add following to `~/.screenrc`:

`~/.screenrc`
```
windowlist string "%4n %h%=%f"
```

## See also

- [Wikipedia:GNU Screen](https://en.wikipedia.org/wiki/GNU_Screen)
- [GNU Screen User's Manual](https://www.gnu.org/software/screen/manual/screen.html)
- [Gentoo:Screen](https://wiki.gentoo.org/wiki/Screen)
- [Arch Forums - .screenrc configs with screenshots](https://bbs.archlinux.org/viewtopic.php?id=55618)
- [Arch Forums - Regarding 256 color issue with urxvt](https://bbs.archlinux.org/viewtopic.php?id=50647)
