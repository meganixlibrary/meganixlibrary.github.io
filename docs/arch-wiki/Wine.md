---
title: "Wine"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Wine"
license: "GFDL-1.3-or-later"
categories: ["Emulation", "Gaming"]
revision: 887416
updated: "2026-10-09"
---

# Wine

**Related articles**

- [CrossOver](CrossOver.md)
- [Wine package guidelines](https://wiki.archlinux.org/title/Wine_package_guidelines)
- [Bottles](Bottles.md)
- [Proton](Steam.md#proton-steam-play)
- [DOSBox](DOSBox.md)

[Wine](https://en.wikipedia.org/wiki/Wine_%28software%29) is a [compatibility layer](https://en.wikipedia.org/wiki/Compatibility_layer) capable of running [Microsoft Windows](https://en.wikipedia.org/wiki/Microsoft_Windows) applications on [Unix-like](https://en.wikipedia.org/wiki/Unix-like) [operating systems](https://en.wikipedia.org/wiki/Operating_system).

Wine does not use [emulation](https://en.wikipedia.org/wiki/Emulator), [binary translation](https://en.wikipedia.org/wiki/Binary_translation), or [virtualization](https://en.wikipedia.org/wiki/Virtualization) to operate. Instead, Wine provides an implementation of the [Win32 API](https://en.wikipedia.org/wiki/Windows_API) to applications that require it. As Wine's implementation of the Win32 API will naturally differ from what is provided by Microsoft Windows, applications may suffer behavioral, compatibility, or performance penalties when using Wine.

> **Warning:**
> - Wine is **not isolated** from your system: if *you* can access a file or resource with your user account, programs running in Wine *can too*—see [#Running Wine under a separate user account](Wine.md#running-wine-under-a-separate-user-account) and [Security#Sandboxing applications](Security/sandboxing-applications.md) for possible precautions.
> - Wine can also run [Malware](https://en.wikipedia.org/wiki/Malware)—see [Wine FAQ on Malware compatibility](https://gitlab.winehq.org/wine/wine/-/wikis/FAQ#is-wine-malware-compatible).

## Installation

Consult the [Wine User Guide](https://gitlab.winehq.org/wine/wine/-/wikis/Wine-User%27s-Guide#versions-of-wine) for an explanation about the differences between the Wine branches.

Then, [install](Help/Reading.md#installation-of-packages) Wine via one of the following packages:

- [wine](https://archlinux.org/packages/?name=wine) — Development (main) branch. **This is the recommended option if you are unsure.**
- [wine-staging](https://archlinux.org/packages/?name=wine-staging) — Experimental branch.
- [wine-stable](https://aur.archlinux.org/packages/wine-stable/) (AUR) — Stable releases (as designated by the upstream developers); for this branch, see [#Using 32-bit Wine builds](Wine.md#using-32-bit-wine-builds) for additional requirements.

> **Tip:** Consider installing [wine-gecko](https://archlinux.org/packages/?name=wine-gecko) and [wine-mono](https://archlinux.org/packages/?name=wine-mono) (preferably with the install reason [as dependencies](https://wiki.archlinux.org/title/Pacman#Installation_reason)) for applications that depend on Internet Explorer and .NET, respectively. These packages are not strictly required, as Wine will download the relevant files as needed; however, it is recommended to [manage them with pacman](System_maintenance.md#use-the-package-manager-to-install-software).

### Optional dependencies

Wine has numerous [optional dependencies](https://wiki.archlinux.org/title/PKGBUILD#optdepends), which may not be required for basic applications, but should be installed to provide functionality such as sounds, 3D graphics, video playback etc.

#### Sound

By default sound issues may arise when running Wine applications. Ensure only one sound device is selected in *winecfg*.

##### MIDI support

[MIDI](MIDI.md) was a quite popular system for video games music in the 90s. If you are trying out old games, it is not uncommon that the music will not play out of the box. Wine has excellent MIDI support. However you first need to make it work on your host system, as explained in [MIDI](MIDI.md). Last but not least you need to make sure Wine will use the correct MIDI output, though by default, no extra configuration may be required.

For MIDI tracks to play in-game, install Microsoft's General MIDI DLS Collection, DirectSound and DirectMusic using `winetricks gmdls dsound directmusic` or by searching for them on the dependency manager if using Bottles.

#### Other dependencies

Some applications may require additional packages [\[1\]](https://gitlab.winehq.org/wine/wine/-/wikis/Building-Wine#satisfying-build-dependencies).

- For encryption support, install [gnutls](https://archlinux.org/packages/?name=gnutls).
- For joystick and gamepad support, install [sdl2-compat](https://archlinux.org/packages/?name=sdl2-compat).
- For media playback programs, install [ffmpeg](https://archlinux.org/packages/?name=ffmpeg) and the packages in [GStreamer#Installation](GStreamer.md#installation).
- For [NTLM](https://en.wikipedia.org/wiki/NTLM) authentication, install [samba](https://archlinux.org/packages/?name=samba).

### In-prefix dependencies

Aside from system dependencies, many programs require additional fonts and DLLs to be installed to the Wine prefix [\[2\]](https://gitlab.winehq.org/wine/wine/-/wikis/FAQ#my-application-says-some-dll-or-font-is-missing-what-do-i-do). To satisfy these dependencies you can use [Winetricks](https://github.com/Winetricks/winetricks), a primitive "package manager" where each *verb* either installs something or applies a configuration tweak. There are two ways to use Winetricks:

- Through the CLI: Run `winetricks verb_name`.
- Through the GUI: Install [zenity](https://archlinux.org/packages/?name=zenity) or [kdialog](https://archlinux.org/packages/?name=kdialog) then run `winetricks`.

Due to conflicts between dependencies, you may not be able to create the "perfect" Windows installation that can run everything [\[3\]](https://github.com/Winetricks/winetricks/issues/1580#issuecomment-666604256) [\[4\]](https://github.com/Winetricks/winetricks/issues/469). Rather, you should treat prefixes as disposable (unless they contain important configurations or data) and use separate prefixes for programs with different dependencies. You can use the [#WINEPREFIX](Wine.md#wineprefix) environment variable to control which prefix the verbs act on.

Determining the verbs required by a program needs can require much trial and error. See the [Bottles dependency page](https://usebottles.com/database) for some of the more common dependencies, as well as the following program-specific resources:

- [Wine Application Database](https://appdb.winehq.org/). Official resource, but old and may be less maintained than others.
- [Lutris website](https://lutris.net/). If you are trying to run a game which happens to be featured on this site, you can click the drop-down menu and then *View install script* to see what Winetricks verbs are used by Lutris.
- [Bottles program repository](https://github.com/bottlesdevs/programs). Smaller, but not just games.
- [ProtonDB](https://www.protondb.com/). Although Proton has different compatibility than Wine (and you should probably just use Proton if you are on this site), the verbs commented by users may be of use.
  - You can also consult the source for the fast-moving [protonfixes](https://github.com/Open-Wine-Components/ULWGL-protonfixes/) tool that ships with [proton-ge-custom](https://github.com/GloriousEggroll/proton-ge-custom), but beware that it assumes the presence of additional Proton and GE patches that fix games.

If you find yourself spending a lot of time managing prefixes for games, it may be easier to use a third-party application that handles it for you.

### Third-party applications

These have their own communities and websites, and are **not supported** by the main Wine community. See [Wine Wiki](https://gitlab.winehq.org/wine/wine/-/wikis/Third-Party-Applications) for more details.

- **[Bottles](Bottles.md)** — Graphical prefix and runners manager for Wine based on GTK.
  <https://usebottles.com/> || [bottles](https://aur.archlinux.org/packages/bottles/) (AUR)

- **[CrossOver](CrossOver.md)** — Official paid version of Wine which provides a graphical interface and more comprehensive end-user support.
  <https://www.codeweavers.com/crossover> || [crossover](https://aur.archlinux.org/packages/crossover/) (AUR)

- **[Lutris](https://en.wikipedia.org/wiki/Lutris)** — Gaming launcher for all types of games, including Wine games (with prefix management), native Linux games and emulators.
  <https://lutris.net> || [lutris](https://archlinux.org/packages/?name=lutris)

- **Play.it** — Creates pacman [packages](https://wiki.archlinux.org/title/Pacman#Installing_packages) for games (also supports [DOSBox](DOSBox.md) and ScummVM games).
  <https://www.dotslashplay.it/> || [play.it](https://aur.archlinux.org/packages/play.it/) (AUR)

- **[PlayOnLinux](https://en.wikipedia.org/wiki/PlayOnLinux)** — Graphical prefix manager for Wine. Contains scripts to assist with program installation and configuration.
  <https://www.playonlinux.com> || [playonlinux](https://aur.archlinux.org/packages/playonlinux/) (AUR)

- **portproton** — Software for playing Microsoft Windows games and launchers.
  <https://linux-gaming.ru/> || [portproton](https://aur.archlinux.org/packages/portproton/) (AUR)

- **PyWinery** — Simple graphical prefix manager for Wine.
  <https://github.com/ergoithz/pywinery> || [pywinery](https://aur.archlinux.org/packages/pywinery/) (AUR)

- **Q4Wine** — Graphical prefix manager for Wine. Can export [Qt](Qt.md) themes into the Wine configuration for better integration.
  <https://sourceforge.net/projects/q4wine/> || [q4wine-git](https://aur.archlinux.org/packages/q4wine-git/) (AUR)

- **WINEgui** — A user-friendly WINE graphical interface.
  <https://gitlab.melroy.org/melroy/winegui> || [winegui](https://aur.archlinux.org/packages/winegui/) (AUR)

## Configuration

Configuring Wine is typically accomplished using:

- [control](https://gitlab.winehq.org/wine/wine/-/wikis/Commands/control) — Wine's implementation of the [Windows Control Panel](https://en.wikipedia.org/wiki/Control_Panel_%28Windows%29), which can be started by running `wine control`,
- [regedit](https://gitlab.winehq.org/wine/wine/-/wikis/Commands/regedit) — Wine's [registry](https://en.wikipedia.org/wiki/Windows_Registry) editing tool, which can be started by running `regedit`—see also [Useful Registry Keys](https://gitlab.winehq.org/wine/wine/-/wikis/Useful-Registry-Keys),
- [winecfg](https://gitlab.winehq.org/wine/wine/-/wikis/Commands/winecfg) — a [GUI](https://en.wikipedia.org/wiki/Graphical_user_interface) configuration tool for Wine, which can be started by running `winecfg`.

See [Programs](https://gitlab.winehq.org/wine/wine/-/wikis/Commands#programs) for the full list.

### WINEPREFIX

By default, Wine stores its configuration files and installed Windows programs in `~/.wine`. This directory is commonly called a "Wine prefix" or "Wine bottle". It is created/updated automatically whenever you run a Windows program or one of Wine's bundled programs such as *winecfg*. The prefix directory also contains a tree which your Windows programs will see as `C:` (the C-drive).

> **Note:** Wine prefixes are not forward compatible. New versions of Wine will automatically upgrade old prefixes if necessary, at which point they may become broken for old Wine versions. [\[5\]](https://github.com/GloriousEggroll/wine-ge-custom/releases/tag/7.0-GE-8-LoL)

You can override the location Wine uses for a prefix with the `WINEPREFIX` [environment variable](Environment_variables.md). This is useful if you want to use separate configurations for different Windows programs. The first time a program is run with a new Wine prefix, Wine will automatically create a directory with a bare C-drive and registry.

For example, if you run one program with `env WINEPREFIX=~/.win-a wine program-a.exe`, and another with `env WINEPREFIX=~/.win-b wine program-b.exe`, the two programs will each have a separate C-drive and separate registries.

> **Warning:** Wine prefixes are not [sandboxes](https://en.wikipedia.org/wiki/Sandbox_%28computer_security%29)! Programs running under Wine can still access the rest of the system! (for example, `Z:` is mapped to `/`, regardless of the Wine prefix).

To create a default prefix without running a Windows program or other GUI tool you can use:

```
$ env WINEPREFIX=~/.customprefix wineboot -u
```

### Fonts

If Wine applications have unreadable or missing fonts, you may not have any fonts installed. To easily link all of the system fonts so they are accessible from wine:

```
$ cd ${WINEPREFIX:-~/.wine}/drive_c/windows/Fonts && for i in /usr/share/fonts/**/*.{ttf,otf}; do ln -s "$i"; done
```

Wine uses FreeType to render fonts, and FreeType's defaults changed a few releases ago. Try using the following [environment variable](Environment_variables.md) when running programs in Wine:

```
FREETYPE_PROPERTIES="truetype:interpreter-version=35"
```

Another possibility is to [install Microsoft's TrueType fonts](Microsoft_fonts.md#installation) into your wine prefix. If this does not help, try running `winetricks corefonts` first, then `winetricks allfonts` as a last resort.

After running such programs, kill all Wine servers and run `winecfg`. Fonts should be legible now.

If the fonts look somehow smeared, run the following command to change a setting in the Wine registry:

```
$ wine reg add 'HKEY_CURRENT_USER\Software\Wine\X11 Driver' /v ClientSideWithRender /t REG_SZ /d N
```

For high resolution displays, you can adjust dpi values in winecfg.

See also [Font configuration#Applications without Fontconfig support](Font_configuration.md#applications-without-fontconfig-support).

#### Enable font smoothing

A good way to improve wine font rendering is to enable cleartype font smoothing. To enable "Subpixel smoothing (ClearType) RGB":

`/tmp/fontsmoothing.reg`
```
REGEDIT4

[HKEY_CURRENT_USER\Control Panel\Desktop]
"FontSmoothing"="2"
"FontSmoothingOrientation"=dword:00000001
"FontSmoothingType"=dword:00000002
"FontSmoothingGamma"=dword:00000578
```

```
$ WINE=${WINE:-wine} WINEPREFIX=${WINEPREFIX:-$HOME/.wine} $WINE regedit /tmp/fontsmoothing.reg 2> /dev/null
```

If you have installed [winetricks](https://archlinux.org/packages/?name=winetricks), there is a simpler way to do this:

```
winetricks fontsmooth=rgb
```

For more information, check [the original answer](https://askubuntu.com/a/219795)

### Desktop launcher menus

When a Windows application installer creates a shortcut Wine creates a [.desktop](Desktop_entries.md) file instead. The default locations for those files in Arch Linux are:

- Desktop shortcuts are put in `~/Desktop`
- Start menu shortcuts are put in `~/.local/share/applications/wine/Programs/`

> **Note:** Wine does not support installing Windows applications for all users, so it will not put *.desktop* files in `/usr/share/applications`. See WineHQ bug [11112](https://bugs.winehq.org/show_bug.cgi?id=11112)

> **Tip:** If menu items were *not* created while installing software or have been lost, `wine winemenubuilder` may be of some use.

#### Creating menu entries for Wine utilities

By default, installation of Wine does not create desktop menus/icons for the software which comes with Wine (e.g. for *winecfg*, *winebrowser*, etc). This can be achieved by installing [wine-installer](https://aur.archlinux.org/packages/wine-installer/) (AUR) or [wine-installer-git](https://aur.archlinux.org/packages/wine-installer-git/) (AUR) meta-package (the latter has no additional dependencies), otherwise these instructions will add entries for these applications.

First, install a Windows program using Wine to create the base menu. After the base menu is created, you can create the following files in `~/.local/share/applications/wine/`:

`wine-browsedrive.desktop`
```
[Desktop Entry]
Name=Browse C: Drive
Comment=Browse your virtual C: drive
Exec=wine winebrowser c:
Terminal=false
Type=Application
Icon=folder-wine
Categories=Wine;
```

`wine-uninstaller.desktop`
```
[Desktop Entry]
Name=Uninstall Wine Software
Comment=Uninstall Windows applications for Wine
Exec=wine uninstaller
Terminal=false
Type=Application
Icon=wine-uninstaller
Categories=Wine;
```

`wine-winecfg.desktop`
```
[Desktop Entry]
Name=Configure Wine
Comment=Change application-specific and general Wine options
Exec=winecfg
Terminal=false
Icon=wine-winecfg
Type=Application
Categories=Wine;
```

And create the following file in `~/.config/menus/applications-merged/`:

`wine.menu`
```
<!DOCTYPE Menu PUBLIC "-//freedesktop//DTD Menu 1.0//EN"
"http://www.freedesktop.org/standards/menu-spec/menu-1.0.dtd">
<Menu>
  <Name>Applications</Name>
  <Menu>
    <Name>wine-wine</Name>
    <Directory>wine-wine.directory</Directory>
    <Include>
      <Category>Wine</Category>
    </Include>
  </Menu>
</Menu>
```

If these settings produce a ugly/non-existent icon, it means that there are no icons for these launchers in the icon set that you have enabled. You should replace the icon settings with the explicit location of the icon that you want. Clicking the icon in the launcher's properties menu will have the same effect. A great icon set that supports these shortcuts is [gnome-colors-icon-theme](https://aur.archlinux.org/packages/gnome-colors-icon-theme/) (AUR).

#### Removing menu entries

Menu entries created by Wine are located in `~/.local/share/applications/wine/Programs/`. Remove the program's *.desktop* entry to remove the application from the menu.

In addition to remove unwanted extensions binding by Wine, execute the following commands: [\[6\]](https://gitlab.winehq.org/wine/wine/-/wikis/FAQ#how-do-i-clean-the-open-with-list)

```
$ rm ~/.local/share/mime/packages/x-wine*
$ rm ~/.local/share/applications/wine-extension*
$ rm ~/.local/share/icons/hicolor/*/*/application-x-wine-extension*
$ rm ~/.local/share/mime/application/x-wine-extension*
```

Sometimes you should also remove `wine-*.menu` files from `/.config/menus/` to completely remove items from Wine submenu in KDE.

### Appearance

A similar to XP-looking theme can be [downloaded](https://archive.org/download/zune-desktop-theme/ZuneDesktopTheme.msi). To install it, see [this upstream wiki article](https://gitlab.winehq.org/wine/wine/-/wikis/Wine-User's-Guide#running-msi-files). Lastly, use *winecfg* to select it.

> **Note:** The theme linked above can only be installed on 32-bit prefixes with Windows XP as the prefix version. To install it on 64-bit prefixes, you might want to create a temporary 32-bit prefix, install the theme and copy the `Zune` folder and `Zune.theme` files from `drive_c/Windows/Resources/Themes` in that prefix to the same location in your usual prefix.

Wine staging users may instead want to try enabling the option *Enable GTK3 Theming* under the Staging section of *winecfg* for a theme that matches the current GTK theme.

### Printing

In order to use your installed printers (both local and network) with wine applications (e.g. MS Word), install the [libcups](https://archlinux.org/packages/?name=libcups) package, reboot wine (*wineboot*) and restart your wine application.

### Networking

After installation, the [gnutls](https://archlinux.org/packages/?name=gnutls) package may need to be [installed](Help/Reading.md#installation-of-packages) for applications making TLS or HTTPS connections to work.

For ICMP (ping), Wine may need the network access as described in the [WineHQ FAQ](https://gitlab.winehq.org/wine/wine/-/wikis/FAQ#failed-to-use-icmp-network-ping-this-requires-special-permissions):

```
# setcap cap_net_raw+epi /usr/bin/wine-preloader
```

If issues arise after this (such as an unhandled exception or privileged instruction), remove via:

```
# setcap -r /usr/bin/wine-preloader
```

## Usage

> **Warning:** Do not run or install Wine applications as root! See [Wine FAQ](https://gitlab.winehq.org/wine/wine/-/wikis/FAQ#should-i-run-wine-as-root) for details.

See [Wine User's Guide](https://gitlab.winehq.org/wine/wine/-/wikis/Wine-User's-Guide#using-wine) for general information on Wine usage.

See [Wine Application Database (AppDB)](https://appdb.winehq.org/) for additional information on specific Windows applications in Wine.

### Wayland

The [Wayland](Wayland.md) graphics driver is enabled by default, but the [X11](Xorg.md) driver still takes precedence if both are available [\[7\]](https://gitlab.winehq.org/wine/wine/-/releases/wine-10.0#wayland-driver).

To force using the Wayland driver in that case, make sure that the `DISPLAY` environment variable is unset:

```
$ env -u DISPLAY wine example.exe
```

To force Wayland prefix-wide, add a string value with name `Graphics` and data `wayland` in `HKEY_CURRENT_USER\Software\Wine\Drivers` using the following command:

```
$ wine reg add 'HKEY_CURRENT_USER\Software\Wine\Drivers' /v Graphics /d 'wayland'
```

### Stop running Wine

Stopping started executables, `wine` with Ctrl+Z or `wineconsole` with Ctrl+C, might leave processes running in the background. See for example:

```
$ ps -xo pid,cmd
    PID CMD
    297 -bash
    933 /usr/bin/wineserver
    939 C:\windows\system32\services.exe
    942 C:\windows\system32\winedevice.exe
    950 C:\windows\system32\explorer.exe /desktop
    954 C:\windows\system32\winedevice.exe
    965 C:\windows\system32\plugplay.exe
    977 C:\windows\system32\svchost.exe -k LocalServiceNetworkRestricted
    984 C:\windows\system32\rpcss.exe
    997 mbserver.exe
   1017 start.exe /exec
   1019 C:\windows\system32\conhost.exe --unix --width 169 --height 40 --server 0x10
   1021 Z:\home\wineuser\mbserver.exe
   1030 ps -xo pid,cmd
```

All running `wine` and `wineconsole` processes are stopped at once using the [wineserver -k](https://gitlab.winehq.org/wine/wine/-/wikis/Wine-User's-Guide#-k-n) command. For example:

```
$ wineserver -k 15
```

This command is `WINEPREFIX`-dependent, so when using a custom Wine prefix, run:

```
$ WINEPREFIX=~/wine/my-prefix wineserver -k
```

An equivalent command to gracefully finish both executables in the above example is:

```
$ kill 997 1021
```

### 32-bit Windows applications

Upstream Wine supports three ways of running 32-bit Windows applications on a 64-bit system:

- `WINEARCH=win32` which runs Wine as a 32-bit Linux application in a 32-bit prefix.
- "Old WoW64", which runs Wine as a 32-bit Linux application in a 64-bit prefix. This allows 32-bit and 64-bit applications to coexist in the same prefix.
- "New WoW64". which runs Wine as a 64-bit Linux application in a 64-bit prefix. 32-bit Windows applications are supported via thunking to 64-bit Wine code. This is most similar to [WoW64](https://en.wikipedia.org/wiki/WoW64) on Windows.

Since Wine [10.8-2](https://archlinux.org/news/transition-to-the-new-wow64-wine-and-wine-staging/), Arch Linux enables the new WoW64 mode. Most 32-bit Windows applications will install and run without any additional steps needed.

#### Using 32-bit Wine builds

While the new WoW64 mode will work for most applications, it has a few limitations:

- Any existing 32-bit `WINEPREFIX` will no longer work, and should be recreated as 64-bit. Then 32-bit applications can be installed into it.
- A known limitation of the new WoW64 mode is reduced performance for 32-bit applications that use OpenGL directly. ([Bug report](https://bugs.winehq.org/show_bug.cgi?id=55981)).
- A few 32-bit Windows applications do not work correctly in WoW64 mode (under either wine or Windows).

As a workaround, [wine32](https://aur.archlinux.org/packages/wine32/) (AUR) is an alternate wine package that provides 32-bit builds of wine. The [wine-stable](https://aur.archlinux.org/packages/wine-stable/) (AUR) package also currently provides a 32-bit build. These packages require the host system to have 32-bit versions of libraries installed for Wine to be able to run 32-bit applications. Some common 32-bit libraries are listed below. When installing other libraries listed on this page (e.g. those listed in [#Other dependencies](Wine.md#other-dependencies)), you should also install the corresponding `lib32-` package if you are running a 32-bit application.

##### Graphics drivers

You need to install the 32-bit version of your [OpenGL graphics driver](https://wiki.archlinux.org/title/OpenGL_graphics_driver).

A good sign that your drivers are inadequate or not properly configured is when Wine reports the following in your terminal window:

```
Direct rendering is disabled, most likely your OpenGL drivers have not been installed correctly
```

> **Note:** You might need to restart [Xorg](Xorg.md) after having installed the correct library.

##### Sound

Install the correct packages for the audio driver you want to use:

- For [ALSA](Advanced_Linux_Sound_Architecture.md) install [lib32-alsa-lib](https://archlinux.org/packages/?name=lib32-alsa-lib) and [lib32-alsa-plugins](https://archlinux.org/packages/?name=lib32-alsa-plugins)
- For [PulseAudio](PulseAudio.md) install [lib32-libpulse](https://archlinux.org/packages/?name=lib32-libpulse)
- For [PipeWire](PipeWire.md) install [lib32-pipewire](https://archlinux.org/packages/?name=lib32-pipewire) and either:
  - [pipewire-pulse](https://archlinux.org/packages/?name=pipewire-pulse) and [lib32-libpulse](https://archlinux.org/packages/?name=lib32-libpulse) to use PulseAudio as a frontend.
  - [pipewire-alsa](https://archlinux.org/packages/?name=pipewire-alsa), [lib32-alsa-lib](https://archlinux.org/packages/?name=lib32-alsa-lib), and [lib32-alsa-plugins](https://archlinux.org/packages/?name=lib32-alsa-plugins) to use ALSA as a frontend.
- For [OSS](Open_Sound_System.md) install [lib32-alsa-oss](https://aur.archlinux.org/packages/lib32-alsa-oss/) (AUR)

If *winecfg* still fails to detect the audio driver (*Selected driver: (none)*), [configure it via the registry](https://gitlab.winehq.org/wine/wine/-/wikis/Wine-User's-Guide#using-regedit). For example, to provide full access to the sound hardware (sound playback and mic): open *regedit*, look for the key *HKEY_CURRENT_USER > Software > Wine > Drivers*, add a string called *Audio* and give it the value `alsa`. Also, it may help to [recreate the prefix](Wine.md#wineprefix).

##### WINEARCH

> **Note:** Setting `WINEARCH` no longer works with the [wine](https://archlinux.org/packages/?name=wine) or [wine-staging](https://archlinux.org/packages/?name=wine-staging) packages, only [wine-stable](https://aur.archlinux.org/packages/wine-stable/) (AUR) and [wine32](https://aur.archlinux.org/packages/wine32/) (AUR).

If supported, you can use `WINEARCH` with `WINEPREFIX` to make separate `win32` and `win64` (old WoW64) environments:

```
$ WINEARCH=win32 WINEPREFIX=~/win32 winecfg
$ WINEPREFIX=~/win64 winecfg
```

You can also use `WINEARCH` in combination with other Wine programs, such as *winetricks* (using Steam as an example):

```
WINEARCH=win32 WINEPREFIX=~/.local/share/wineprefixes/steam winetricks steam
```

In order to see the architecture of an existing prefix you can check its registry file. The command below reads the system registry of the `~/.wine` prefix and returns `#arch=win32` or `#arch=win64` depending on the architecture type:

```
$ grep '#arch' ~/.wine/system.reg
```

## Tips and tricks

### Winetricks

[Winetricks](https://gitlab.winehq.org/wine/wine/-/wikis/Winetricks) is a collection of helper scripts to allow easier management of Wine prefixes. It provides easy ways to install additional components (such as DirectX, proprietary Microsoft fonts and Visual C++ Redistributables), configure Windows settings (such as the Windows version seen by apps and font smoothing settings), as well as easy access to `winecfg`, the "Add/Remove Programs" dialog and many more.

[Install](Help/Reading.md#installation-of-packages) the [winetricks](https://archlinux.org/packages/?name=winetricks) package (or alternatively [winetricks-git](https://aur.archlinux.org/packages/winetricks-git/) (AUR)). Then run it with:

```
$ winetricks
```

If Winetricks is ran without additional arguments, it will try to use a graphical user interface (GUI) by default. Install either [zenity](https://archlinux.org/packages/?name=zenity) for a GTK-based GUI or [kdialog](https://archlinux.org/packages/?name=kdialog) for a Qt-based GUI.

> **Note:** As of July 2026, the Qt-based GUI in Winetricks is quite poor (lacks some features / visual indicators that are only present in the GTK-based GUI). It is therefore recommended to use the GTK-based GUI even in desktop environments such as KDE Plasma.
>
> To override the GUI used by Winetricks, run it with `winetricks --gui=zenity`.

#### Protontricks

For games on Steam (via the Proton compatibility layer), [Protontricks](https://github.com/Matoking/protontricks) is also available, featuring automatic detection of Steam games and their Proton prefixes.

[Install](Help/Reading.md#installation-of-packages) the [protontricks](https://archlinux.org/packages/?name=protontricks) package (or alternatively [protontricks-git](https://aur.archlinux.org/packages/protontricks-git/) (AUR)). Then run it with:

```
$ protontricks
```

> **Tip:** It is recommended to install the optional dependency [yad](https://archlinux.org/packages/?name=yad) (preferably [as a dependency](https://wiki.archlinux.org/title/Pacman#Installation_reason)) to show game icons in the game selection dialog when using Protontricks.

### Wineconsole

Often you may need to run *.exe'*s to patch game files, for example a widescreen mod for an old game, and running the *.exe* normally through Wine might yield nothing happening. In this case, you can open a terminal and run the following command:

```
$ wineconsole cmd
```

Then navigate to the directory and run the *.exe* file from there.

### Performance

#### CSMT

CSMT is a technology used by Wine to use a separate thread for the OpenGL calls to improve performance noticeably. Since Wine 3.2, CSMT is enabled by default.

Note that CSMT may actually hurt performance for some applications - if this is the case, disable it by running `wine regedit` and set the DWORD value for *HKEY_CURRENT_USER -> Software > Wine > Direct3D > csmt* to 0x00 (disabled).

Further information:

[Phoronix Forum discussion](https://www.phoronix.com/forums/showthread.php?93967-Wine-s-Big-Command-Stream-D3D-Patch-Set-Updated/page3&s=7775d7c3d4fa698089d5492bb7b1a435) with the CSMT developer Stefan Dösinger

#### Force OpenGL mode in games

Some games might have an OpenGL mode which *may* perform better than their default DirectX mode. While the steps to enable OpenGL rendering is *application specific*, many games accept the `-opengl` parameter.

```
$ wine /path/to/3d_game.exe -opengl
```

You should of course refer to your application's documentation and Wine's [AppDB](https://appdb.winehq.org) for such application specific information.

#### DXVK

[DXVK](https://github.com/doitsujin/dxvk) is an implementation of DirectX 8, 9, 10, and 11 over Vulkan. It beats the WineD3D driver in performance and compatibility for most games. It does not support DirectX 12, see [#VKD3D-Proton](Wine.md#vkd3d-proton) instead. DXVK and VKD3D-Proton can and should be installed alongside each other to be able to support all DirectX versions.

To install the latest version, use [#Winetricks](Wine.md#winetricks):

```
$ WINEPREFIX=your-prefix winetricks dxvk
```

You can also specify a version to install. For example, to install a DXVK version with [relaxed requirements](https://github.com/doitsujin/dxvk/wiki/Driver-support#dxvk-1103), use:

```
$ WINEPREFIX=your-prefix winetricks dxvk1103
```

Alternatively, install [dxvk-mingw](https://aur.archlinux.org/packages/dxvk-mingw/) (AUR) or [dxvk-bin](https://aur.archlinux.org/packages/dxvk-bin/) (AUR). Then run the following command to activate it in your Wine prefix (by default `~/.wine`):

```
$ WINEPREFIX=your-prefix setup_dxvk install --symlink
```

While using DXVK with a dual graphics setup, Wine prefers the dedicated GPU. On laptops for power saving, this can be overridden:

```
$ VK_DRIVER_FILES=/usr/share/vulkan/icd.d/your_driver.json wine executable
```

#### VKD3D-Proton

[VKD3D-Proton](https://github.com/HansKristian-Work/vkd3d-proton) is a fork of [VKD3D](https://gitlab.winehq.org/wine/vkd3d/-/wikis/home) which aims to implement the full Direct3D 12 API using Vulkan. The project serves as the development effort for Direct3D 12 support in Proton improving performance and compatibility for DirectX 12 games.

> **Tip:** Despite having Proton in its name, the DLLs work perfectly with the normal version of Wine and function alongside [#DXVK](Wine.md#dxvk).

To install the latest version, use [#Winetricks](Wine.md#winetricks):

```
$ WINEPREFIX=your-prefix winetricks vkd3d
```

Alternatively, install [vkd3d-proton-mingw](https://aur.archlinux.org/packages/vkd3d-proton-mingw/) (AUR) or [vkd3d-proton-bin](https://aur.archlinux.org/packages/vkd3d-proton-bin/) (AUR). Then run the following command to activate it in your Wine prefix (by default `~/.wine`):

```
$ WINEPREFIX=your-prefix setup_vkd3d_proton install --symlink
```

> **Tip:** For [AMDGPU](AMDGPU.md) users **only**: when paired with [Gamescope](Gamescope.md), DXVK v2.1+ offers support for [HDR10](https://en.wikipedia.org/wiki/HDR10) displays. See [HDR monitor support](https://wiki.archlinux.org/title/HDR_monitor_support) for details.

#### Synchronization primitives

Some games heavily use Windows synchronization objects to run multi-threaded workloads. Wine provides a user-space implementation through *wineserver*, but it usually worsens performance in CPU-bound scenarios. There are 3 alternative implementations—[NTSync](Wine.md#ntsync), [FSync](Wine.md#fsync), and [ESync](Wine.md#esync)—that improve performance, but you should use only one of them at a time.

> **Tip:** Stick to NTSync unless an application behaves in a problematic way with it enabled.

> **Note:**
> - The Wine developers have no plans to add ESync or FSync because since Wine 10.16 the full version of NTSync has been added and enabled by default.
> - When using either ESync or FSync, some performance degradations—compared to NTSync—might happen in some applications (mainly games).

[MangoHud](MangoHud.md) can be used to check the status of current synchronization method with the option *winesync* enabled in its configuration file.

##### NTSync

[NTSync](https://www.youtube.com/watch?v=NjU4nyWyhU8) is an in-kernel implementation of synchronization primitives.

Compared to ESync and FSync, NTSync more closely translates the behavior of the Microsoft Windows NT kernel implementation, with performance on par with FSync or even smoother. NTSync is more accurate than ESync or FSync without performance degradation.

- Available if you use a kernel version [starting from 6.14](https://kernelnewbies.org/Linux_6.14#NT_synchronization_primitive_driver_for_faster_games). All [officially supported kernels](Kernel.md#officially-supported-kernels) ship with the NTSync module ready to be used (disabled by default).
- Starting from package version 11.14-2 [\[8\]](https://gitlab.archlinux.org/archlinux/packaging/packages/wine/-/commit/51a9d147f9a414219656c76f1930a2950b37cb53)[\[9\]](https://gitlab.archlinux.org/archlinux/packaging/packages/wine-staging/-/commit/71b686ca74e453c7599daf538b967342df7ac1b3), in official *Arch Linux* Wine packages ([wine](https://archlinux.org/packages/?name=wine) and [wine-staging](https://archlinux.org/packages/?name=wine-staging)), the NTSync kernel module will be automatically loaded if supported by the running kernel.
- All the following support and use NTSync by default (if the kernel module is loaded) starting from the relevant versions:
  - Official Valve Proton: [version 11.0-1](https://github.com/ValveSoftware/Proton/commit/9abd0b105d803aa4254f67a0b8c65b61bbdfee64)
  - Proton-CachyOS: [version 10.0-20260312](https://github.com/CachyOS/proton-cachyos/releases/tag/cachyos-10.0-20260312-slr#:~:text=ntsync%20has%20been%20enabled%20by%20default.%20It%20can%20still%20be%20disabled%20when%20required%20with%20PROTON_USE_NTSYNC%3D0.)
  - Proton-EM: [version 10.0-27](https://github.com/Etaash-mathamsetty/Proton/releases/tag/EM-10.0-27#:~:text=Enabled%20NTSync%20by%20default)
  - Proton-GE: [version GE-Proton10-10](https://github.com/GloriousEggroll/proton-ge-custom/releases/tag/GE-Proton10-10#:~:text=ntsync%20now%20enabled%20by%20default%2C%20will%20be%20used%20if%20kernel%20supports%20it)

If not pulled as a dependency already, the package [ntsync-autoload](https://archlinux.org/packages/?name=ntsync-autoload) can be manually installed to load NTSync automatically at boot.

> **Tip:** NTSync does not require setting additional configuration after the module has been loaded. To check if it is working, use `lsof /dev/ntsync` in a terminal while an application is running.

> **Note:** Custom variants of Wine and Proton may not engage with NTSync automatically. Check your fork's information about NTSync to be sure.

##### FSync

FSync is an in-kernel Futex2-based implementation of synchronization primitives.

It should generally have better performance than ESync.

- Available if you use a kernel version [starting from 5.16](https://kernelnewbies.org/Linux_5.16#New_futex_waitv.28.29_system_call_for_faster_game_performance).
- Not included in [wine](https://archlinux.org/packages/?name=wine); you will need a patched version.
- Enabled by default in [Proton](Steam.md#proton-steam-play).

To enable FSync, [export](Environment_variables.md) the following [environment variable](Environment_variables.md) before running patched Wine:

```
WINEFSYNC=1
```

##### ESync

ESync is a user-space eventfd-based synchronization.

- Not included in [wine](https://archlinux.org/packages/?name=wine); you will need a patched version.
- Enabled by default in [Proton](Steam.md#proton-steam-play), unless FSync is available.

To enable ESync, [export](Environment_variables.md) the following [environment variable](Environment_variables.md) before running patched Wine:

```
WINEESYNC=1
```

### Stop Wine from creating file associations

Every time Wine creates or updates a prefix it might set some app as the default app for your system (such as a text editor or a web browser).

To disable this behavior, [follow upstream's advice](https://gitlab.winehq.org/wine/wine/-/wikis/FAQ#how-can-i-prevent-wine-from-changing-the-filetype-associations-on-my-system-or-adding-unwanted-menu-entriesdesktop-links).

#### Unregister existing Wine file associations

[Follow upstream's advice](https://gitlab.winehq.org/wine/wine/-/wikis/FAQ#how-do-i-clean-the-open-with-list) to unregister all current file associations created by Wine.

### Execute Windows binaries with Wine implicitly

The [wine](https://archlinux.org/packages/?name=wine) package installs a *binfmt* file which will allows you to run Windows programs directly, e.g. `./myprogram.exe` will launch as if you had typed `wine ./myprogram.exe`. Service starts by default on boot, if you have not rebooted after installing Wine you can [start](Help/Reading.md#control-of-systemd-units) `systemd-binfmt.service` to use it right away.

> **Note:** Make sure the Windows binary is [executable](Help/Reading.md#make-executable), otherwise the binary will not run.

### Dual Head with different resolutions

Installing [libxinerama](https://archlinux.org/packages/?name=libxinerama) might fix dual-head issues with wine (for example, unclickable buttons and menus of application in the right most or bottom most monitor, not redrawable interface of application in that zone, dragging mouse cursor state stucked after leaving application area).

### Burning optical media

To burn CDs or DVDs, you will need to load the `sg` [kernel module](Kernel_module.md).

### Proper mounting of optical media images

Some applications will check for the disc to be in drive. They may check for data only, in which case it might be enough to configure the corresponding path as being a CD-ROM drive in *winecfg*. However, other applications will look for a name and/or a serial number, in which case the image has to be mounted with these special properties.

Some virtual drive tools do not handle these metadata, like fuse-based virtual drives (Acetoneiso for instance). [CDemu](CDemu.md) will handle it correctly.

### Show FPS overlay in games

Wine features an embedded FPS monitor which works for all graphical applications if the environment variable `WINEDEBUG=fps` is set. This will output the framerate to stdout. You can display the FPS on top of the window thanks to *osd_cat* from the [xosd](https://archlinux.org/packages/?name=xosd) package. See [winefps.sh](https://gist.github.com/anonymous/844aefd70bb50bf72b35) for a helper script.

### Running Wine under a separate user account

> **Warning:** This is not a proper sandboxing solution and will only protect your home directory using filesystem permissions. If you want a sandbox you should use something like [firejail](Firejail.md) or [bubblewrap](Bubblewrap.md), which do not come with the downsides of requiring rootful Xorg or having audio issues.

It may be desirable to run Wine under a specifically created user account in order to reduce concerns about Windows applications having access to your home directory.

First, create a [user account](Users_and_groups.md) for Wine:

```
# useradd -m -s /bin/bash wineuser
```

Now switch to another TTY and start your X WM or DE as you normally would or keep reading...

> **Note:** The following approach only works when enabling root for Xorg. See [Xorg#Rootless Xorg](Xorg.md#rootless-xorg) for more information on how to execute the `xhost` command under your main user.

Afterwards, in order to open Wine applications using this new user account you need to add the new user to the X server permissions list:

```
$ xhost +SI:localuser:wineuser
```

Finally, you can run Wine via the following command, which uses `env` to launch Wine with the environment variables it expects:

```
$ sudo -u wineuser env HOME=/home/wineuser USER=wineuser USERNAME=wineuser LOGNAME=wineuser wine arguments
```

It is possible to automate the process of running Windows applications with Wine via this method by using a shell script as follows:

`/usr/local/bin/runaswine`
```
#!/bin/sh
xhost +SI:localuser:wineuser
sudo -u wineuser env HOME=/home/wineuser USER=wineuser USERNAME=wineuser LOGNAME=wineuser wine "$@"
```

Wine applications can then be launched via:

```
$ runaswine "C:\path\to\application.exe"
```

In order to not be asked for a password each time Wine is run as another user the following entry can be added to the sudoers file: `mainuser ALL=(wineuser) NOPASSWD: ALL`. See [Sudo#Configuration](Sudo.md#configuration) for more information.

It is recommended to run `winecfg` as the Wine user and remove all bindings for directories outside the home directory of the Wine user in the "Desktop Integration" section of the configuration window so no program run with Wine has read access to any file outside the special user's home directory.

Keep in mind that audio will probably be non-functional in Wine programs which are run this way if [PulseAudio](PulseAudio.md) is used. See [PulseAudio/Examples#Allowing multiple users to share a PulseAudio daemon](PulseAudio/Examples/allowing-multiple-users-to-share-a-pulseaudio-daemon.md) for information about allowing the Wine user to access the PulseAudio daemon of the principal user.

### Temp directory on tmpfs

To prevent Wine from writing its temporary files to a physical disk, one can define an alternative location, like *tmpfs*. Remove Wine's default directory for temporary files and creating a symlink:

```
$ rm -r ~/.wine/drive_c/users/$USER/Temp ~/.wine/drive_c/windows/temp
$ ln -s /tmp/ ~/.wine/drive_c/users/$USER/Temp
$ ln -s /tmp/ ~/.wine/drive_c/windows/temp
```

### Prevent installing Mono/Gecko

If Gecko and/or Mono are not present on the system nor in the Wine prefix, Wine will prompt to download them from the internet. If you do not need Gecko and/or Mono, you might want to disable this dialog, by setting the `WINEDLLOVERRIDES` [environment variable](Environment_variables.md) to `mscoree=d;mshtml=d`.

### Remove Wine file bindings

For security reasons it may be useful to remove the preinstalled Wine bindings so Windows applications cannot be launched directly from a file manager or from the browser (Firefox offers to open EXE files directly with Wine!). If you want to do this, you may add the following [NoExtract](https://wiki.archlinux.org/title/Pacman#Skip_files_from_being_installed_to_system) lines in `/etc/pacman.conf`:

```
NoExtract = usr/lib/binfmt.d/wine.conf
NoExtract = usr/share/applications/wine.desktop
```

### WineASIO

If you need [professional audio](Professional_audio.md) support under Wine you can use [wineasio](https://aur.archlinux.org/packages/wineasio/) (AUR) which provides an [Audio Stream Input/Output](https://en.wikipedia.org/wiki/Audio_Stream_Input/Output) (ASIO) interface for Wine that you can then use with [JACK](JACK_Audio_Connection_Kit.md).

In order to use WineASIO you must [install](Help/Reading.md#installation-of-packages) the [realtime-privileges](https://archlinux.org/packages/?name=realtime-privileges) package and add yourself to the `realtime` [user group](Users_and_groups.md#group-management).

Next you need to register WineASIO in your desired [Wine prefix](Wine.md#wineprefix). Register the 32-bit:

```
$ regsvr32 /usr/lib32/wine/i386-windows/wineasio32.dll
```

and/or 64-bit version:

```
$ wine64 regsvr32 /usr/lib/wine/x86_64-windows/wineasio64.dll
```

### Disable starting explorer.exe

If you run a text mode ([Command User Interface](https://gitlab.winehq.org/wine/wine/-/wikis/Wine-User's-Guide#text-mode-programs-cui-console-user-interface)) executable without X installed, these errors might appear while starting the executable:

```
0060:err:winediag:nodrv_CreateWindow Application tried to create a window, but no driver could be loaded.
0060:err:winediag:nodrv_CreateWindow L"The explorer process failed to start."
0060:err:systray:initialize_systray Could not create tray window
```

This is because `wine` by default starts explorer.exe. Even `wineconsole` starts `explorer.exe /desktop` according to `ps` output.

Starting explorer including systray can be disabled with this environment setting:

```
$ WINEDLLOVERRIDES="explorer.exe=d" wine program.exe
```

Depending on your CUI program, you might be able to use it with lowest memory footprint by disabling services.exe too:

```
$ WINEDLLOVERRIDES="explorer.exe,services.exe=d" wine program.exe
```

## Troubleshooting

See [Wine User's Guide](https://gitlab.winehq.org/wine/wine/-/wikis/Wine-User's-Guide#troubleshooting--reporting-bugs) and [Wine FAQ](https://gitlab.winehq.org/wine/wine/-/wikis/FAQ) (especially its [Troubleshooting](https://gitlab.winehq.org/wine/wine/-/wikis/FAQ#troubleshooting) section) for general tips.

Also refer to the [Wine AppDB](https://appdb.winehq.org/) for an advice on specific applications.

### General installation issues

Each [Wine prefix](Wine.md#wineprefix) has a lot of persistent state, between the installed programs and the registry. The first step to troubleshooting issues with program installation should be to either create an isolated prefix, or clear the default prefix via `rm -rf ~/.wine`. The latter will delete any of the programs and settings you have added to the default prefix.

### Error loading libc.so.6

You might get the following error when running wine:

`$ wine cmd`
```
/usr/bin/wine: error while loading shared libraries: libc.so.6: cannot create shared object descriptor: Operation not permitted
```

This is caused by the syscall to `mmap2` failing:

```
mmap2(NULL, 8192, PROT_READ|PROT_WRITE, MAP_PRIVATE|MAP_ANONYMOUS, -1, 0) = -1 EPERM (Operation not permitted)
```

This is a known [bug in the kernel](https://bugzilla.kernel.org/show_bug.cgi?id=198355).

Changing the `vm.mmap_min_addr` [sysctl](Sysctl.md) value from the default of `65536` seems to fix the problem:

```
# sysctl -w vm.mmap_min_addr=32768
```

### Xwayland problems

If you use Wine under [Xwayland](Wayland.md#xwayland), you can activate the option for "Emulating a virtual desktop" in the Graphics Tab in winecfg, to avoid problems with:

- flickering;
- wrong window location;
- wrong mouse cursor location and clicks;
- keyboard detection.

If disabling the Virtual Desktop left you unable to interact with the winecfg window with mouse & keyboard anymore, you can explicitly start winecfg on a Virtual Desktop anyway and reenable it with:

```
$ wine explorer /desktop=name,800x600 winecfg
```

When starting GUI windows (eg. winecfg) with Wayland and none are displayed with these errors in console:

`$ wine winecfg`
```
Authorization required, but no authorization protocol specified

008c:err:winediag:nodrv_CreateWindow Application tried to create a window, but no driver could be loaded.
008c:err:winediag:nodrv_CreateWindow L"The explorer process failed to start."
008c:err:systray:initialize_systray Could not create tray window
```

You may try setting the `DISPLAY` variable to `:1`:

```
$ DISPLAY=:1 wine winecfg
```

### Keyboard input not working

This could be caused by the window manager not switching focus. In the *Graphics* tab of *winecfg*, disable the 'Allow the window manager...' options, or set windowed mode with 'Emulate a virtual desktop'.

- Some suggest to toggle all the *Window settings*, click *Apply*, then change them back. If that does not work, try the above.

If the keyboard does not work after unfocusing the application, try editing the registry:

- Under `HKEY_CURRENT_USER\Software\Wine\X11 Driver`, add a string value `UseTakeFocus` and set it to `N`.
- Alternatively, you can use winetricks to set the value:
  ```
  $ winetricks usetakefocus=n
  ```

  or use wine reg
  ```
  $ wine reg add 'HKEY_CURRENT_USER\Software\Wine\X11 Driver' /t REG_SZ /v UseTakeFocus /d N /f
  ```

### Application fails to start

Some older games and applications assume that the current [working directory](https://en.wikipedia.org/wiki/Working_directory) is the same as that which the executable is in. Launching these executables from other locations will prevent them from starting correctly. Use `cd path_containing_exe` before invoking Wine to rule this possibility out.

### EA App fails to launch games

If the total size of the [environment variable](Environment_variables.md) block exceeds ~32768 characters, when attempting to launch any game from the EA App, an error popup will appear instead (the message has changed through the versions: usually it's a generic "Failed to launch game", but other times it's been "The game hasn't released yet").

This is an issue with the application itself, not Wine. The only way to work around this issue is to unset the large environment variables in your system so that the total size doesn't exceed the threshold. Note that Wine intentionally does not import some environment variables, which alleviates the issue.[\[10\]](https://gitlab.winehq.org/wine/wine/-/blob/a99dc1a779c392980aed0ff12149a2b33966693e/dlls/ntdll/unix/env.c#L343-359) It is also possible to prevent specific environment variables from being imported by setting an environment variable with the same key prefixed with `WINE_HOST_`.[\[11\]](https://gitlab.winehq.org/wine/wine/-/blob/baeb97c3572bfcc41b0c13c8e93aa09ae15b7c35/dlls/ntdll/unix/env.c#L884)

## See also

- [Wine Homepage](https://www.winehq.org/)
- [Wine Wiki](https://gitlab.winehq.org/wine/wine/-/wikis/home)
- [Wine Application Database (AppDB)](https://appdb.winehq.org/) - Information about running specific Windows applications (Known issues, ratings, guides, etc tailored to specific applications)
- [Wine Forums](https://forum.winehq.org/) - A great place to ask questions *after* you have looked through the FAQ and AppDB
- [Gentoo:Wine](https://wiki.gentoo.org/wiki/Wine)
- [Darling](https://www.darlinghq.org/) - a similar project for MacOS software
