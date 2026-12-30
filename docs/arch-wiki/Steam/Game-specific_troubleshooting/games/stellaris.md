---
title: "Steam/Game-specific troubleshooting: Games: Stellaris"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Stellaris"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Stellaris

## No window opening, only sound

Happens with some AMD GPU and mesa combination, set `multi_sampling=0` in `~/.local/share/Paradox Interactive/Stellaris/settings.txt`.

On some window managers (e.g. Xmonad) you should set `fullScreen=no`.

## Immediate crash to desktop

### Steam using Proton instead of Linux Runtime

To diagnose, run Steam in a terminal and launch Stellaris. Ignore any errors mentioning "LD_PRELOAD" and look for this error:

```
/home/username/.local/share/Steam/steamapps/common/Stellaris/dowser.exe: /home/username/.local/share/Steam/steamapps/common/Stellaris/dowser.exe: cannot execute binary file
```

If you see that error then the solution is to force Steam to use the Linux runtime for Stellaris:

1. Right-click on Stellaris and select "Properties..."
2. Select the "Compatibility" tab.
3. Select "Force the use of a specific Steam Play compatibility tool".
4. Select "Steam Linux Runtime 1.0 (scout)"

### Missing libnss_sss.so.2

It seems that Stellaris requires a 32bit libnss_sss.so.2 to operate. You can confirm if this is your problem by running

```
$ strace ~/.local/share/Steam/steamapps/common/Stellaris/stellaris 2>&1 | grep sss
```

and seeing if you get output like

```
openat(AT_FDCWD, "/usr/lib32/tls/i686/sse2/libnss_sss.so.2", O_RDONLY|O_LARGEFILE|O_CLOEXEC) = -1 ENOENT (No such file or directory)
```

If this is indeed your problem, download the libnss-sss package from Ubuntu's repository [\[22\]](https://packages.ubuntu.com/bionic/i386/libnss-sss/download), extract the libnss_sss.so.2 from the downloaded package, and place it at ~/.local/share/Steam/steamapps/common/Stellaris. The game should now load properly.

## Game instantly crashes to desktop on Wayland

Append `SDL_VIDEODRIVER=x11` to your launch options.

## Launcher is blank

This is a recurring problem on Linux following the Machine Age expansion. If this happens to you, back up all your custom empires and savegames (found in `$XDG_DATA_HOME/Paradox Interactive/Stellaris/` and `$XDG_DATA_HOME/Steam/userdata/your_user_ID/281990/remote/` for cloud saves). If you have no other Paradox games installed, then remove the Paradox Interactive directory underneath `$XDG_DATA_HOME/`.

If you have other Paradox games installed, then do not remove the entire Paradox directory. Just remove the Stellaris directory and the launcher-v2 directory.

Attempt to run the game again. The launcher should open normally after re-downloading. Once the game launches properly, close the game and put your empires and savegames back in their directories from where you got them.
