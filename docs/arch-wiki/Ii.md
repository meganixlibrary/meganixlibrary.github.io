---
title: "ii"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Ii"
license: "GFDL-1.3-or-later"
categories: ["Internet Relay Chat", "Console applications"]
revision: 877027
updated: "2026-05-28"
---

# ii

[IRC it (ii)](https://tools.suckless.org/ii/) is:

a minimalist FIFO and filesystem-based [IRC](https://en.wikipedia.org/wiki/Internet_Relay_Chat) (Internet Relay Chat) client. It creates an IRC directory tree with server, channel and nick name directories. In every directory a FIFO in file and a normal out file is created.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [ii](https://aur.archlinux.org/packages/ii/) (AUR) package.

## Configuration

ii is configured via command line options. The default values are `~/irc` for the main directory, and `$USER` for nickname. These can be changed by passing values to ii when run:

```
-s server
-p port
-u socket (-p option is ignored if this is set)
-i main.directory
-n nickname
-f realname
-k environment.variable 
```

ii uses an environment variable to contain your irc password (i.e., `IIPASS="password"; -k IIPASS`).

## Usage

For a detailed introduction see the [official documentation](https://tools.suckless.org/ii/usage/).

A session manager such as [abduco](Abduco.md) or [tmux](Tmux.md) is recommended. It allows the user to easily disconnect and reconnect to a session.

To start *ii*, run:

```
$ ii
```

See also [ii(1)](https://manpages.debian.org/latest/ii/ii.1.en.html).

### Additional functions

ii serves solely as a client for the server. Additional applications will be needed to both read output and write input to ii. In each subdirectory, there will be an output file, "out" and an input file, "in". At a minimum, the output file can be monitored with:

```
$ tail -f out
```

and the input with:

```
$ echo "command/message" > in
```

Another option that allows for a single command to accept ongoing input is:

```
$ cp /dev/stdin in
```

### Commands

ii commands start with a slash and are case sensitive.

| Command | Description |
|---|---|
| `/a message` | mark as away with optional message |
| `/j #channel password`<br>`/j nickname message` | join a channel with optional password;<br>open a private conversation with user and optional opening message |
| `/l message` | leave channel with optional message |
| `/n nickname` | change nickname |
| `/q message` | quit ii with optional message |
| `/t topic` | set topic of channel |

Everything which is not a command will be posted into the channel or to the server. So if you need `/who` just write `/WHO` as described in [RFC:1459](https://tools.ietf.org/html/rfc1459) to the server in FIFO.

### SSL/TLS encryption

ii does not support the [Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) (TLS), and needs a proxy to connect it to a TLS client. An example of this would be with [stunnel](Stunnel.md):

`/etc/stunnel/stunnel.conf`
```
[irc.libera.chat]
accept = 127.0.0.1:<your-port>
connect = irc.libera.chat:6697
```

Then use `-s localhost` and `-p your-port` for stunnel to redirect ii to secure connection to the server.

Another option is the use of [socat](https://archlinux.org/packages/?name=socat) for a proxy with ii connecting via UNIX stream socket:

```
$ socat UNIX-LISTEN:/tmp/irc.libera.chat OPENSSL:irc.libera.chat:6697
$ ii -s irc.libera.chat -u /tmp/irc.libera.chat
```

## Tips and tricks

### Using sed to edit output

[Sed](Core_utilities.md#essentials) can be used to edit `tail -f` output in ways that make it more readable. Example:

```
#!/bin/sh
tail -n 55 -f out | sed -u '/-\!-.*has/d;
                          s/<MyNick>/\x1b[32m&\x1b[0m/g;
                          s/\(> >\)\( .*\)/\1\x1b[33m\2\x1b[0m/;
                          s/http[^ >)]*/\x1b[31m&\x1b[0m/g;
                          s/[\"\$\`]/\\&/g;
                          s/\(^[0-9]\{10\}\)\( .*\)/date -d@\1 "+%Y.%m.%d %H.%M.%S""\2"/e'
```

In this example, the first part of the sed command hides (deletes from the command output) the join, part and quit; the second one adds green [color control codes](Color_output_in_console.md) around your nickname; the third one does the same for "highlights" in yellow; the fourth with red on URLs; the penultimate prepares the output of the command before the last one substitutes the UNIX epoch timestamps with a human readable date.
