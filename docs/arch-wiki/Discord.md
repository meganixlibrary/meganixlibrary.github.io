---
title: "Discord"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Discord"
license: "GFDL-1.3-or-later"
categories: ["Instant messaging"]
revision: 881979
updated: "2026-07-20"
---

# Discord

Discord is a proprietary, cross-platform, all-in-one voice and text chat application. Many open-source communities have [official Discord servers](https://discord.com/open-source) as well. Discord can be used through a web browser or through the desktop application, which is made with [Electron](Electron.md).

## Installation

[Install](Help/Reading.md#installation-of-packages) the [discord](https://archlinux.org/packages/?name=discord) package.

Alternatively, install the [discord_arch_electron](https://aur.archlinux.org/packages/discord_arch_electron/) (AUR) package, which enables using the system-provided [electron](https://archlinux.org/packages/?name=electron) for increased security and potentially better performance.

> **Tip:** The Discord client is also [officially distributed](https://flathub.org/apps/com.discordapp.Discord) as a [Flatpak](Flatpak.md).

### Development builds

> **Note:** As with any software, development builds may contain malfunctioning code. If unsure, stick to stable channel releases.

Discord also has alternative packages for users that want to test features that are currently in development:

- [discord-ptb](https://aur.archlinux.org/packages/discord-ptb/) (AUR) — public test build, which includes more or less robust beta features that are close to reaching stable channels.
- [discord-canary](https://aur.archlinux.org/packages/discord-canary/) (AUR) — alpha build, which includes features in early development.

### Vendor packages

> **Note:** Vendor packages require manual installation and do not have seamless system integration, in comparison to official and AUR packages.

Discord also provides native Arch Linux packages from their official website:

- Stable — <https://discord.com/api/download/stable?platform=linux&format=pkg.tar.zst>
- PTB — <https://discord.com/api/download/ptb?platform=linux&format=pkg.tar.zst>
- Canary — <https://discord.com/api/download/canary?platform=linux&format=pkg.tar.zst>

### Third-party clients

> **Warning:**
> - The usage of third-party clients, or any unofficial package or application that modifies the Discord client, is against [Discord's Terms of Service](https://discord.com/terms) and may get your account banned [\[1\]](https://github.com/Bios-Marcel/cordless#i-am-closing-down-the-cordless-project). You take all responsibility when using such packages. Avoid using outdated or abandoned clients, as they are more likely to trigger Discord's anti-spam system in their API and thus get your account banned.
> - You might want to avoid using Discord altogether in favor of messaging services with more openness, such as [XMPP](Category/XMPP.md), [signal-desktop](https://archlinux.org/packages/?name=signal-desktop), [Telegram](Telegram.md), or [Matrix](Matrix.md).

- **Abaddon** — An alternative Discord client made with C++/gtkmm with voice support.
  <https://github.com/uowuo/abaddon> || [abaddon](https://aur.archlinux.org/packages/abaddon/) (AUR)

- **Acheron** — An alternative Discord client made with C++/Qt6 with voice support.
  <https://github.com/ouwou/acheron> || [acheron-git](https://aur.archlinux.org/packages/acheron-git/) (AUR)

- **Dissent** — GTK4 Discord client in Go.
  <https://github.com/diamondburned/dissent> || [dissent](https://aur.archlinux.org/packages/dissent/) (AUR)

- **Dorion** — Tiny alternative Discord client with themes, its own plugin system and compatibility with Vencord plugins.
  <https://github.com/SpikeHD/Dorion> || [dorion-bin](https://aur.archlinux.org/packages/dorion-bin/) (AUR)

- **GoofCord** — Highly configurable and privacy minded Discord client. Based on the [Electron](Electron.md) platform.
  <https://github.com/Milkshiift/GoofCord> || [goofcord-bin](https://aur.archlinux.org/packages/goofcord-bin/) (AUR)

- **Legcord** — A custom client designed to enhance your Discord experience while keeping everything lightweight.
  <https://github.com/Legcord/Legcord> || [legcord](https://aur.archlinux.org/packages/legcord/) (AUR)

- **LibreDiscord** — LibreDiscord is a free and open source voice client for Discord written in C using GTK3 and GLib.
  <https://gitlab.com/zipdox/librediscord> || [librediscord-git](https://aur.archlinux.org/packages/librediscord-git/) (AUR)

- **[Ripcord](Ripcord.md)** — A lightweight, proprietary desktop chat client for group-centric services like Slack and Discord built upon the Qt toolkit.
  <https://cancel.fm/ripcord/> || [ripcord](https://aur.archlinux.org/packages/ripcord/) (AUR)

- **Vesktop** — Vesktop is a cross-platform desktop app aiming to provide a snappier Discord experience on Linux. Supports screen-sharing with audio on Wayland with PipeWire. Based on the [Electron](Electron.md) platform.
  <https://github.com/Vencord/Vesktop> || [vesktop](https://aur.archlinux.org/packages/vesktop/) (AUR)

- **WebCord** — Wrapper for the web client that improves privacy and allows for screensharing on Wayland. Based on the [Electron](Electron.md) platform.
  <https://github.com/SpacingBat3/WebCord> || [webcord](https://aur.archlinux.org/packages/webcord/) (AUR)

### Command-line clients

There are numerous CLI-based third party clients on the AUR (and non-packaged ones on Github), although most are deprecated or broken.

- **discordo** — A lightweight, secure, and feature-rich Discord terminal client.
  <https://github.com/ayntgl/discordo> || [discordo-git](https://aur.archlinux.org/packages/discordo-git/) (AUR)

- **endcord** — The most feature-rich Discord TUI client.
  <https://github.com/sparklost/endcord> || [endcord](https://aur.archlinux.org/packages/endcord/) (AUR)

### Chat client plugins

- **bitlbee-discord** — Discord plugin for [Bitlbee](Bitlbee.md).
  <https://github.com/sm00th/bitlbee-discord> || [bitlbee-discord-git](https://aur.archlinux.org/packages/bitlbee-discord-git/) (AUR)

- **purple-discord** — Discord plugin for [libpurple](https://aur.archlinux.org/packages/libpurple/) (AUR) based messengers such as [Pidgin](Pidgin.md).
  <https://github.com/EionRobb/purple-discord> || [purple-discord-git](https://aur.archlinux.org/packages/purple-discord-git/) (AUR)

- **weechat-discord** — Discord plugin for [WeeChat](WeeChat.md).
  <https://github.com/terminal-discord/weechat-discord> || [weechat-discord-git](https://aur.archlinux.org/packages/weechat-discord-git/) (AUR)

### Custom CSS & plugins

- **BetterDiscord** — A project which allows Discord to be modified to use custom CSS and plugins.
  <https://betterdiscord.app/> || [betterdiscord-installer](https://aur.archlinux.org/packages/betterdiscord-installer/) (AUR)

- **Discocss** — A simple script that can inject custom CSS into Discord clients. To inject CSS into the [discord-ptb](https://aur.archlinux.org/packages/discord-ptb/) (AUR) and [discord-canary](https://aur.archlinux.org/packages/discord-canary/) (AUR) versions, replace any mentions of the `discord` folder with the version in use.
  <https://github.com/mlvzk/discocss> || [discocss-git](https://aur.archlinux.org/packages/discocss-git/) (AUR)

- **Replugged** — A fork of Powercord, the lightweight discord client mod focused on simplicity and performance.
  <https://github.com/replugged-org/replugged> || [replugged-electron-git](https://aur.archlinux.org/packages/replugged-electron-git/) (AUR)

- **Vencord** — A Discord client mod that loads entirely before Discord's boot—aiming to make it faster and more stable.
  <https://github.com/Vendicated/Vencord> || [vencord-installer-bin](https://aur.archlinux.org/packages/vencord-installer-bin/) (AUR)

### Overlay

For Linux clients, Discord does not support in-game overlay. [discover-overlay](https://aur.archlinux.org/packages/discover-overlay/) (AUR) is an open-source GTK application that provides these functions. Discover works on X11 or wlroots environments. This is not compatible with third-party clients, due to relying on advanced RPC.

### Utilities

- **[Chuncord](Chuncord.md)** — A command line tool to upload files to the Discord CDN in parts using webhooks.
  <https://git.lemonsh.moe/lemon/chuncord> || [chuncord](https://aur.archlinux.org/packages/chuncord/) (AUR)

## Tips and tricks

### GNOME top bar icon

If you would like to have the icon on the top bar of GNOME, install the [AppIndicator and KStatusNotifierItem Support extension](https://extensions.gnome.org/extension/615/appindicator-support/) and [libappindicator](https://archlinux.org/packages/?name=libappindicator).

### Discord asks for an update not yet available in the repository

If you are not using the official package, it will refuse to launch if there is an update available, and the following message will be shown *"Must be your lucky day, there's a new update!"*. If the updated version is not yet available in the official repos, you can build and install the updated package using the [Arch build system](https://wiki.archlinux.org/title/Arch_build_system).

To disable the update check, add the line `"SKIP_HOST_UPDATE": true` to `~/.config/discord/settings.json`. If the file does not exist, create it and add the following:

`~/.config/discord/settings.json`
```
{
  "SKIP_HOST_UPDATE": true
}
```

Note that if the file exists, you will need to add an extra comma after the `WINDOW_BOUNDS` object due to JSON requirements, i.e.:

```
{
  "IS_MAXIMIZED": true,
  "IS_MINIMIZED": false,
  "WINDOW_BOUNDS": {
    "x": 2240,
    "y": 219,
    "width": 1280,
    "height": 720
  },
  "SKIP_HOST_UPDATE": true
}
```

In case the above method still asks for an update a quick temporary alternative is to extract the new `discord-0.0.x.tar.gz` file into e.g. `/opt/discord-temporary/`, change the name of the newly extracted `discord.desktop`, and symlink it into your `~/.local/share/applications/` folder, preferably also changing the *Name* inside the new `discord.desktop` file in order to differentiate it from your system discord client.

### Start Discord minimized

Discord can be started minimized through the `--start-minimized` argument.

If you want to start Discord minimized on boot using a [desktop entry](https://wiki.archlinux.org/title/Desktop_Entries), be aware that Discord creates its own entry `~/.config/autostart/discord.desktop` if "*Automatically open Discord when your computer starts up*" is enabled in your Discord settings. Discord will also overwrite any manual changes to this file after a restart. Instead of editing it, create a copy with a different name (e.g. `discord-minimized.desktop`) and edit the following lines:

```
Exec=/usr/bin/discord --start-minimized
Icon=discord
```

Finally, disable the setting mentioned above to prevent Discord from creating its own desktop file.

### Microphone noise suppression

Discord now has noise suppression built in, with both a standard option and an AI-powered option provided by [Krisp](https://krisp.ai/). You can also provide your own noise suppression on PipeWire by following [PipeWire#Noise suppression for voice](PipeWire.md#noise-suppression-for-voice).

### Screen sharing with audio

Discord now natively [supports audio streaming](https://www.gamingonlinux.com/2024/12/looks-like-discord-finally-fixed-linux-screen-and-audio-sharing-with-wayland/) with Wayland on Linux, support was added in version 0.0.76.

### Web RPC extensions

There are extensions available to show selected web activity in your Discord rich presence:

- [PreMiD](https://aur.archlinux.org/packages/PreMiD/) (AUR) with appropriate browser [extension](https://premid.app/downloads#ext-downloads).
- [discord-rpc-extension-bin](https://aur.archlinux.org/packages/discord-rpc-extension-bin/) (AUR) with [PreWrap or Mal-sync](https://github.com/lolamtisch/Discord-RPC-Extension/blob/master/docs/extensions.md) browser extensions.

### Enabling developer tools

> **Warning:** Code that is pasted into the *Console* of the developer tools has the ability to steal your credentials and compromise your Discord account. Do not enable this unless you know what you are doing.

Devtools are disabled by default on Discord for safety reasons. To re-enable them, add this to `~/.config/discord/settings.json`:

```
  "DANGEROUS_ENABLE_DEVTOOLS_ONLY_ENABLE_IF_YOU_KNOW_WHAT_YOURE_DOING": true
```

### Enabling text-to-speech

By default, text-to-speech is disabled in the Discord client. However, it can be enabled using the `--enable-speech-dispatcher` flag. This utilizes the [speech-dispatcher](https://archlinux.org/packages/?name=speech-dispatcher) daemon to output the speech.

### Native Wayland rendering

Discord and other Electron apps by default use X11 and run through Xwayland on Wayland sessions. However, this can be changed. See [Wayland#Electron](Wayland.md#electron).

> **Note:**
> - Running natively via Wayland may impact global keybinds and/or screen-sharing functionalities.
> - Since the official Discord client does not use the system-provided Electron, it will not read flags from `~/.config/electron-flags.conf`.
> - With the Flatpak version, Discord requires permission to access the Wayland socket; otherwise, it will fail to launch.

## Troubleshooting

### General app lag

Check if [hardware video acceleration](Chromium.md#hardware-video-acceleration) is properly enabled. This can fix lag when scrolling through servers (guilds) and also problems related to screen-sharing.

### Crackling during voice calls

If using PulseAudio, try switching to [PipeWire](PipeWire.md). Alternatively, try the steps outlined in [PulseAudio/Troubleshooting#Troubleshooting buffer underruns (glitches, skips, crackling)](PulseAudio/Troubleshooting.md#troubleshooting-buffer-underruns-glitches-skips-crackling).

### Enabling rich presence on Flatpak

When using the [Flatpak](Flatpak.md) version of Discord, Rich Presence will not work out of the box. To make it work, it is necessary to create a symlink from `$XDG_RUNTIME_DIR/discord-ipc-0` to `$XDG_RUNTIME_DIR/app/com.discordapp.Discord/discord-ipc-0`. To create the symlink for the current user session, run:

```
$ ln -sf $XDG_RUNTIME_DIR/{app/com.discordapp.Discord,}/discord-ipc-0
```

To automatically create the symlink, [systemd-tmpfiles](Systemd.md#systemd-tmpfiles---temporary-files) can be used by adding the following line to a file with the *.conf* extension in `~/.config/user-tmpfiles.d/`:

```
L %t/discord-ipc-0 - - - - app/com.discordapp.Discord/discord-ipc-0
```

### Discord becomes unresponsive during long calls

If Discord becomes unresponsive during long calls, launching it with the `--no-sandbox` command-line argument may help.

### Discord freezes after getting pinged or messaged

If a message that would trigger a notification (pings, direct messages, servers with notifications ON etc.) causes the client to freeze, the client is failing to find a [notification server](Desktop_notifications.md#libnotify). To fix it without installing a notification server, disable *Enable Desktop Notifications* in the *Notifications* settings page.

### Notification sounds do not work with PipeWire

See [PipeWire#No notification sounds from Discord](PipeWire.md).

### Emojis are not rendered correctly

If you encounter rendering issues regarding emojis (such as them being rendered as rectangles), your system is missing emoji font packages. See [Fonts#Emoji and symbols](Fonts.md#emoji-and-symbols).

### Clicking a link does not open the web browser

If clicking a link does not open a tab in your default web browser, install the [xdg-utils](https://archlinux.org/packages/?name=xdg-utils) optional dependency.

### Blurry Discord icon in KDE Plasma system tray

You can attempt to fix this issue by installing [libappindicator](https://archlinux.org/packages/?name=libappindicator) to replace [libappindicator-gtk2](https://aur.archlinux.org/packages/libappindicator-gtk2/) (AUR), which is known to cause this issue.

### Discord spams systemd journal

You may find that Discord creates a lot of messages in your [journal](Systemd/Journal.md) in a format like:

```
(device_info_linux.cc:45): NumberOfDevices
```

To disable the logging that causes this pollution: go to App Settings, select "Voice & Video", at the bottom select "Debugging" and disable "Debug Logging".

### No voice chat in a pure-ALSA environment

Discord’s desktop application relies on [PulseAudio](PulseAudio.md) for voice chat and does not run on [ALSA](Advanced_Linux_Sound_Architecture.md) directly. Using [apulse](Advanced_Linux_Sound_Architecture.md#apulse) as a workaround is, in this case, deprecated. If you want to use Discord’s voice chat without *PulseAudio* or *Pipewire*, access Discord’s web client through [a Chromium-based web browser](List_of_applications/Internet/web-browsers.md#blink-based). Alternatively, as a Chromium-based wrapper, [Webcord](Discord.md#third-party-clients) works in pure-ALSA environments. See also [Chromium#No audio available without sound server](Chromium.md#no-audio-available-without-sound-server).

If you choose this route and are unable to unmute, i.e., to get permission to access your microphone, [set it as default capture device](Advanced_Linux_Sound_Architecture/Troubleshooting.md#setting-the-default-microphonecapture-device) in `~/.asoundrc`. Also, in Discord, go to *User Settings* > *Voice & Video* > *Input Device*, and make sure *Default* is selected.

### Notification badge is missing

Discord can display a badge showing the number of unread mentions on the taskbar icon. If the badge is not displayed, verify that the [libunity](https://aur.archlinux.org/packages/libunity/) (AUR) package is installed, as it is required for this feature to work.

Discord hardcodes the [desktop entry](Desktop_entries.md) `discord.desktop`, which breaks unread badge notifications on other Discord release channel builds such as [discord-ptb](https://aur.archlinux.org/packages/discord-ptb/) (AUR) or [discord-canary](https://aur.archlinux.org/packages/discord-canary/) (AUR).

To workaround this, create a copy of the desktop entry of your Discord build (`discord-releasechannel.desktop`) and name it `discord.desktop`. For example, if you are using [discord-canary](https://aur.archlinux.org/packages/discord-canary/) (AUR):

`cp /usr/share/applications/discord-canary.desktop ~/.local/share/applications/discord.desktop`

You can also create a dummy desktop entry file to replace the one provided by Discord, to avoid duplicated desktop entries showing up in your desktop environment.

`~/.local/share/applications/discord-canary.desktop`
```
[Desktop Entry]
NoDisplay=True
```

### Black screen on Wayland on NVIDIA proprietary driver

Discord on Wayland requires VA-API support, which the NVIDIA proprietary driver does not have. A translation layer such as [libva-nvidia-driver](https://archlinux.org/packages/?name=libva-nvidia-driver) can be used to get VA-API support.

### Microphone volume keeps lowering when Discord is active using Wireplumber

This can be fixed by adding a [PipeWire](PipeWire.md) quirk to Discord.

> **Note:** Make sure the binary name matches the version of Discord you are using. This can often be simply `electron`. In that case, the setting would impact all Electron-based apps.

`~/.config/pipewire/pipewire-pulse.conf.d/99-stop-microphone-auto-adjust.conf`
```
pulse.rules = [
  {
    matches = [
            { application.process.binary = "Discord" }
    ]
    actions = { quirks = [
      block-source-volume
      block-sink-volume
    ]}
  }
]
```

Then [restart](Help/Reading.md#control-of-systemd-units) the `wireplumber.service`, `pipewire.service` and `pipewire-pulse.service` [user units](Systemd/User.md).
