---
title: "Irssi"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Irssi"
license: "GFDL-1.3-or-later"
categories: ["Internet Relay Chat", "Console applications"]
revision: 844005
updated: "2025-08-15"
---

# Irssi

**Related articles**

- [Arch IRC channels](https://wiki.archlinux.org/title/Arch_IRC_channels)
- [/irssi-otr](Irssi/irssi-otr.md)

[Irssi](https://irssi.org/) is a modular, ncurses based [IRC](https://en.wikipedia.org/wiki/Internet_Relay_Chat) (Internet Relay Chat) client. It also supports [SILC](https://en.wikipedia.org/wiki/SILC_%28protocol%29) and [ICB](http://www.icb.net/_jrudd/icb/protocol.html) protocols via plugins.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [irssi](https://archlinux.org/packages/?name=irssi) package.

Several scripts are available in the AUR under [**irssi-script**](https://aur.archlinux.org/packages/?O=0&K=irssi-script), and in the [Irssi script repository](https://scripts.irssi.org/).

## Usage

For a detailed introduction see the [official documentation](https://irssi.org/documentation).

> **Note:** This section assumes you already know the basics of IRC and have used other clients in the past

A [terminal multiplexer](Category/Terminal_multiplexers.md) such as [tmux](Tmux.md) or [GNU Screen](GNU_Screen.md) is recommended. It allows the user to easily disconnect and reconnect to a session, and scripts such as [nicklist.pl](https://wouter.coekaerts.be/site/irssi/nicklist) depend on a secondary window. To start *irssi*, run:

```
$ irssi
```

See also [irssi(1)](https://man.archlinux.org/man/irssi.1).

### Commands

Irssi commands start with a slash and are case-insensitive. [Tab completion](https://en.wikipedia.org/wiki/Command-line_completion) is supported. You can find out about them with the built-in `/help` pages, which are also [available online](https://irssi.org/documentation/help/).

| Command | Description |
|---|---|
| [/help](https://irssi.org/documentation/help/help/) | List all commands or describe a given command. |
| [/network](https://irssi.org/documentation/help/network/) | Manage your IRC networks. |
| [/server](https://irssi.org/documentation/help/server/) | Manage your IRC servers. |
| [/connect](https://irssi.org/documentation/help/connect/) | Connect to a server or network. |
| [/disconnect](https://irssi.org/documentation/help/disconnect/) | Closes the current connection to a server. |
| `ALT+(1-0,q-p,etc)` | Changes the currently active window. `Ctrl+n` cycles to the next window, `Ctrl+p` to the previous window. |
| [/window](https://irssi.org/documentation/help/window/) | Manage your irssi windows. |
| [/layout](https://irssi.org/documentation/help/layout/) | Save or delete your window configuration. |
| [/statusbar](https://irssi.org/documentation/help/statusbar/) | Manage the statusbars. |
| [/set](https://irssi.org/documentation/help/set/) | View or change settings. |
| [/alias](https://irssi.org/documentation/help/alias/) | Manage your aliases. |

## Configuration

Irssi installs its default configuration to `/etc/irssi.conf`, and copies it to `~/.irssi/config` if not present. The default configuration contains several servers, chatnets, and channels. You can start *irssi* with an alternate configuration file using the `--config` flag.

- You can use `/save` to save your current configuration to the configuration file.
- You can save the location of your currently opened windows by entering `/layout save`

### Authenticating with SASL

Irssi supports the [Simple Authentication and Security Layer](https://en.wikipedia.org/wiki/Simple_Authentication_and_Security_Layer) (SASL).

You can add a network with SASL mechanism as follows:

```
/SERVER ADD -auto -tls -tls_verify -network liberachat -port 6697 irc.libera.chat
/NETWORK ADD -sasl_mechanism PLAIN -sasl_username username -sasl_password password liberachat
```

> **Note:**
> - Make sure to use the correct capitalization for the network name.
> - First command line is for adding server with [#TLS Connection](Irssi.md#tls-connection)
> - If you have an existing network, then type second command line only.
> - If your password contains `$`, you have to prefix it with another `$` for *irssi* to properly parse it.

Restart Irssi, connect network and look for *SASL authentication succeeded*.

### Automatically connect to #archlinux on startup

Start Irssi and then type the following in it:

```
/server add -auto -network liberachat irc.libera.chat
```

`liberachat` can be substituted for any preferred word, such as the common abbreviation `lc`.

Ensure [SASL](Irssi.md#authenticating-with-sasl) is configured correctly. You may use NickServ manually with `-autosendcmd` instead of SASL, but this causes a race condition when automatically joining channels. If desired, authenticate using SSL certificates, instead of passwords with NickServ.

```
/channel add -auto #archlinux liberachat
/channel add -auto #archlinux-offtopic liberachat
```

### TLS Connection

#### Client certificates

Libera Chat and OFTC support authentication using TLS certificates, providing an alternative to passwords. Follow their own guides on using CertFP: [Libera.chat](https://libera.chat/guides/certfp), [OFTC](https://www.oftc.net/NickServ/CertFP/). The instructions below are for a more general case and may not reflect practices suggested by these IRC networks.

##### General instructions

To create a password-less certificate that is valid for 730 days (when requested to enter details like state or even Common Name (CN), you can fill anything you want):

```
$ openssl req -newkey rsa:4096 -days 730 -x509 -keyout irssi.key -out irssi.crt -nodes 
$ cat irssi.crt irssi.key > ~/.irssi/irssi.pem
$ chmod 600 ~/.irssi/irssi.pem
$ rm irssi.crt irssi.key
```

Next, find out the corresponding fingerprint:

```
$ openssl x509 -sha512 -fingerprint -noout -in ~/.irssi/irssi.pem | sed -e 's/^.*=//;s/://g;y/ABCDEF/abcdef/'
```

This will write the SHA512 fingerprint to stdout. If you need the SHA1 fingerprint, replace `-sha512` with `-sha1`. The sed command is there to format the fingerprint correctly by removing unwanted text and characters.

Copy the fingerprint string as you will register it in Irssi shortly.

In *irssi*, disconnect from the network and add the client certificate and keys. Omit the `-ssl_pass` option if your certificate was built without a password:

```
/disconnect liberachat
/server add -ssl_cert ~/.irssi/irssi.pem  -ssl_pass irssi.pem_password -network liberachat irc.libera.chat 6697
```

Now connect (not `/reconnect`) and register your fingerprint

```
/connect liberachat
/msg NickServ identify YOUR_PASSWORD
/msg NickServ cert add YOUR_FINGERPRINT
```

At this point, you can remove your password from the configuration file (if you saved it in there) and save your configuration with:

```
/save
```

### Automatic logging

```
/SET autolog ON
/save
```

### Hide joins, parts, and quits

In order to ignore showing of joining, leaving and quiting of users for all channels type the following in *irssi*:

```
/ignore * joins parts quits
```

See [smartfilter](https://github.com/lifeforms/irssi-smartfilter) to restrict join messages to active users.

### Mouse scrolling

To enable the mouse, type the following in *irssi*:

```
/run scriptassist
/script install mouse.pl
```

You may need to install [perl-lwp-protocol-https](https://archlinux.org/packages/?name=perl-lwp-protocol-https) for the above to work.

To permanently enable it at startup:

```
/script autorun mouse.pl
```

If the above does not work, you can manually load scripts from `~/.irssi/scripts` or `~/.irssi/scripts/autorun` with the following:

```
/script load mouse.pl
```

## Tips and tricks

### HTTP Proxy

To use *irssi* behind a HTTP proxy, the following commands are required:

```
/SET use_proxy ON
/SET proxy_address <Proxy host address>
/SET proxy_port <Proxy port>
/SET -clear proxy_string
/SET proxy_string_after conn %s %d
/EVAL SET proxy_string CONNECT %s:%d HTTP/1.0\n\n
```

*irssi* should then alter its configuration file correspondingly; if the proxy is not required, just set use_proxy to OFF.

Should the proxy require a password, try:

```
/SET proxy_password your_pass
```

Otherwise:

```
/SET -clear proxy_password
```

> **Note:** SSL behind a proxy will fail with these settings.

### Irssi with nicklist in tmux

The *irssi* plugin '[nicklist](https://scripts.irssi.org/scripts/nicklist.pl)' offers to add a pane listing the users on the channel currently viewed. It has two methods to do this:

- **screen**, which simply adds the list to the right of *irssi*, but brings the disadvantage that the entire window gets redrawn every time *irssi* prints a line.

- **fifo**, which like the name suggests writes the list into a fifo that can then be continuously read with e. g. `cat ~/.irssi/nicklistfifo`.

nicklist will use the more efficient *fifo* with:

```
/NICKLIST FIFO
```

This fifo can be used in a [tmux](Tmux.md) window split vertically with *irssi* in its left pane and the *cat* from above in a small one in its right. Since the pane is dependent on its creating tmux session's geometry, a subsequent session with a different one needs to recreate it (which also implies a switch in *irssi* windows to refill the fifo).

E.g., the following script first checks for a running *irssi*, presumed to have been run by a previous execution of itself. Unless found it creates a new tmux session, a window named after and running *irssi* and then the pane with *cat*. If however *irssi* was found it merely attaches to the session and recreates the *cat* pane.

```
#!/bin/sh

T3=$(pgrep -u "$USER" -x irssi)

irssi_nickpane() {
    tmux setw main-pane-width $(( $(tput cols) - 21));
    tmux splitw -v "cat ~/.irssi/nicklistfifo";
    tmux selectl main-vertical;
    tmux selectw -t irssi;
    tmux selectp -t 0;
}

irssi_repair() {
    tmux selectw -t irssi
    [ "$(tmux lsp | wc -l)" -gt 1 ] && tmux killp -a -t 0
    irssi_nickpane
}

if [ -z "$T3" ]; then
    tmux new-session -d -s main;
    tmux new-window -t main -n irssi irssi;
    irssi_nickpane ;
fi
    tmux attach-session -d -t main;
    irssi_repair ;
exit 0
```

> **Tip:** Instead of doing all this work, [this plugin](http://anti.teamidiot.de/static/nei/*/Code/Irssi/tmux-nicklist-portable.pl) does all the work needed for a nice nicklist inside tmux.

### Virtual hostname (vhost)

A vhost can be used to change your hostname when connected to an IRC-server, commonly viewed when joining/parting or doing a whois. This is most commonly done on a server that has a static IP address. Without a vhost it would commonly look like so when doing a 'whois':

```
nick@123.456.78.90.isp.com
```

The result of a successful vhost could be like so if you have the domain example.com available:

```
nick@example.com
```

Keep in mind that not every IRC-server supports the use of vhost. This might be individually set between the servers and not the network, so if you are experiencing issues with one server try another on the same network.

#### Required preconfigurations

Irssi supports using a vhost as long as the required configurations has been set. This includes especially that your host supports [reverse DNS lookup (rDNS)](https://en.wikipedia.org/wiki/Reverse_DNS_lookup) using [pointer record (PTR)](https://en.wikipedia.org/wiki/List_of_DNS_record_types). Additionally you should add an appropriate line to your `/etc/hosts` file.

To see if this is working, test with the [host(1)](https://man.archlinux.org/man/host.1) DNS lookup utility included in [bind](https://archlinux.org/packages/?name=bind) like so (where *ip* is a normal IPv4 address):

```
$ host ip
```

If this returns something in the lines of this then you know that your rDNS is working.

```
ip.in-addr.arpa domain name pointer example.com
```

#### Enabling the vhost

There are a couple of ways to connect to a server with a given hostname. One is using the 'server' command with a -host argument like so:

```
/server -host example.com irc.libera.chat
```

Another way would be to set your hostname (vhost) with the 'set' command which will save your hostname to `~/.irssi/config`:

```
/set hostname example.com
/save
/server irc.libera.chat
```

## See also

- [Official website](https://irssi.org/)
- [Official Irssi script repository](https://scripts.irssi.org/)
- [Setting up Irssi](https://linuxtidbits.wordpress.com/2008/01/09/setting-up-irssi/)
- [Guide to efficiently using Irssi and screen](https://quadpoint.org/articles/irssi/) by Matt Sparks
- [IRC notifications with dzen2](http://jasonwryan.com/blog/2011/11/07/irc-dzen/) by Jason Ryan
- [Irssi’s /channel, /network, /server and /connect – What it means](https://pthree.org/2010/02/02/irssis-channel-network-server-and-connect-what-it-means/) by Aaron Toponce
- [awesome Wiki Irssi tips](https://web.archive.org/web/20160227121906/http://awesome.naquadah.org/wiki/Irssi_tips) (Wayback Machine)
- [irssi systemd unit GitHub gist](https://gist.github.com/drye/5520101)
