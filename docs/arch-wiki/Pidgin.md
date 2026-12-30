---
title: "Pidgin"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Pidgin"
license: "GFDL-1.3-or-later"
categories: ["Internet Relay Chat", "XMPP"]
revision: 870939
updated: "2026-04-11"
---

# Pidgin

[Pidgin](https://www.pidgin.im/) is a chat program which lets you log into accounts on multiple chat networks simultaneously. It is compatible with Jabber/XMPP, Bonjour, Gadu-Gadu, IRC, Novell GroupWise Messenger, Lotus Sametime, SILC, SIMPLE, and Zephyr, and many more chat networks with plugins.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [pidgin](https://aur.archlinux.org/packages/pidgin/) (AUR) package. A notable variant is [pidgin-mini](https://aur.archlinux.org/packages/pidgin-mini/) (AUR).

You may also want to install additional plugins from the [purple-plugin-pack](https://aur.archlinux.org/packages/purple-plugin-pack/) (AUR) and [pidgin-plugin-pack](https://aur.archlinux.org/packages/pidgin-plugin-pack/) (AUR).

## Spellcheck

The [aspell](https://archlinux.org/packages/?name=aspell) package will be installed as a dependency, but to prevent all of your text from showing up as incorrect you will need to install an aspell dictionary. See the [aspell](Language_checking.md#spell-checkers) article.

> **Note:** The **switch spell** plugin is included in the [purple-plugin-pack](https://aur.archlinux.org/packages/purple-plugin-pack/) (AUR). It allows you to switch between multiple languages.

## Services

### AIM plugin

Pidgin no longer has out-of-the-box support for AOL Instant Messenger (AIM) as of version 2.14.3. However, there is a [plugin](https://github.com/Animadoria/oscar-prpl) available on GitHub that may be compiled and installed for use with unofficial AIM-based servers like [AIM Phoenix](https://phoenixim.ddns.net/).

### Windows Live Messenger/MSN Messenger plugin

Pidgin no longer has out-of-the-box support for Windows Live Messenger (WLM) as of version 2.12.0. However, there are multiple plugins available that may be compiled and installed for use with unofficial WLM-based servers like [CrossTalk](https://crosstalk.im) and [Escargot](https://escargot.chat). A few notable plugins are [HIDEN's fork of msn-pecan](https://git.hiden.cc/CrossTalk/msn-pecan) and [Animadoria's fork of msn-pecan](https://github.com/Animadoria/msn-pecan).

### Discord plugin

> **Warning:** There is currently an open [GitHub issue](https://github.com/EionRobb/purple-discord/issues/410) regarding temporary IP bans after using `purple-discord`. This can be avoided by disabling the *Fetch unread chat messages when account connects* option in the *Advanced* tab while adding your account.

Install the [purple-discord-git](https://aur.archlinux.org/packages/purple-discord-git/) (AUR) package.

Then add a new account, select Discord as the protocol, enter your Discord login e-mail address and its password.

### IRC

This is a small tutorial for connecting to the [Libera Chat](https://libera.chat/) network. It works for other IRC networks as long as you substitute the port numbers and other specific settings.

Go to *Accounts > Manage Accounts > Add*. Fill/select the following options:

```
Protocol: IRC
Username: your nick
```

> **Note:** You need a registered account to be able to join any [Arch IRC channels](https://wiki.archlinux.org/title/Arch_IRC_channels). In order to register your nick, see <https://libera.chat/guides/registration>.

Now go to *Buddies > New instant message* (or hit `Ctrl+m`), fill 'libera.chat' in the textbox and *username*@irc.libera.chat, then click 'Ok'. Type:

```
/join #archlinux
```

The channel can be substituted with any other channel.

This final step will add your channel to 'Buddies': go to *Buddies > Add chat*, fill the correct channel in the textbox named channel (#archlinux).

### Sametime protocol

[Install](Help/Reading.md#installation-of-packages) the [libpurple-meanwhile](https://aur.archlinux.org/packages/libpurple-meanwhile/) (AUR) package. The 'Sametime' protocol will be available when creating an account.

### Slack plugin

Install the [slack-libpurple-git](https://aur.archlinux.org/packages/slack-libpurple-git/) (AUR) package.

### Rocket.Chat plugin

Install the [purple-rocketchat-git](https://aur.archlinux.org/packages/purple-rocketchat-git/) (AUR) package.

### Telegram plugin

Install the [telegram-tdlib-purple-git](https://aur.archlinux.org/packages/telegram-tdlib-purple-git/) (AUR) or [telegram-purple-git](https://aur.archlinux.org/packages/telegram-purple-git/) (AUR) package.

Enter your Telegram phone number when creating the account, after which you will receive an SMS text message with a confirmation code, which you will have to enter to authorize your Telegram protocol account on Pidgin.

### XMPP

Pidgin has out-of-the-box support for the XMPP/Jabber chat protocol. Some additional plugins exist for support of XMPP extensions such as OMEMO ([libpurple-lurch](https://aur.archlinux.org/packages/libpurple-lurch/) (AUR)) or Message Carbons ([libpurple-carbons](https://aur.archlinux.org/packages/libpurple-carbons/) (AUR)).

### WhatsApp plugin

The [purple-gowhatsapp](https://aur.archlinux.org/packages/purple-gowhatsapp/) (AUR) package provides support for WhatsAppWeb.

## Security

Pidgin uses Libpurple 2 which stores passwords unencrypted (in plaintext) in $HOME/.purple/account.xml, see [\[1\]](https://developer.pidgin.im/wiki/PlainTextPasswords). You can store them in a keyring by using a plugin like:

- [purple-gnome-keyring](https://aur.archlinux.org/packages/purple-gnome-keyring/) (AUR)
- [pidgin-kwallet](https://aur.archlinux.org/packages/pidgin-kwallet/) (AUR)

## Privacy

Pidgin has some privacy rules set by default. Namely, the whole world cannot send you messages; only your contacts or people selected from a list. Adjust this, and other settings in *Tools > Privacy*.

### Pidgin-OTR

This is a plugin that brings Off-The-Record (OTR) messaging to Pidgin. OTR is a cryptographic protocol that will encrypt your instant messages.

First you need to install [pidgin-otr](https://aur.archlinux.org/packages/pidgin-otr/) (AUR). Once this has been done, OTR has been added to Pidgin.

1. To enable OTR, start Pidgin and go to *Tools > Plugins* or press `Ctrl+u`. Scroll down to the entry entitled "Off-The-Record Messaging". If the checkbox beside it is not checked, check it.
2. Next, click on the plugin entry and select "Configure plugin" at the bottom. Select which account you wish to generate a key for, then click "Generate". You will have now generated a private key. If you are not sure what the other options do, leave them, the default options will work fine.
3. The next step is to contact a buddy who also has OTR installed. In the chat window, a new icon should appear to the top right of your text input box. Click on it, and select "Start private conversation". This will start an 'Unverified' session. Unverified sessions are encrypted, but not verified - that is, you have started a private conversation with someone using your buddy's account who has OTR, but who might not be your buddy. The steps for verification of a buddy are beyond the scope of this section; however, they might be added in the future.

### Pidgin-Encryption

[pidgin-encryption](https://aur.archlinux.org/packages/pidgin-encryption/) (AUR) transparently encrypts your instant messages with RSA encryption. Easy-to-use, but very secure.

You can enable it the same way as Pidgin-OTR.

Now you can open conversation window and new icon should appear beside menu. Press it to enable or disable encryption. Also if you want to make encryption enabled by default right-click on a buddy's name (in your buddy list), and select Turn Auto-Encrypt On. Now, whenever a new conversation window for that buddy is opened, encryption will start out as enabled.

### Pidgin-GPG

Pidgin-GPG transparently encrypt conversations using GPG, and taking advantage of all the features of a pre-existing WoT.

The plugin is available on AUR as [pidgin-gpg-git](https://aur.archlinux.org/packages/pidgin-gpg-git/) (AUR). It can be enabled the same way as the previously mentioned ones.

## Other packages

Arch has other Pidgin-related packages. Here are the most popular (for a thorough list, search the AUR):

- [pidgin-libnotify](https://aur.archlinux.org/packages/pidgin-libnotify/) (AUR) - Libnotify support, for theme-consistent notifications
- [pidgin-latex](https://aur.archlinux.org/packages/pidgin-latex/) (AUR) - A small latex plugin for pidgin. Put math between $$ and have it rendered (recepient also needs to have this installed)

## Auto logout on suspend

If you suspend your computer pidgin seems to stay connected for about 15 minutes. To prevent message loss, it is needed to set your status offline before suspending or hibernating. The status message will not be changed.

Therefore create a new systemd unit `pidgin-suspend` in `/etc/systemd/system` Take the following snippet and replace *myuser* with your user.

```
[Unit]
Description=Suspend Pidgin
Before=sleep.target
StopWhenUnneeded=yes

[Service]
Type=oneshot
User=myuser
RemainAfterExit=yes
Environment=DISPLAY=:0
ExecStart=-/usr/bin/purple-remote setstatus?status=offline
ExecStop=-/usr/bin/purple-remote setstatus?status=available

[Install]
WantedBy=sleep.target
```

## Minimize to tray

To make use of the [Xfce](Xfce.md) system tray go to preferences and enable the system tray in the section "Interface". You can now close the main window and run pidgin minimized. You will also be able to see message notifications in the tray.

## Backup

Save `~/.purple` to backup all message logs, accounts and other application data.

## Troubleshooting

### Version Match for Sametime

There was an issue if you would connect to the Sametime via Pidgin, it prompt "Version Match". A potential solution on the client side is to fake the version in accounts.xml. Insert/change the lines:

`accounts.xml`
```
<setting name='fake_client_id' type='bool'>1</setting>
<setting name='client_minor' type='int'>8511</setting>
```

in the \<settings> section of Sametime account in accounts.xml which is located in $HOME/.purple/ folder.

### Browser error

If clicking a link within Pidgin creates an error message about trying to use 'sensible-browser' to open a link, try editing `~/.purple/prefs.xml`. Find the line referencing 'sensible-browser' and change it to this:

```
<pref name='command' type='path' value='firefox'/>
```

This example assumes you use [Firefox](Firefox.md).

As an alternative if the method above does not work you can set the desired browser in the pidgin preferences in the section "Browser".

## See also

- [Using Pidgin](https://developer.pidgin.im/wiki/Using%20Pidgin)
- [Wikipedia:Pidgin\_(software)](https://en.wikipedia.org/wiki/Pidgin_%28software%29)
- [History import Kopete to Pidgin](http://lukav.com/wordpress/2008/03/30/history-import-kopete-to-pidgin)
- [Connecting to HipChat using Pidgin](https://confluence.atlassian.com/hipchatkb/connecting-to-hipchat-using-pidgin-751436267.html)
- [finch](https://aur.archlinux.org/packages/finch/) (AUR), a console based libpurple client, essentially Pidgin in a terminal
