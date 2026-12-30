---
title: "Godot Engine"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Godot_Engine"
license: "GFDL-1.3-or-later"
aliases: ["Godot"]
categories: ["Game engines"]
revision: 882581
updated: "2026-08-01"
---

# Godot Engine

[Godot Engine](https://godotengine.org) is an open-source game engine.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [godot](https://archlinux.org/packages/?name=godot) package. Or install the [godot-mono](https://archlinux.org/packages/?name=godot-mono) package for C# programming support.

### Alternative versions

|  | Preview¹ | Legacy |
|---|---|---|
| **Classic** | [godot-git](https://aur.archlinux.org/packages/godot-git/) (AUR)<br>[godot-dev-bin](https://aur.archlinux.org/packages/godot-dev-bin/) (AUR)<br>[godot-beta-bin](https://aur.archlinux.org/packages/godot-beta-bin/) (AUR)<br>[godot-rc-bin](https://aur.archlinux.org/packages/godot-rc-bin/) (AUR) | [godot3](https://aur.archlinux.org/packages/godot3/) (AUR) |
| **Mono (C#)** | [godot-mono-git](https://aur.archlinux.org/packages/godot-mono-git/) (AUR)<br>[godot-mono-dev-bin](https://aur.archlinux.org/packages/godot-mono-dev-bin/) (AUR)<br>[godot-mono-beta-bin](https://aur.archlinux.org/packages/godot-mono-beta-bin/) (AUR)<br>[godot-mono-rc-bin](https://aur.archlinux.org/packages/godot-mono-rc-bin/) (AUR) | [godot3-mono](https://aur.archlinux.org/packages/godot3-mono/) (AUR) |

1. From least stable to most stable.

> **Tip:** Is recommended to use at least the stable version for new projects. Only use older versions for legacy projects and consider porting them to the latest version.

### Export templates

To be able to export your project, you will need prebuilt binaries. If using the Git version, you will need to compile them yourself as described separately for each platform in [the official documentation](https://docs.godotengine.org/en/stable/engine_details/development/compiling/introduction_to_the_buildsystem.html#export-templates) or use [godot-export-templates-linux](https://aur.archlinux.org/packages/godot-export-templates-linux/) (AUR). If you are using the stable version, you can install the export templates provided by Godot. Install them by clicking on the engine settings icon in the top right corner, and then press "Install export templates" and provide the downloaded templates.

## Troubleshooting

### UI freezes in Wayland

Godot runs on Wayland using Xwayland, which causes a variety of UI issues, when not running in single window mode. [\[1\]](https://github.com/godotengine/godot/issues/78487) To get around this, start Godot with `godot --single-window`, then open a project, and enable single window mode in the editor settings.

This issue has been resolved in Godot 4.1.1. [\[2\]](https://github.com/godotengine/godot/pull/79143#issuecomment-1629271532) This issue seems to have recurred in Godot 4.2 [\[3\]](https://github.com/godotengine/godot/issues/86061)

With Godot 4.3, Wayland can be used natively. [\[4\]](https://godotengine.org/article/dev-snapshot-godot-4-3-dev-3/#wayland-support-for-linux) There are two ways to do this:

- Set the command-line argument `--display-driver wayland`.
- Enable the editor setting located at `run/platforms/linuxbsd/prefer_wayland`.

The above only makes Godot's client to run under native Wayland, but games still run under Xwayland. In order for games to run under native Wayland, go to project settings, click on "Display Server" at the sidebar, and at the option "Driver.linuxbsd" select wayland.

## See also

- [Godot (game engine) on Wikipedia](https://en.wikipedia.org/wiki/Godot_%28game_engine%29)
- [Godot documentation](https://godot.readthedocs.io/en/stable/)
- [Godot source code](https://github.com/godotengine/godot)
- [Godot: the Game-Changer for GameDevs](https://willnationsdev.wordpress.com/2017/07/21/godot-the-game-changer-for-gamedevs/) - Introduction and comparison with other engines
- [awesome-godot](https://github.com/godotengine/awesome-godot) - free/libre plugins, scripts and add-ons for Godot
- [/r/godot](https://www.reddit.com/r/godot/) community on reddit.com
- [Godot Engine Resources tutorials](https://www.youtube.com/user/Link4ns/playlists)
- [Gamesfromscratch video tutorials](https://www.youtube.com/playlist?list=PLS9MbmO_ssyAXRl-_ktrebQBFxjSQt7UX)
- [KidsCanCode video tutorials](https://www.youtube.com/channel/UCNaPQ5uLX5iIEHUCLmfAgKg/playlists)
- [Andreas Esau video tutorials](https://www.youtube.com/user/ndee85/playlists)
- [Heartbeast video tutorials](https://www.youtube.com/playlist?list=PL9FzW-m48fn1iR6WL4mjXtGi8P4TaPIAp)
- [GDQuest video tutorials](https://www.youtube.com/channel/UCxboW7x0jZqFdvMdCFKTMsQ/playlists)
- [Jose Moreno video tutorials](https://www.youtube.com/playlist?list=PLjuYP3iuWoM2hLxtTfvsQA6FzOhRIUMOf)
- [Brackey video tutorials](https://www.youtube.com/playlist?list=PLPV2KyIb3jR7ecat0FBEMv2EZgsDg6Wcv)
