---
title: "Steam/Game-specific troubleshooting: Games: Grand Theft Auto V"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Grand_Theft_Auto_V"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Grand Theft Auto V

## BattleEye connection issues

> **The factual accuracy of this article or section is disputed.** **Reason:** The solution here probably does not work, as the Windows and Proton versions are distinct and according to user reports. Players may get to Online for a few minutes at maximum, whether or not having the environment variable set, which may confuse users to thinking Online mode works. You may try this workaround at your own discretion, however this section should be removed in case it is established Online does not work. It has been clearly established before GTA V only supports the Windows version of BattlEye. GTA V compatibility with Proton is tracked here: <https://github.com/ValveSoftware/Proton/issues/37> (Discuss in [Talk:Steam/Game-specific troubleshooting](https://wiki.archlinux.org/title/Talk:Steam/Game-specific_troubleshooting))

See [#BattlEye](../anti-cheat.md#battleye).

Modify launch options to include `PROTON_BATTLEYE_RUNTIME`:

```
PROTON_BATTLEYE_RUNTIME=~/.local/share/Steam/steamapps/common/Proton\ BattlEye\ Runtime/ %command%
```

## Game crashes in Online

If you experience crashes in GTA Online (e.g. when creating a new character), set these launch options:

```
PROTON_NO_ESYNC=1 WINEDLLOVERRIDES=winedbg.exe=d %command%
```

## Graphical Issues using a NVIDIA GPU

Try launch options: -force-glcore42 -force-clamped
