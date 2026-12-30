---
title: "Channels"
source: "nix-manual"
url: "https://nix.dev/manual/nix/2.35/command-ref/files/channels.html"
license: "LGPL-2.1-or-later"
nav: "Command Reference > Files > Channels"
---

# Channels

## Channels

A directory containing symlinks to Nix channels, managed by [`nix-channel`](../nix-channel.md):

- `$XDG_STATE_HOME/nix/profiles/channels` for regular users
- `$NIX_STATE_DIR/profiles/per-user/root/channels` for `root`

[`nix-channel`](../nix-channel.md) uses a [profile](profiles.md) to store channels. This profile contains symlinks to the contents of those channels.

## Subscribed channels

The list of subscribed channels is stored in

- `~/.nix-channels`
- `$XDG_STATE_HOME/nix/channels` if [`use-xdg-base-directories`](../conf-file/available-settings/use-xdg-base-directories.md) is set to `true`

in the following format:

```
<url> <name>
...
```
