---
title: "WeeChat"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/WeeChat"
license: "GFDL-1.3-or-later"
categories: ["Internet Relay Chat", "Console applications"]
revision: 889050
updated: "2026-10-29"
---

# WeeChat

[WeeChat](https://weechat.org/) is a highly extendable and feature rich [IRC](https://en.wikipedia.org/wiki/Internet_Relay_Chat) client.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [weechat](https://archlinux.org/packages/?name=weechat) package.

## Usage

WeeChat provides two executables:

- [weechat(1)](https://man.archlinux.org/man/weechat.1), the curses interface;
- [weechat-headless(1)](https://man.archlinux.org/man/weechat-headless.1), the headless version.

Read the [quick start guide](https://weechat.org/files/doc/stable/weechat_quickstart.en.html). For details consult the [user's guide](https://weechat.org/files/doc/stable/weechat_user.en.html).

## Configuration

By default WeeChat stores its configuration files in [XDG directories](XDG_Base_Directory.md). Editing these files directly is not recommended because WeeChat may write them at any time.[\[1\]](https://www.weechat.org/files/doc/stable/weechat_user.en.html#files_and_directories)

Instead you should use the [/set command](https://weechat.org/files/doc/devel/weechat_user.en.html#command_weechat_set). You can get a list of all configurable options by running `/set` in the WeeChat buffer window. Since there are nearly 600 default configurable options, you can search through them with a wildcard syntax: `/set irc.server.*` or `/set *server*` as an example. You can get help on each option with the `/help` command:

```
/help irc.server.libera.autoconnect
```

> **Tip:** In case you want to put all configuration files in single directory (like in your `~/.weechat`), use this option: `$ weechat -d $HOME/.weechat` or set the environment variable `WEECHAT_HOME`.

## Connecting to a server

You can connect to a IRC server by adding it and then using `/connect`:

```
/server add libera irc.libera.chat/6697
/connect libera
```

See the WeeChat documentation and `/help server` for more information.

> **Note:** Temporary server connection with `/connect`, without previously adding the server is not allowed.

## Configuring TLS

Many IRC servers, including [Libera.Chat](https://libera.chat/) where the [Arch IRC channels](https://wiki.archlinux.org/title/Arch_IRC_channels) are, support TLS.

If you are making a server with `/server`, add the TLS port (usually 6697) and `-tls` to the end of the line. For example:

```
/server add libera irc.libera.chat/6697 -tls
```

## Tips and tricks

### Upgrading

WeeChat can be upgraded without disconnecting from the IRC servers (plaintext connections only):

```
/upgrade
```

This will load the new WeeChat binary and reload the current configuration.

### Aliases

Aliases can be created to simplify commonly executed commands. A nice example is Wraithan's **smart filter** alias:

First, we need to enable smart filters:

```
/set irc.look.smart_filter "on"
```

Next, we will create the "sfilter" alias:

```
/alias add sfilter filter add irc_smart_$server_$channel irc.$server.$channel irc_smart_filter *
```

We can now type

```
/sfilter
```

in any buffer, and the smart filter will only be enabled for that buffer.

The following alias will remove a previously enabled smart filter in the current buffer. Add the alias:

```
/alias add rmsfilter filter del irc_smart_$server_$channel
```

and execute it by

```
/rmsfilter
```

### Exec command

A plugin called "exec" is available, with the command `/exec`. It will execute external command and can display output to the current buffer with the `-o` option or locally (default).

### Key bindings

See `/help key`.

Example that adds basic irssi style window scrolling:

```
/key bind meta-p /window page_up
/key bind meta-n /window page_down
```

### SSH connection lost when idle

If you are connecting to your WeeChat through a remote shell using SSH, for example running it in [GNU Screen](GNU_Screen.md) or [tmux](Tmux.md) you might experience getting disconnected after a while when idle. There are multiple factors in play why this might happen, but the easiest way to change this is to force the connection to be kept alive by appending this to your SSH-configuration on the remote shell.

This has nothing to do with WeeChat itself, but losing connection when idle will not happen with its alternative [irssi](Irssi.md) by default, and thus is a common situation for those converting to WeeChat.

`# /etc/ssh/sshd_config`
```
ClientAliveInterval 300
```

Or have a look at [Mosh](https://mosh.org).

### Emojis

Emojis are part of Unicode set. Requirements for emojis:

- terminal emulator must support Unicode and emojis subset.
- font used in terminal emulator must support emojis subset.

Incomplete list of terminals with emojis support:

- [alacritty](Alacritty.md)
- [foot](Foot.md)
- [kitty](Kitty.md)
- [rxvt-unicode](Rxvt-unicode.md)
- [xfce4-terminal](https://archlinux.org/packages/?name=xfce4-terminal)

### Mouse support

A terminal emulator will pass through mouse scroll events and weechat will [scroll-in areas](https://weechat.org/files/doc/stable/weechat_user.en.html#screen_layout)

- chat area
- nicklist bar

#### Mouse in tmux

When running in [tmux](Tmux.md) turn on mouse support in `~/.tmux.conf`:

```
set -g mouse on
```

### Matrix

The [weechat-matrix](https://aur.archlinux.org/packages/weechat-matrix/) (AUR) script allows you to connect to [Matrix](Matrix.md) servers. Install it, then:

1. run `/script load weechat-matrix.py` inside Weechat,
2. [configure weechat-matrix](https://github.com/poljar/weechat-matrix#configuration), and
3. use the `/join` command inside a Matrix buffer to join Matrix channels, e.g. `/join #archlinux:archlinux.org`.

To load the script automatically during WeeChat startup, run:

```
$ mkdir -p ~/.local/share/weechat/python/autoload
$ ln -s /usr/share/weechat/python/weechat-matrix.py -t ~/.local/share/weechat/python/autoload
```

### Slack

There is a native client for slack: [wee-slack](https://github.com/rawdigits/wee-slack)

### XMPP

The [xepher](https://aur.archlinux.org/packages/xepher/) (AUR) plugin adds XMPP. It installs `xmpp.so` into `/usr/lib/weechat/plugins/`, which WeeChat loads on startup. In a running session:

```
/plugin load xmpp
```

Then add an account:

```
/account add work user@example.com
/account connect work
```

[xepher-git](https://aur.archlinux.org/packages/xepher-git/) (AUR) tracks the master branch.

### Desktop notifications

To receive desktop notifications for mentions or private messages, the [weechat-notify-send](https://aur.archlinux.org/packages/weechat-notify-send/) (AUR) script by Petr Zemek can be [installed](Help/Reading.md#installation-of-packages).

The script uses [libnotify](Desktop_notifications.md#libnotify) and is known to work with both KDE and Gnome.

Another alternative with the built-in `trigger` plugin is to set a value for `trigger.trigger.beep.command`.

```
/set trigger.trigger.beep.command "/print -beep;/exec -bg notify-send -i '/usr/share/icons/hicolor/32x32/apps/weechat.png' 'IRC Notification' "${tg_tag_nick}: ${tg_message_nocolor}""
```

### Mobile device notifications

To receive notifications for mentions or private messages to an Android mobile device, you can use the [IrssiNotifier](https://irssinotifier.appspot.com/) port to WeeChat from [the official website](https://www.weechat.org/files/scripts/irssinotifier.py). This script requires a Google Account, and a registration step with the service provider to obtain an API key. Then, install the plugin

```
$ cd ~/.local/share/weechat/python
$ curl -O https://www.weechat.org/files/scripts/irssinotifier.py
$ ln -s ../irssinotifier.py autoload/
```

and intialize the API token and end-to-end encryption password in WeeChat

```
/set plugins.var.python.irssinotifier.api_token your-api-token-from-website
/set plugins.var.python.irssinotifier.encryption_password your-password-same-as-in-android-app
/save
```

An alternative that does not require a Google Account is a Ruby script for [NotifyMyAndroid.com](https://www.notifymyandroid.com) from [GitHub](https://github.com/jamtur01/nma-weechat), with a similar installation procedure to the above, but into `~/.local/weechat/ruby`.

### WeeChat relay with a systemd user service

To use your WeeChat instance as a WeeChat relay for other WeeChat clients (not to be confused with the IRC relay feature) you can use the WeeChat relay plugin and either a [systemd user service](Systemd/User.md), if you only want headless operation, or a combination of a systemd user service and [tmux](Tmux.md) to maintain full command line functionality.

Either method involves creating a service file in the directory `~/.config/systemd/user/`

#### tmux method

Due to the incompatibilities between how systemd manages jobs and the client-server behavior of tmux you will want to use the `-L` option to separate your default tmux sessions from the WeeChat one being managed by systemd. If this is the first tmux session started using the default socket then stopping and restarting the WeeChat user service will kill all the sessions connected to the default tmux socket. If the WeeChat tmux session is started after another default tmux session then the WeeChat session will die once systemd moves onto the next service unit. Sequestering the WeeChat tmux server to its own socket forces the expected behaviors when invoking [systemctl](Systemd.md#basic-systemctl-usage). This does however mean that you will not see the WeeChat session when using tmux without using `-L` to select the correct socket.

`~/.config/systemd/user/weechat.service`
```
[Unit]
Description=A WeeChat client and relay service using Tmux
After=network.target

[Service]
Type=forking
RemainAfterExit=yes
ExecStart=/usr/bin/tmux -L weechat new -d -s weechat weechat
ExecStop=/usr/bin/tmux -L weechat kill-session -t weechat

[Install]
WantedBy=default.target
```

Once the service is in place, all you need to do is [start/enable](Help/Reading.md#control-of-systemd-units) the user unit and run `loginctl enable-linger`.

From there you can connect to the tmux session in order to configure the weechat relay plugin:

```
$ tmux -L weechat attach
```

From there you can configure the WeeChat relay plugin with the desired settings on the console: <https://www.weechat.org/files/doc/stable/weechat_user.en.html#relay>

If you want to hide tmux status bar, you can append this option to `ExecStart`:

```
\; set-option status off
```

For displaying 256 colors with the session it may be needed to append this to tmux configuration file:

```
set -g default-terminal tmux-256color
```

#### Headless method

A key difference with this method is that you will either need to start WeeChat normally, configure the relay plugin, stop WeeChat, and then start the service or edit your `relay.conf` file manually while WeeChat is not running and then start your service. Either way you will need to configure your relay settings before starting your *systemd* WeeChat service: <https://www.weechat.org/files/doc/stable/weechat_user.en.html#relay>.

`~/.config/systemd/user/weechat-headless.service`
```
[Unit]
Description=A headless WeeChat client and relay service 
After=network.target

[Service]
Type=forking
ExecStart=/usr/bin/weechat-headless --daemon

[Install]
WantedBy=default.target
```

Once the service is in place, all you need to do is [start/enable](Help/Reading.md#control-of-systemd-units) the user unit and run `loginctl enable-linger`.

Note that we do not need an `ExecStop` defined because *systemd* will automatically track the PID and send the appropriate shutdown signal to the daemon.

Once the user unit is in place, [enable](Help/Reading.md#control-of-systemd-units) it. When you are ready to start your headless relay, [start](Help/Reading.md#control-of-systemd-units) the user unit.

## Troubleshooting

### Errors loading plugins

You may see output like the following in the main window after starting *weechat*:

```
13:26:10 =!= | Error: unable to load plugin "/usr/lib/weechat/plugins/ruby.so": libruby.so.2.4: cannot open shared object file: No such file or directory
13:26:10 =!= | If you're trying to load a script and not a C plugin, try command to load scripts (/perl, /python, ...)
13:26:10 =!= | Error: unable to load plugin "/usr/lib/weechat/plugins/lua.so": liblua.so.5.3: cannot open shared object file: No such file or directory
13:26:10 =!= | If you're trying to load a script and not a C plugin, try command to load scripts (/perl, /python, ...)
13:26:10 =!= | Error: unable to load plugin "/usr/lib/weechat/plugins/aspell.so": libaspell.so.15: cannot open shared object file: No such file or directory
13:26:10 =!= | If you're trying to load a script and not a C plugin, try command to load scripts (/perl, /python, ...)
13:26:10 =!= | Error: unable to load plugin "/usr/lib/weechat/plugins/tcl.so": libtcl8.6.so: cannot open shared object file: No such file or directory
13:26:10 =!= | If you're trying to load a script and not a C plugin, try command to load scripts (/perl, /python, ...)
```

The default configuration for weechat attempts to load all plugins found in `/usr/lib/weechat/plugins` which in this case includes ruby, lua, aspell and tcl. These packages are not required by the weechat package and may not be installed on your machine. There are two options if these errors bother you:

1. [Install](Help/Reading.md#installation-of-packages) [ruby](https://archlinux.org/packages/?name=ruby), [lua](https://archlinux.org/packages/?name=lua), [aspell](https://archlinux.org/packages/?name=aspell) and/or [tcl](https://archlinux.org/packages/?name=tcl).
2. Or, run `/set weechat.plugin.autoload "*,!ruby,!lua,!aspell,!tcl"` which will prevent loading those plugins with a bang (!) prefix.

#### Problem loading multiline.pl

This problem happens with [perl](https://archlinux.org/packages/?name=perl) version >= 5.31.1

The script `multiline.pl` depends on the `Pod::Select` module. However, since [perl](https://archlinux.org/packages/?name=perl) version v5.31.1 `Pod::Select` has been removed.

To fix the problem, install [perl-pod-parser](https://archlinux.org/packages/?name=perl-pod-parser).

## See also

- [Home Page](https://www.weechat.org)
- [WeeChat Documentation](https://www.weechat.org/doc/)
- [WeeChat Scripts](https://www.weechat.org/scripts/)
- [WeeChat Development Blog](https://weechat.org/blog/)

### Guides

- [WeeChat quick start guide](https://weechat.org/files/doc/stable/weechat_quickstart.en.html)
- [FiXato's guide to WeeChat](https://web.archive.org/web/20251114082520/https://guides.fixato.org/weechat/)
- [My WeeChat configuration - r3m](https://gist.github.com/pascalpoitras/8406501)
