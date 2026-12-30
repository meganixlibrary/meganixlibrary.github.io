---
title: "Talkd and the talk command"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Talkd_and_the_talk_command"
license: "GFDL-1.3-or-later"
categories: ["System administration"]
revision: 808846
updated: "2024-05-20"
---

# Talkd and the talk command

> **This article or section needs expansion.** **Reason:** Should mention ytalk, too. (Discuss in [Talk:Talkd and the talk command](https://wiki.archlinux.org/title/Talk:Talkd_and_the_talk_command))

The "talk" command allows you to talk to other users on the same system. This was historically useful on UNIX systems, before the popularization of IRC and more recent instant messaging software. It can still be useful for some cases e.g. when multiple users log in via SSH to the same system.

## Installation

The simplest form of talking to other users only requires [installing](Help/Reading.md#installation-of-packages) [inetutils](https://archlinux.org/packages/?name=inetutils), which contains talk and talkd.

Then, [start/enable](Help/Reading.md#control-of-systemd-units) `talk.socket` (the `talk.service` will automatically be started at the first use of *talk*).

Alternatively, the talk daemon can be handled by [xinetd](https://aur.archlinux.org/packages/xinetd/) (AUR), you would then [start](Help/Reading.md#control-of-systemd-units) `xinetd.service`.

## Configuration

Allow write access in your terminal if needed:

```
$ mesg y
```

If you use the xinetd service, configure the entry by editing `/etc/xinetd.d/talk` and setting `disable = no`.

Now [reload](Help/Reading.md#control-of-systemd-units) `xinetd.service`.

## Usage

To test by talking to yourself, you might need to start a [GNU Screen](GNU_Screen.md) session to make yourself show up with *w* and *who*—you need to show up there or talk will not work.

To talk to someone the command is just

```
$ talk username
```

Of course, you can talk to users on another system as well, and optionally specify to which tty you want to talk to:

```
$ talk username@hostname tty
```

"tty" is of the form "tty*XX*", or "pts/*X*".

If the message

```
[Checking for invitation on caller's machine]
```

keeps showing up when you are trying to "talk" on your local machine, "talkd" might not be running correctly. Try manually [start/enable](Help/Reading.md#control-of-systemd-units) `talk.socket` and `talk.service`.
