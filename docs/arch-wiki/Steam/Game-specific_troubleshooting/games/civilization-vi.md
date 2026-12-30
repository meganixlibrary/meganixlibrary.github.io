---
title: "Steam/Game-specific troubleshooting: Games: Civilization VI"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Civilization_VI"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Civilization VI

Although there is a native [#Civilization VI Linux version](civilization-vi.md#civilization-vi-linux-version), many users report better performance with the [#Civilization VI Windows version](civilization-vi.md#civilization-vi-windows-version).

## Civilization VI Linux version

Either run with steam-native, launch option `LD_PRELOAD='/usr/lib/libfreetype.so.6:/usr/lib/libbrotlicommon.so.1:/usr/lib/libbrotlidec.so.1' %command%`, and go to *Properties > Compatibility*, check "Force the use of a specific Steam Play compatiblity tool" and select "Steam Linux runtime".

If you are using [Wayland](../../../Wayland.md), you might need to also set `QT_QPA_PLATFORM=xcb`, as the game's launcher uses a version of Qt which only supports Xorg (see [Wayland#Qt](../../../Wayland.md#qt)), another way is to replace the bundled Qt with one provided by Arch Linux [\[12\]](https://www.patreon.com/posts/running-civ6-53028614). Some versions of the game also seem to require adding `SDL_VIDEODRIVER=x11` and will otherwise refuse to start with an error message that reads "An unrecoverable error has occurred, and Civilization VI cannot continue."

> **This article or section is out of date.** **Reason:** The OpenSSL 1.0 package has been dropped, is this game still affected? (Discuss in [Talk:Steam/Game-specific troubleshooting](https://wiki.archlinux.org/title/Talk:Steam/Game-specific_troubleshooting))

Follow [#OpenSSL 1.0 setup](../common-steps.md#openssl-10-setup).

Ensure that Steam Workshop mods are disabled as certain ones may cause issues following loading.

### Steam Overlay not working

Since the introduction of the new launcher, the steam overlay does not work in this game. To get it working again, simlpy skip the launcher as described in [#Launcher unable to load page](civilization-vi.md#launcher-unable-to-load-page).

### If Segfault Immediately on Start

This is a strange corner case which happens infrequently at best (and the prerequisites for reproducing it are unknown), but the crash would look like this:

1. Immediate segfault on start, before any windows get created
2. The game creates `~/.local/share/aspyr-media/Sid Meier's Civilization VI/AppOptions.txt`
3. The string `AppHost::BugSubmissionPackager::BugSubmissionPackager` appears in the backtrace output when running the game under [gdb](https://archlinux.org/packages/?name=gdb)
   1. To run under [gdb](https://archlinux.org/packages/?name=gdb), first launch a shell and change into the game directory.
   2. Then `echo 289070 > steam_appid.txt` *(otherwise the game will not launch outside of Steam itself)*
   3. Then run something like `gdb -ex run -ex bt -ex quit --args ./Civ6 ./Civ6`
   4. The relevant info towards the end of the output should look like this:

```
   Thread 3 "Civ6" received signal SIGSEGV, Segmentation fault.
   [Switching to Thread 0x7fffe5d06700 (LWP 12315)]
   0x000000000201121e in AppHost::BugSubmissionPackager::BugSubmissionPackager(unsigned long, String::BasicT<Platform::StaticHeapAllocator<5, 0>, (String::Encoding)4> const&, String::BasicT<Platform::StaticHeapAllocator<5, 0>, (String::Encoding)0> const&, AppHost::ModuleVersionInfo const&) ()
   #0  0x000000000201121e in AppHost::BugSubmissionPackager::BugSubmissionPackager(unsigned long, String::BasicT<Platform::StaticHeapAllocator<5, 0>, (String::Encoding)4> const&, String::BasicT<Platform::StaticHeapAllocator<5, 0>, (String::Encoding)0> const&, AppHost::ModuleVersionInfo const&) ()
   #1  0x000000000200c796 in AppHost::_INTERNAL::SetupFXSPlatform(AppHost::AppEnvironment const*, AppHost::AppOptions*)
       ()
   #2  0x000000000200fea0 in AppHost::RunApp(int, char**, AppHost::Application*) ()
   #3  0x000000000200f9bc in AppHost::RunApp(char*, AppHost::Application*) ()
   #4  0x0000000001112d98 in WinMain ()
   #5  0x00000000010bdab0 in ?? ()
   #6  0x00000000010bfb31 in ThreadHANDLE::ThreadProc(void*) ()
   #7  0x00007ffff473e08a in start_thread () from /usr/lib/libpthread.so.0
   #8  0x00007ffff38f747f in clone () from /usr/lib/libc.so.6
```

If all of that is the case for you, the fix is pretty simple. Edit `~/.local/share/aspyr-media/Sid Meier's Civilization VI/AppOptions.txt` and change the line reading `EnableBugCollection 1` to `EnableBugCollection 0`.

Presumably this fix will prevent any automated bug reports from reaching Aspyr, should you encounter crashes/bugs in the future, but it will at least let the game launch properly.

### If Crash with Error "undefined symbol FT_Done_MM_Var"

If the game crashed with:

```
./GameGuide/Civ6: symbol lookup error: /usr/lib/libfontconfig.so.1: undefined symbol: FT_Done_MM_Var
```

The solution is to set launch options to:

```
LD_PRELOAD=/usr/lib/libfreetype.so.6 %command%
```

### If the game ends up being a grey-color blank screen

The solution is to disable mods.

### If the computer becomes irresponsive after "Loading" screen

This may be caused by amdgpu driver crash due to insuffcient video memory. If running an integrated graphics (eg. AMD Renoir), try allocating more memory in your BIOS.

### Multi-monitor and wayland: mismatched resolution

Wayland does not define a primary monitor, so the game will show the available resolutions of an arbitrary monitor; it may not have the same size and the mouse may be off. A solution is to set an Xwayland monitor as primary.

To find the list of Xwayland monitors: `xrandr --listmonitors`

To set (eg) the XWAYLAND4 monitor as the primary: `xrandr --output XWAYLAND4 --primary`

### Launcher window is huge (wrong scaling)

If the launcher window is huge (sometimes bigger than the screen), then the scaling is wrong. Add `QT_AUTO_SCREEN_SCALE_FACTOR=0` to the launch options and on next start the launcher should be usable.

### Launcher unable to load page

The launcher often shows errors like `Error loading page`. It is possible to bypass the launcher by editing the games startup configuration `~/.local/share/Steam/steamapps/common/Sid Meier's Civilization VI/Civ6` and changing the line `./GameGuide/Civ6` to `./Civ6Sub`.

## Civilization VI Windows version

To play the Windows version of Civ VI, first you must [force Proton usage](../../../Steam.md#force-proton-usage). Then, you need to bypass the launcher which is buggy through proton. To skip the launcher, right click on the game, click *Properties*, and set the following *Launch options*:

```
eval $( echo "%command%" | sed "s/2KLauncher\/LauncherPatcher.exe'.*/Base\/Binaries\/Win64Steam\/CivilizationVI.exe'/" )
```
