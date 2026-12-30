---
title: "Herbstluftwm"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Herbstluftwm"
license: "GFDL-1.3-or-later"
categories: ["Tiling window managers"]
revision: 881422
updated: "2026-07-13"
---

# Herbstluftwm

**Related articles**

- [Window manager](Window_manager.md)

[Herbstluftwm](https://herbstluftwm.org) is a manual tiling window manager for X11 using Xlib.

## Installation

[install](Help/Reading.md#installation-of-packages) the [herbstluftwm](https://archlinux.org/packages/?name=herbstluftwm) package.

## Starting

### From tty

Run `herbstluftwm` with [xinit](Xinit.md).

### Display manager

[herbstluftwm](https://archlinux.org/packages/?name=herbstluftwm) includes `herbstluftwm.desktop` as [Xsession](Display_manager.md#session-configuration) which starts the window manager.

### From inside other window manager

If you are already inside a window manager session, you can replace that window manager with herbstluft by running `herbstluftwm --replace`.

## First steps

Read the [herbstluftwm(1)](https://man.archlinux.org/man/herbstluftwm.1) and [herbstclient(1)](https://man.archlinux.org/man/herbstclient.1) man pages, they contain a lot of information from an explanation of the binary tree in which the layout is kept to configuration file options and possible values.

## Configuration

Copy `/etc/xdg/herbstluftwm/autostart` file to `~/.config/herbstluftwm/autostart`. You can edit that file for your needs. Make sure the autostart file is executable, else you will probably end up without keybindings!

The configuration of herbstluftwm can be updated on-the-fly by running `herbstclient reload` (See [#Commands](Herbstluftwm.md#commands)). Autostart is called on each reload, therefore within autostart you typically unmap all existing configuration first.

### Multi-Monitor Support

Herbstluftwm supports multiple monitors as a virtual concept; monitors in herbstluftwm do not have to match the real monitor configuration as reported by xrandr. It brings a lot of flexibility and gives the user more control over their monitor-arrangement. You can use `herbstclient detect_monitors` to automatically adapt to the physical setup. Otherwise, see the manpage on how to add, remove, resize and move monitors. Tags in a multi-monitor set-up are not "owned" by a monitor. This means that when one monitor switches to a tag that is active in another monitor, the two monitors will swap tags.

## Commands

Herbstclient is a very powerful tool, as it provides you with full control over your window manager from the command line.

There is a tab-completion for the parameters for herbstclient. Try `herbstclient list_commands` to show all parameters.

Right now there is no error message if you use wrong parameters on a command, but only a non-zero return value. If you do not show the return value of a command anyway (e.g. in your $SHELL-prompt), you might want to `echo $?` to find the return value of the last command.

## Scripts and hooks

The main way to control herbstluftwm is though commands to herbstclient. Since herbstclient can be called from any script, you have great flexibility in controlling herbstluftwm this way. Furthermore, you can listen to window management events and react to them accordingly.

Herbstluftwm includes a number of example scripts: `/usr/share/doc/herbstluftwm/examples/` or <https://github.com/herbstluftwm/herbstluftwm/tree/master/scripts>

### Script to switch to the next empty tag

The following python script allows you to switch to the (next or previous) (full or empty) tag. Call it with the arguments (+1 or -1) and (full or empty). For example, if you save the script to herbst-move.py, then

```
python3 herbst-move.py +1 full
```

will move you to the next full tag. I use the following key bindings.

```
hc keybind $Mod-Left  spawn herbst-move.py -1 empty
hc keybind $Mod-Right spawn herbst-move.py +1 empty
hc keybind $Mod-Up spawn herbst-move.py -1 full
hc keybind $Mod-Down spawn herbst-move.py +1 full
```

And here is the script.

```
#!/usr/bin/env python3
def run(*cmd):
    from subprocess import Popen, PIPE
    proc = Popen(cmd, shell=False, stderr=PIPE, stdout=PIPE)
    return proc.stdout.read()

import sys
tag_offset, mode = sys.argv[1:]
tag_offset = int(tag_offset)
if mode == 'full':
    ch = {'.'}
elif mode == 'empty':
    ch = {':', '!'}
else:
    raise Exception('Unknown type ' + mode)
tag_list = run('herbstclient', 'tag_status', '0').strip().decode('ascii').split('\t')
tag_curr = int(run('herbstclient', 'attr', 'tags.focus.index').strip())
tag_next = (tag_curr + tag_offset) % len(tag_list)
while (tag_next != tag_curr) and (tag_list[tag_next][0] in ch):
    tag_next = (tag_next + tag_offset) % len(tag_list)
if tag_next != tag_curr:
    run('herbstclient', 'use_index', str(tag_next))
```

### Script to cycle though paddings (or other settings)

Here is a ruby script to cycle through a set of paddings, although you can modify it to cycle though any collection of settings. The script knows the previous layout by looking for the presence of two dummy files in /tmp.

```
#!/usr/bin/ruby

file1 = "/tmp/herbst-padding-1"
file2 = "/tmp/herbst-padding-2"

pad1 = 'pad 0 0 0 0 0'
pad2 = 'pad 0 0 20 0 200'
pad3 = 'pad 0 0 0 0 150'

files = [file1, file2].map{|f| File.exist? File.expand_path(f)}

if files == [false, false]  # 0 files
  system "herbstclient #{pad2}"
  system "touch #{file1}"
elsif files == [true, false]  # 1 file
  system "herbstclient #{pad1}"
  system "touch #{file2}"
else           # 2 files
  system "herbstclient #{pad3}"
  system "rm #{file1} #{file2}"
end
```

### Script to change decoration per-tag

The following Perl script demonstrates how to use hooks to react to window management events. It can be called in autostart (with backgrounding).

```
#!/usr/bin/perl
# This script watches for tag changes and gives visual feedback

use strict;
use warnings;

## Configuration (fill with your tag names)
my %colors = (
	main => '#DD0000',
	devel => '#13B8E0',
	write => '#96E013',
	admin => '#C713E0'
);

## Apply tag color
# Right now we change the active window's border color to the tag's color.
sub redecorate
{
	my ($foo, $activity) = @_;
	system("herbstclient", "set", "window_border_active_color",
		"$colors{$activity}");
}

## main routine
use v5.20;

# set up a pipe for reading hooks
open my $HOOKS, "-|", "herbstclient -i '(tag_changed|reload)'"
	or die "can't fork: $!";
# process incoming messages
OUTER:
while (<$HOOKS>) {
	chomp;
	for ($_) {
		redecorate(split(/\t/)) when /^tag_changed/;
		last OUTER when /^reload/; # quit on reload
	}
}
close $HOOKS or die "unfinished love story: $! $?"; # happens on hlwm crash
```

## Troubleshooting

- After installing, `$mod+enter` keybind does not start a terminal: the herbstluftwm autostart configuration file uses the xterm terminal by default. Make sure [xterm](https://archlinux.org/packages/?name=xterm) is [installed](Help/Reading.md#installation-of-packages) or edit the autostart file to use a different terminal.
- To log out of herbstluftwm, use the command `herbstclient quit` or the default keybind of `$mod+shift-q`

## See also

- [The herbstluftwm homepage](https://herbstluftwm.org)
- [Arch Linux BBS thread](https://bbs.archlinux.org/viewtopic.php?id=128646)
- `/usr/share/doc/herbstluftwm/examples/` - various scripts
- `/usr/share/doc/herbstluftwm/BUGS` - bugs
- [A herbstluftwm thread on the CrunchBang Forums](https://crunchbang.org/forums/viewtopic.php?pid=204358%23p204358#p204358k)
- **Screenshots and configuration files:** [on Arch Linux Forum](https://bbs.archlinux.org/viewtopic.php?id=133557)
- `#herbstluftwm` - IRC channel at irc.libera.chat
- [User git repository #1](https://github.com/ypnos/hlwm) with autostart written in Perl and a few custom scripts
- [User git repository #2](https://github.com/ylixir/hlwm-config) with autostart and panel written in Python
- [Github Discussions](https://github.com/herbstluftwm/herbstluftwm/discussions)
- [Herbstluftwm Subreddit](https://www.reddit.com/r/herbstluftwm/)
