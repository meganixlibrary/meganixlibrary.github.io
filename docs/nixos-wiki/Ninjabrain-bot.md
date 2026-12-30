---
title: "Ninjabrain-bot"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Ninjabrain-bot"
license: "MIT"
updated: "2026-08-31"
revision: 34587
categories: ["Applications", "Gaming"]
---

# Ninjabrain-bot

| Ninjabrain Bot | *Native Application* |
|---|---|
| **Operating System** | Linux, macOS, Windows |
| **License** | GNU General Public License v3.0 |
| **GitHub** | [Ninjabrain1/Ninjabrain-Bot](https://www.github.com/Ninjabrain1/Ninjabrain-Bot) |
| **Documentation** | [GitHub Wiki](https://github.com/Ninjabrain1/Ninjabrain-Bot/wiki) |

[**Ninjabrain Bot**](https://github.com/Ninjabrain1/Ninjabrain-Bot) is a stronghold calculator for Minecraft speedrunning.

## Installation

Ninjabrain Bot is available in [Nixpkgs](Nixpkgs.md) as `ninjabrain-bot`.

### NixOS

Add it to `environment.systemPackages`:

```nix
{
  environment.systemPackages = with pkgs; [
    ninjabrain-bot
  ];
}
```

### Home Manager

[Home Manager](Home_Manager.md) can install Ninjabrain Bot and manage its preferences declaratively:

```nix
{
  programs.ninjabrain-bot = {
    enable = true;
    package = pkgs.ninjabrain-bot;

    settings = {
      language = "en-US";
      windowSize = "small";
      showNetherCoordinates = true;
      theme = 1;
    };
  };
}
```

The preferences file is managed at `~/.java/.userPrefs/ninjabrainbot/prefs.xml`. Changes made through the application's settings window will be replaced on the next Home Manager activation.

See the [Home Manager option reference](https://nix-community.github.io/home-manager/options.xhtml) for all available `programs.ninjabrain-bot.settings` options.

## Hyprland

Ninjabrain Bot is a Java XWayland application. When tiled, Hyprland can give it a large window while the application only draws its interface in part of it, leaving an empty black area.

Float the main window instead. Do not set a fixed size, as Ninjabrain Bot manages its own window size.

### Hyprland 0.55 and later

Add this to `~/.config/hypr/hyprland.lua`:

```lua
hl.window_rule({
  name = "ninjabrain-bot",
  match = {
    class = "^ninjabrainbot-Main$",
  },
  float = true,
  center = true,
})
```

### Older Hyprland configurations

Add these rules to `~/.config/hypr/hyprland.conf`:

```ini
windowrule = float, match:class ^ninjabrainbot-Main$
windowrule = center, match:class ^ninjabrainbot-Main$
```

The window class is case-sensitive and uses a hyphen: `ninjabrainbot-Main`.

## See also

- [Ninjabrain Bot](https://github.com/Ninjabrain1/Ninjabrain-Bot)
- [Upstream documentation](https://github.com/Ninjabrain1/Ninjabrain-Bot/wiki)
