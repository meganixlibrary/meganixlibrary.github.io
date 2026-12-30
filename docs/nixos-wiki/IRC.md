---
title: "IRC"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/IRC"
license: "MIT"
updated: "2024-08-01"
revision: 16140
categories: ["Applications", "Server"]
---

# IRC

> **Note:** For the NixOS community chat, see [Get In Touch](Get_In_Touch.md).

From [Wikipedia](https://en.wikipedia.org/wiki/Internet_Relay_Chat):

> Internet Relay Chat (IRC) is an [application layer](https://en.wikipedia.org/wiki/Application_layer) protocol that facilitates communication in the form of text. The chat process works on a [client/server networking model](https://en.wikipedia.org/wiki/Client%E2%80%93server_model).

## Clients

- irssi
- [Quassel](Quassel.md)
- [Weechat](Weechat.md) with the `irc` plugin

## Servers

- IRCd [^cf-1][^cf-2]

## Bouncers

An IRC bouncer stays connected to IRC servers so clients can disconnect without missing messages or losing the session.

- [ZNC](ZNC.md)
- keep a client open in a [tmux](Tmux.md) [^cf-3][^cf-4][^cf-5] session

## Gateways

An IRC gateway recieves messages through other chat networks (e.g. [|XMPP](https://en.wikipedia.org/wiki/XMPP)) and forwards them through IRC.

- [BitlBee](BitlBee.md)

## See Also

[^cf-1]: [`services.ircdHybrid`](https://search.nixos.org/options?show=services.ircdHybrid)
[^cf-2]: [IRCd](https://en.wikipedia.org/wiki/IRCd) on Wikipedia
[^cf-3]: [`programs.tmux`](https://search.nixos.org/options?show=programs.tmux)
[^cf-4]: [tmux](https://en.wikipedia.org/wiki/Tmux)
[^cf-5]: [tmux](https://wiki.archlinux.org/index.php/Tmux) on the ArchWiki
