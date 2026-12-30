---
title: "Himitsu"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Himitsu"
license: "GFDL-1.3-or-later"
categories: ["Password managers"]
revision: 878700
updated: "2026-06-09"
---

# Himitsu

[Himitsu](https://himitsustore.org/) is a secure secret storage system for Unix-like systems. It is extensible and suitable for storing passwords, private keys, logins, etc.

Himitsu secrets are stored in a arbitrary key/value store, accessible via a [daemon](Systemd.md). Himitsu also provides a command-line interface and query language for the store. Himitsu is designed for various integrations and frontends, including the graphical [himitsu-keyring](https://git.sr.ht/~martijnbraam/keyring) application.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [himitsu](https://aur.archlinux.org/packages/himitsu/) (AUR) package.

You will also need a Himitsu prompter: [hiprompt-gtk-py](https://aur.archlinux.org/packages/hiprompt-gtk-py/) (AUR).

## Configuration

The [himitsu(7)](https://himitsustore.org/docs/himitsu.7.html) man page is worth reading. The following is a guide specific to an Arch Linux installation of [himitsu](https://aur.archlinux.org/packages/himitsu/) (AUR).

Firstly, you will need a himitsu secstore (secrets store) and some basic configuration. Initialize these with [himitsu-store(1)](https://himitsustore.org/docs/himitsu-store.1.html).

```
$ himitsu-store -i
```

You will then need to configure Himitsu to use your prompter of choice. Edit the [himitsu.ini(5)](https://himitsustore.org/docs/himitsu.ini.5.html) config file. For example, for [hiprompt-gtk-py](https://aur.archlinux.org/packages/hiprompt-gtk-py/) (AUR):

`~/.config/himitsu/config.ini`
```
[himitsud]
prompter=hiprompt-gtk
```

The Himitsu [daemon](Systemd.md) [himitsud(1)](https://himitsustore.org/docs/himitsud.1.html) can now be run. The Himitsu package comes with a systemd [user unit](Systemd/User.md), `himitsud.service`. [Starting/enabling](Help/Reading.md#control-of-systemd-units) it runs `himitsud` in the background.

## Usage

Use the [hiq(1)](https://himitsustore.org/docs/hiq.1.html) command to query and manage the keystore.

You can manage the keystore graphically using [himitsu-keyring](https://aur.archlinux.org/packages/himitsu-keyring/) (AUR).

## Integrations

Himitsu has integrations for various software.

### SSH

The [himitsu-ssh](https://aur.archlinux.org/packages/himitsu-ssh/) (AUR) package provides an [SSH agent](SSH_keys.md#ssh-agents) and utilities for using and storing [SSH keys](SSH_keys.md) in the Himitsu keystore.

For *ssh* to use the Himitsu SSH agent, it is required that:

- The agent is running ([enable/start](Help/Reading.md#control-of-systemd-units) the included `hissh-agent.service` [user unit](Systemd/User.md)).
- The `$SSH_AUTH_SOCK` [environment variable](Environment_variables.md) is set to the Himitsu SSH agent's socket (i.e. `$XDG_RUNTIME_DIR/hissh-agent`).

See [hissh-agent(1)](https://git.sr.ht/~sircmpwn/himitsu-ssh/blob/master/docs/hissh-agent.1.scd).

With that, *ssh* will consult the Himitsu keystore for SSH key data.

### Firefox

The [himitsu-firefox](https://aur.archlinux.org/packages/himitsu-firefox/) (AUR) package provides the backend (a native messaging component) for the official [Firefox Himitsu Add-on](https://addons.mozilla.org/firefox/addon/himitsu-integration/). Once both installed, Firefox can consult the Himitsu keystore for logins/passwords, from keystore entries with the `proto=web` key-value pair. The add-on implements the "web" protocol.
