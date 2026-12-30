---
title: "Prey"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Prey"
license: "GFDL-1.3-or-later"
categories: ["Surveillance", "Internet applications"]
revision: 792143
updated: "2023-11-10"
---

# Prey

[Prey](https://www.preyproject.com/) is a multi-OS anti-theft, data security, and management platform that helps you track your computer when it is stolen.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [prey-node-client](https://aur.archlinux.org/packages/prey-node-client/) (AUR) package.

## Configuration

> **Note:** Create an account on [Prey's website](https://panel.preyproject.com/signup/) if you have not done so already.

> **Tip:**
> - You can configure Prey using either the [CLI configuration](Prey.md#cli-configuration) or the [GUI configuration](Prey.md#gui-configuration).
> - The installer has automatically [started/enabled](Help/Reading.md#control-of-systemd-units) `prey-agent.service` to activate Prey at boot. You can check the [unit status](Help/Reading.md#control-of-systemd-units) if in doubt.

### CLI configuration

Configure your device with your Prey account:

```
# prey-tracker config account setup
```

Follow on-screen instructions.

To activate your configuration, run `prey-tracker config activate` as user *prey*:

```
[prey]$ prey-tracker config activate
```

#### Plugins

To enable/disable plugins, you must run

```
# prey-tracker config plugins
```

Read on-screen instructions to list the available plugins and enable/disable them.

### GUI configuration

You can use the GUI to configure prey:

```
# prey-tracker config gui
```

### Troubleshooting

To troubleshoot, run

```
$ prey-tracker config check
```
