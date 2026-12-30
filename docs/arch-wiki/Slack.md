---
title: "Slack"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Slack"
license: "GFDL-1.3-or-later"
categories: ["Internet applications"]
revision: 873851
updated: "2026-05-13"
---

# Slack

**Related articles**

- [Mattermost](Mattermost.md)

[Slack](https://slack.com/) is a proprietary web-based chat program aimed at corporate users with a freemium subscription model.

## Installation

[Install](Help/Reading.md#installation-of-packages) one of the following client packages:

- [slack-desktop](https://aur.archlinux.org/packages/slack-desktop/) (AUR)
- [slack-electron](https://aur.archlinux.org/packages/slack-electron/) (AUR) - using system [electron](Electron.md) instead of the bundled one.

## Troubleshooting

### Fails to start

On [Wayland](Wayland.md) try launching with `--disable-gpu-sandbox`

### Login fails silently

[Install](Help/Reading.md#installation-of-packages) the [firefox](https://archlinux.org/packages/?name=firefox) package.
