---
title: "Allow a program to continue after logoff"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Allow_a_program_to_continue_after_logoff"
license: "GFDL-1.3-or-later"
categories: ["System administration"]
revision: 857478
updated: "2025-12-20"
---

# Allow a program to continue after logoff

The [systemd](https://archlinux.org/packages/?name=systemd) package is built not to kill user process on log out by default. See [systemd/User#Kill user processes on logout](Systemd/User.md#kill-user-processes-on-logout).

There are several ways to make a program continue after logoff:

- use the [nohup(1)](https://man.archlinux.org/man/nohup.1) GNU coreutil
- use the `disown` [Bash](Bash.md)/[Zsh](Zsh.md) shell builtin
- use a [terminal multiplexer](Category/Terminal_multiplexers.md), also allowing you to reattach to your detached session.
- use [dtach](https://aur.archlinux.org/packages/dtach/) (AUR)/[abduco](https://archlinux.org/packages/?name=abduco)

## X applications

As [xmove](https://en.wikipedia.org/wiki/xmove) is dead, you probably want to use something else.

### Secondary X server

[Create](Help/Reading.md#append-add-create-edit) a script with this content, and make it [executable](Help/Reading.md#make-executable).

```
#!/bin/sh

if [ $# -eq 0 ] ; then # check to see if arguments are given (color depth)
    a=24        # default color depth
else
    a=$1        # use given argument
fi

if [ $a -ne 8 -a $a -ne 16 -a $a -ne 24 ] ; then
    echo "Invalid color depth. Use 8, 16, or 24."
    exit 1
fi

for display in 0 1 2 3 4 5 ; do
    if [ ! -f "/tmp/.X$display-lock" ] ; then
        exec startx -- :$display -depth $a -quiet
        exit 0
    fi
done

echo "No displays available."
exit 1
```

Executing this little script will start a new X server. Then you can simply start your application and lock the server with `xlock -mode blank` (you need the [xlockmore](https://archlinux.org/packages/?name=xlockmore) package for using [xlock(1)](https://man.archlinux.org/man/xlock.1)).

Do not start your application in the first X server. If it is not already started, start the first and start a second one. Use the second one for your applications.

This is important because some features, like AGP mode, works only on one X server and other users of the computer will be annoyed if those feature will be lacking because you started a X server for your own purposes. So just use the second, the first will be full featured for everyone who need.

### xpra

[Xpra](Xpra.md) allows you to start X programs and leave them running after disconnecting to reconnect again at a later time. It is possible to start X programs on a remote machine, connect to the machine over ssh, disconnect and reconnect again while the programs continue running.

### X2Go

[X2Go](X2Go.md) supports suspending of sessions and reconnecting even from different client. While designed for remote access, it can be used even on localhost.
