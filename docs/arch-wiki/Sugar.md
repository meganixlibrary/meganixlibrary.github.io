---
title: "Sugar"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Sugar"
license: "GFDL-1.3-or-later"
categories: ["Desktop environments"]
revision: 876627
updated: "2026-05-26"
---

# Sugar

Initially developed for the [OLPC](https://en.wikipedia.org/wiki/One_Laptop_per_Child) initiative, [Sugar](https://en.wikipedia.org/wiki/Sugar_%28software%29) is a [desktop environment](Desktop_environment.md) geared towards children and education.

Sugar has a special [Taxonomy](https://wiki.sugarlabs.org/go/Taxonomy) to name the parts of its system. The graphical interface itself constitute the **Glucose** group. This is the core system can reasonably expect to be present when installing Sugar. But to really use the environment, you need activities (some sort of applications). Base activities are part of **Fructose**. Then, **Sucrose** is constituted by both Glucose and Fructose and represents what should be distributed as a basic sugar desktop environment. Extra activities are part of **Honey**. Note that Ribose (the underlaying operating system) is here replaced by Arch.

## Installation

- For the core system (*Glucose*), [install](Help/Reading.md#installation-of-packages) [sugar](https://archlinux.org/packages/?name=sugar). It provides the graphical interface and a desktop session, but not very useful on its own.
- The [sugar-fructose](https://archlinux.org/groups/x86_64/sugar-fructose/) group contains the base activities (*Fructose*) including a web browser, a text editor, a media player and a terminal emulator.
- The [sugar-runner](https://archlinux.org/packages/?name=sugar-runner) package provides a helper script that makes it possible to launch Sugar within another desktop environment, or from the command line directly.

### From Activity Library

The [Sugar Activity Library](https://wiki.sugarlabs.org/go/Activity_Library) provides many [Activity Bundles](https://wiki.sugarlabs.org/go/Development_Team/Almanac/Activity_Bundles) packaged as zip files with the *.xo* extension. These bundles can be downloaded and installed to the user's directory from Sugar, but the installation does not ensure that the dependencies are satisfied. Therefore it is not the recommended way to install activities, because they likely fail to start due missing dependencies. A commonly used dependency is [webkit2gtk](https://aur.archlinux.org/packages/webkit2gtk/) (AUR) for web activities.

In order to check why the activity fails to start, look at the log file located at `~/.sugar/default/logs/app_id-1.log`.

## Starting Sugar

Sugar can be started either graphically, using a [display manager](Display_manager.md), or manually from the console.

### Graphically

Select the session *Sugar* from the display manager's session menu.

### Manually

If [sugar-runner](https://archlinux.org/packages/?name=sugar-runner) is installed, Sugar can be launched with the `sugar-runner` command.

Alternative method is to add `exec sugar` to the `~/.xinitrc` file. After that, Sugar can be launched with the `startx` command (see [xinitrc](Xinit.md#xinitrc) for additional details). After setting up the `~/.xinitrc` file, it can also be arranged to [start X at login](Xinit.md#autostart-x-at-login).

## See also

- [Official Website](https://sugarlabs.org/)
- [Activities](https://activities.sugarlabs.org/)
