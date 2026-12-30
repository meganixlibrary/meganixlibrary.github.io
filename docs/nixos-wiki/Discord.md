---
title: "Discord"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Discord"
license: "MIT"
updated: "2026-12-23"
revision: 36119
categories: ["Applications", "Unfree applications", "Gaming"]
---

# Discord

| Discord | *instant messaging and VoIP social platform Application* |
|---|---|
| **Developer(s)** | Discord Inc. |
| **Platform(s)** | Cross-platform (Linux, macOS, Windows, Web) |
| **Website** | <https://discord.com/> |
| **GitHub** | [discord](https://www.github.com/discord) |

Discord is an instant messaging and VoIP platform available through a web browser or desktop client.

## Installation

### Official clients

> **Tip:** This package is [unfree](Unfree_software.md), and will require extra steps to install. You can read more about allowing unfree software in the [Nixpkgs Manual](https://nixos.org/manual/nixpkgs/stable/#sec-allow-unfree).

Nixpkgs provides all four of Discord's release channels: [`discord`](https://search.nixos.org/packages?show=discord), [`discord-ptb`](https://search.nixos.org/packages?show=discord-ptb), [`discord-canary`](https://search.nixos.org/packages?show=discord-canary), and [`discord-development`](https://search.nixos.org/packages?show=discord-development). Add any of these packages in [`environment.systemPackages`](https://search.nixos.org/options?show=environment.systemPackages) or `users.users.<name>.packages`

`configuration.nix`
```nix
{ pkgs, ... }: {
  # This installs Discord only for the user "alice"
  users.users.alice.packages = with pkgs; [
    discord
  ];

  # This will install Discord PTB for all users of the system
  environment.systemPackages = with pkgs; [
    discord-ptb
  ];
}
```

### Unofficial clients

> **Warning:** Discord prohibits client modifications under its [platform manipulation policy](https://discord.com/safety/platform-manipulation-policy-explainer). Using unofficial clients or modifications may result in account suspension or termination!!!

Nixpkgs provides several alternative Discord clients and modifications for the official desktop client.

**Legcord[^1]** is a lightweight alternative desktop client featuring built-in modding extensibility via Vencord and Equicord. Provided via [`legcord`](https://search.nixos.org/packages?show=legcord).

**GoofCord[^2]** is a security oriented fork of Legcord. Provided via [`goofcord`](https://search.nixos.org/packages?show=goofcord).

> **Warning:** The [`betterdiscordctl`](https://search.nixos.org/packages?show=betterdiscordctl) installer expects a writable Discord module directory and is incompatible with the current Nixpkgs Discord module layout.

**OpenAsar[^3]** is an open-source alternative to Discord's `app.asar`.

The [`openasar`](https://search.nixos.org/packages?show=openasar) package is not a standalone client. Enable it by overriding the official Discord package:

> **Note:** OpenAsar has seen limited upstream development since July 2026. Nixpkgs carries additional compatibility patches. [^4][^5]

**Vencord[^6]**, a Discord client mod. Provided via [`vencord`](https://search.nixos.org/packages?show=vencord). Standalone can be installed by overriding the official Discord package via `withVencord = true`:

```nix
(discord.override {
  #withOpenASAR = true; # complementary
  withVencord = true;
})
```

**Vesktop[^7]** is a customizable and privacy friendly desktop app by the developers of Vencord. Provided via [`vesktop`](https://search.nixos.org/packages?show=vesktop). Can be configured in [Home Manager](Home_Manager.md):

`home.nix`
```nix
{ ... }: {
  programs.vesktop = {
    enable = true;

    vencord.settings = {
      autoUpdate = true;
      autoUpdateNotification = true;
      notifyAboutUpdates = true;

      plugins = {
        ClearURLs.enabled = true;
        BetterYouTubeEmbeds.enabled = true;
      };
    };
  };
}
```

**Equicord[^8]**, a Vencord fork with additional plugins. Provided via [`equicord`](https://search.nixos.org/packages?show=equicord), or injected into the official Discord package via `withEquicord = true` (mutually exclusive with `withVencord` and `withMoonlight`):

```nix
(discord.override {
  #withOpenASAR = true; # complementary
  withEquicord = true;
})
```

**Moonlight[^9]** is a Discord client mod focused on user and developer experience. Provided via [`moonlight`](https://search.nixos.org/packages?show=moonlight), or injected into the official Discord package via `withMoonlight = true` (mutually exclusive with `withVencord` and `withEquicord`).

**Equibop[^10]**, a Vesktop fork by Equicord developers. Provided via [`equibop`](https://search.nixos.org/packages?show=equibop).

**Dorion[^11]** is a lightweight Tauri-based Discord client supporting themes and plugins. Provided via [`dorion`](https://search.nixos.org/packages?show=dorion).

**Dissent[^12]** is a simple, practical Discord client prioritizing speed over feature completeness. Provided via [`dissent`](https://search.nixos.org/packages?show=dissent).

**Discordo[^13]** is a TUI Discord client provided via [`discordo`](https://search.nixos.org/packages?show=discordo). *Development in progress, possible crashes and breaking changes.*

**Webcord[^14]** is a Discord and [Spacebar](https://spacebar.chat/) client implemented without using official Discord API. Provided via [`webcord`](https://search.nixos.org/packages?show=webcord).

**Ripcord[^15]** is an unfree client for Discord and [Slack](https://slack.com/intl/) with a traditional compact interface for power users. Provided via [`ripcord`](https://search.nixos.org/packages?show=ripcord).

### Declarative configuration

For declarative configuration of Discord clients, mods (Vencord, Equicord, etc.), plugins, and themes across NixOS, Home Manager, and nix-darwin, see the third-party [Nixcord](https://github.com/4evy/nixcord) module.

## Troubleshooting

### Wayland screen sharing

Discord supports Wayland screen sharing via PipeWire. To run Discord natively on Wayland, set `NIXOS_OZONE_WL=1` in your environment (see [Wayland#Electron and Chromium](Wayland.md#electron-and-chromium)).

> **Note:** Remember to configure an [XDG Desktop Portal](https://wiki.archlinux.org/title/XDG_Desktop_Portal#List_of_backends_and_interfaces) with screen cast capabilities!

### Notifications-related crash

Discord will crash if there is no compatible notification daemon running. This issue is only prevalent in custom desktop environments, such as [Sway](Sway.md) or [Hyprland](Hyprland.md). Comprehensive documentation usually exists for most window managers/compositors and can be found on their respective wikis. Nixpkgs provides a few standalone notification daemons such as [`dunst`](https://search.nixos.org/packages?show=dunst) and [`mako`](https://search.nixos.org/packages?show=mako). You may optionally use a notification daemon from a larger DE, such as [`lxqt.lxqt-notificationd`](https://search.nixos.org/packages?show=lxqt.lxqt-notificationd), however it is unclear how effective these will be outside of their normal environment.

`configuration.nix`
```nix
{ pkgs, ... }: {
  # You will need to add a call for the daemon to actually function.
  # This is usually done within the configuration of your respective WM.
  # See the official wiki/documentation for your WM for more info.
  environment.systemPackages = with pkgs; [
    mako
  ];
}
```

### Start-up crash

Occasionally, cached state in Discord's version directory can become corrupted and cause start-up crashes. Deleting `~/.config/discord/<version>` (replacing `<version>` with the installed Discord version) lets Discord recreate its local state and re-link its modules on the next launch.

### "Must be your lucky day"

Nixpkgs disables Discord's built-in updater by default (`disableUpdates = true`). If you disabled that option or manage `settings.json` read-only (for example via Home Manager), add both flags to `~/.config/discord/settings.json`:

`~/.config/discord/settings.json`
```json
{
  "SKIP_HOST_UPDATE": true,
  "SKIP_MODULE_UPDATE": true
}
```

### Text-to-Speech

TTS is enabled by default on Linux. To disable it via an override (or at runtime by setting `NIXOS_SPEECH=False`):

```nix
(pkgs.discord.override {
  withTTS = false;
})
```

### Discord Rich Presence

The official Discord desktop client provides its own RPC server. Vesktop also includes built-in Rich Presence support, which can be enabled in its settings.[^16]

For Discord Web and third-party clients without built-in RPC support, [`arrpc`](https://search.nixos.org/packages?show=arrpc) provides an experimental implementation of Discord's RPC server.[^17]

A compatible client-side integration is also required, such as Vencord's WebRichPresence (arRPC) plugin.

`configuration.nix`
```nix
{ pkgs, ... }: {
  environment.systemPackages = with pkgs; [
    arrpc
  ];
  systemd.user.services.arrpc.wantedBy = [ "default.target" ];
}
```

Or add the following to your Home Manager configuration:

`home.nix`
```nix
{ pkgs, ... }: {
  services.arrpc = {
    enable = true;
    package = pkgs.arrpc; # Default
    systemdTarget = "graphical-session.target"; # Default
  };
}
```

## References

[^1]: <https://github.com/Legcord/Legcord>
[^2]: <https://github.com/Milkshiift/GoofCord>
[^3]: <https://github.com/GooseMod/OpenAsar>
[^4]: <https://github.com/NixOS/nixpkgs/pull/582751>
[^5]: <https://github.com/NixOS/nixpkgs/pull/587646>
[^6]: <https://github.com/Vendicated/Vencord>
[^7]: <https://github.com/Vencord/Vesktop>
[^8]: <https://github.com/equicord/equicord>
[^9]: <https://moonlight-mod.github.io>
[^10]: <https://github.com/Equicord/equibop>
[^11]: <https://github.com/SpikeHD/Dorion>
[^12]: <https://github.com/diamondburned/dissent>
[^13]: <https://github.com/ayn2op/discordo>
[^14]: <https://github.com/SpacingBat3/WebCord>
[^15]: <https://cancel.fm/ripcord/>
[^16]: <https://github.com/Vencord/Vesktop/releases/tag/v1.6.9>
[^17]: <https://github.com/OpenAsar/arrpc>
