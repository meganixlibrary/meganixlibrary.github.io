---
title: "Unreal Engine 4"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Unreal_Engine_4"
license: "GFDL-1.3-or-later"
categories: ["Development", "Game engines"]
revision: 848125
updated: "2025-10-04"
---

# Unreal Engine 4

> **This article or section is out of date.** **Reason:** Some things like the clone command should be updated to reflect only UE4. (Discuss in [Talk:Unreal Engine 4#Update or split article to UE5?](https://wiki.archlinux.org/title/Talk:Unreal_Engine_4#Update_or_split_article_to_UE5?))

> **This article or section is a candidate for merging with [Unreal Engine 5](Unreal_Engine_5.md).** **Notes:** There are too many duplicates. It is better to merge these two articles under Unreal Engine. (Discuss in [Talk:Unreal Engine 4#Update or split article to UE5?](https://wiki.archlinux.org/title/Talk:Unreal_Engine_4#Update_or_split_article_to_UE5?))

[Unreal Engine 4](https://www.unrealengine.com/) was the 4th major version of the videogame engine created by Epic Games.

The content of this article was originally written on [Unreal Engine wiki](https://wiki.unrealengine.com/Building_On_Linux#Setting_up_on_Arch_Linux) and adapted specifically for Arch Linux.

## Prerequisites

See [Recommended Hardware](https://docs.unrealengine.com/en-US/GettingStarted/RecommendedSpecifications/index.html).

### Gain access to the source code

The Unreal Engine source code is in a private GitHub repository requiring [free registration with the developer (Epic Games) for access](https://www.unrealengine.com/en-US/ue4-on-github).

To gain access, login or register at [Epic Games Accounts](https://accounts.epicgames.com/login) and provide an accessible GitHub username at the bottom of the Epic Games ['Linked accounts'](https://www.epicgames.com/account/connections) page. GitHub will then send an email inviting you to join the @EpicGames organization on GitHub, providing access to the private repository.

## Clone

Since the repository is private, you should [set up an SSH key](https://help.github.com/articles/generating-an-ssh-key/) so your GitHub account is used to clone the source.

It is faster to clone only the desired branch:

```
$ git clone git@github.com:EpicGames/UnrealEngine.git --branch release --single-branch
```

## Compilation

You can compile manually from a downloaded GitHub release or install from AUR.

### Manually

> **This article or section is out of date.** **Reason:** Instructions differ greatly from the PKGBUILD in the AUR (Discuss in [Talk:Unreal Engine 4](https://wiki.archlinux.org/title/Talk:Unreal_Engine_4))

You can get the most recent releases on GitHub as ZIPs.

> **Note:** Access to the private repository requires an invitation to the Epic Games Organization. An invitation can be acquired by linking a GitHub account to an Epic Games account.

Setup:

```
$ ./Setup.sh
```

Generate project files:

```
$ ./GenerateProjectFiles.sh 
```

Then compile:

```
$ make -j$(nproc)
```

This will compile the Unreal Engine and the Unreal Editor.

### From the AUR

Unreal Engine 4 is available in the [AUR](https://wiki.archlinux.org/title/Arch_User_Repository) as the [unreal-engine-4](https://aur.archlinux.org/packages/unreal-engine-4/) (AUR) package. You might have to fix permissions for UE4 to precompile shaders on first launch:

```
# chmod -R a+rwX /opt/unreal-engine/Engine
```

For a smaller download you can use *.zip* releases as a source for PKGBUILD. Note that this link will not work unless you first follow the steps outlined [above](Unreal_Engine_4.md#gain-access-to-the-source-code).

### Compilation time

The compilation can take from 20 minutes up to a few hours depending on your machine. As an example on a AMD FX-8350 (8 threads) with 16GB DDR3 on an SSD and Clang 3.8.1 takes roughly 40 minutes. (This does not include shaders compilation)

## Troubleshooting

### Compilation problems

If the compilation fails you should try building the Editor using the Debug profile[\[1\]](https://wiki.unrealengine.com/Building_On_Linux#Setting_up_on_Arch_Linux):

```
$ make UE4Editor-Linux-Debug
```

However, this might have some performance impact.

Another approach would be to use different clang version (e.g. 3.8 or 4.0)

### Runtime problems

If the editor does not start from the menu, or something does not work right, start it in a console and check the output for errors.

```
$ /opt/unreal-engine/Engine/Binaries/Linux/UE4Editor
```

### C++ code project problems

After creating a code project, the new project opens in a text editor instead of in UE4Editor as it should. After re-launching the editor, the new project shows up and can be opened, but on the first run, it takes a half-hour or so to compile, and since this happens in the background (no GUI) it might not seem to be doing anything. The CPU usage should show that it is still compiling, and you may want to launch the editor from a console to see progress.

If while trying to open the project in UE for the first time, you get a message about editor modules being out of date, you need to build the `UE4Editor` target in your IDE. Do not abort this build, or you will brick UE4 and will need to reinstall `unreal-engine`. Afterward, it will open and ask you to rebuild the project class, after which you can actually start working on your new project.

Note that completing both of these rebuilds can very well take over an hour, depending on your system specs.

### Engine modules are out of date, and cannot be compiled while the engine is running. Please build through your IDE

First, in your source folder in your project, check that {nameofproject}.Target.cs and {nameofproject}Editor.Target.cs has "DefaultBuildSettings = BuildSettingsVersion.V2;" in the section base(Target) { ... } If it does not work, check the file Engine/Source/Developer/DesktopPlatform/Private/DesktopPlatformBase.cpp in your Unreal Engine source code, look for the line \`Arguments += " -Progress -NoEngineChanges -NoHotReloadFromIDE";\` and remove the two last options : \`Arguments += " -Progress";\`

- Re-compile Unreal Engine
- Launch your project and accept the rebuild

### Disable Tooltips

UE4's mouse-over tooltips might be rendered very slow. They can be disabled by adding to

`Engine/Config/ConsoleVariables.ini`
```
Slate.AllowToolTips=0
```

### Random freeze under KDE

Disable index file content in the KDE file search options.

### Slow rendered tooltips in KDE

Epic suggests allowing compositing for the Unreal Editor, which is stopped by default. Source: <https://michaeljcole.github.io/wiki.unrealengine.com/Linux_Known_Issues/#KDE>

### Blank window in Blueprint with multi-monitor configuration

To fix the big blank window go to *Edit Preferences > User interface > Enable Window Animation* and activate the checkbox

### “Unable to launch ./UnrealEngine/Engine/Binaries/Linux/ShaderCompileWorker - make sure you built ShaderCompileWorker.”

Upon launching this error pops up:

```
“Unable to launch ./UnrealEngine/Engine/Binaries/Linux/ShaderCompileWorker - make sure you built ShaderCompileWorker.”
```

If this is the case, you need to build ShaderCompileWorker, as such (assuming you are in UnrealEngine folder, which contains LICENSE.md and README.md):

```
./Engine/Build/BatchFiles/Linux/Build.sh ShaderCompileWorker Linux Development
```

## Additional Content

### StarterContent

The StarterContent project is installed to `/opt/unreal-engine/Samples/StarterContent/StarterContent.uproject`, you can browse to it from the launcher.

### Marketplace Apps

The launcher with the Unreal Marketplace is not available for Linux yet[\[2\]](https://forums.unrealengine.com/showthread.php?52166-Unreal-launcher-for-linux), so apps like the ContentExamples project cannot be installed from Linux[\[3\]](https://answers.unrealengine.com/questions/301869/download-content-from-marketplace-on-linux.html).

The marketplace apps can be downloaded using the [launcher](https://www.unrealengine.com/download) on Windows (or Mac), they are stored in `/Program Files (x86)/Epic Games/Launcher/VaultCache/`.

There are several options to download Marketplace content natively:

- use [lutris](https://archlinux.org/packages/?name=lutris) and the [Epic Games Store](https://lutris.net/games/epic-games-store/) installer, with disabled sandbox you can add content directly into your projects
- use Epic Asset Manager from [flathub](https://flathub.org/apps/details/io.github.achetagames.epic_asset_manager) or [eam-git](https://aur.archlinux.org/packages/eam-git/) (AUR) which lets you download the assets to the vault
- there is an implementation of [UE4 Marketplace Downloader](https://github.com/Allar/ue4-mp-downloader) written in JS.
