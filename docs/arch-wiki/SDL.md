---
title: "SDL"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/SDL"
license: "GFDL-1.3-or-later"
categories: ["Development"]
revision: 860210
updated: "2026-01-05"
---

# SDL

From [Wikipedia](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer):

**SDL** (Simple DirectMedia Layer) is a cross-platform software development library designed to provide a hardware abstraction layer for computer multimedia hardware components. Software developers can use it to write high-performance computer games and other multimedia applications that can run on many operating systems such as Android, iOS, Linux, macOS, and Windows. SDL manages video, audio, input devices, CD-ROM, threads, shared object loading, networking and timers. For 3D graphics, it can handle an OpenGL, Vulkan, Metal, or Direct3D11 (older Direct3D version 9 is also supported) context. A common misconception is that SDL is a game engine. However, the library is suited to building games directly, or is usable indirectly by engines built on top of it.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [sdl3](https://archlinux.org/packages/?name=sdl3) package for the latest major version of SDL, [SDL3](https://wiki.libsdl.org/SDL3/FrontPage). Binary releases for the official additional modules are still in progress; see [this search query](https://archlinux.org/packages/?sort=&q=sdl3_&maintainer=&flagged=) for the current status.

For SDL2 applications, the [sdl2-compat](https://archlinux.org/packages/?name=sdl2-compat) compatibility layer is recommended as it uses SDL3 behind the scenes and will benefit from updates. SDL2 proper, from [sdl2](https://aur.archlinux.org/packages/sdl2/) (AUR), is also an option. Additional SDL2 modules are: [sdl2_image](https://archlinux.org/packages/?name=sdl2_image), [sdl2_mixer](https://archlinux.org/packages/?name=sdl2_mixer), and [sdl2_ttf](https://archlinux.org/packages/?name=sdl2_ttf).

For SDL 1.2 applications, you can install the [sdl12-compat](https://archlinux.org/packages/?name=sdl12-compat) compatibility layer. Additional SDL 1.2 modules are: [sdl_image](https://archlinux.org/packages/?name=sdl_image), [sdl_mixer](https://archlinux.org/packages/?name=sdl_mixer), [sdl_ttf](https://archlinux.org/packages/?name=sdl_ttf).

## Configuration

SDL allows the application and user to specify "hints" to alter (usually platform-specific) functionality. See [SDL3 hint documentation](https://wiki.libsdl.org/SDL3/CategoryHints), [SDL2 hint documentation](https://wiki.libsdl.org/SDL2/CategoryHints).

For specific considerations, see [Wayland#SDL](Wayland.md#sdl) and [HiDPI#SDL](HiDPI.md#sdl).

## Documentation

The official [SDL3 Wiki](https://wiki.libsdl.org/SDL3/APIByCategory) provides the most essential resources to learn and utilize SDL3. Additionally, [SDL3 Examples](https://examples.libsdl.org/SDL3/) has a selection of small sample programs.

## See also

- [Wikipedia:Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer)
- [SDL Main Website](https://www.libsdl.org/)
