---
title: "Gamepad"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Gamepad"
license: "GFDL-1.3-or-later"
aliases: ["Joy2key"]
categories: ["Input devices", "Gaming"]
revision: 887921
updated: "2026-10-15"
---

# Gamepad

**Related articles**

- [List of games](List_of_games.md)
- [Video game platform emulators](Video_game_platform_emulators.md)
- [Gaming](Gaming.md)

Many gamepads are working out-of-the-box nowadays, but there are still many potential problems and sources for errors since gamepad support in applications varies by a lot.

> **This article or section needs expansion.** **Reason:** Need info about differences between API, how to switch between them. (Discuss in [Talk:Gamepad#Joystick API vibration support](https://wiki.archlinux.org/title/Talk:Gamepad#Joystick_API_vibration_support))

Linux has two different input systems for gamepads – the original Joystick interface and the newer evdev-based interface.

`/dev/input/jsX` maps to the Joystick API interface and `/dev/input/event*` maps to the evdev ones (this also includes other input devices such as mice and keyboards). Symbolic links to those devices are also available in `/dev/input/by-id/` and `/dev/input/by-path/` where the legacy Joystick API has names ending with `-joystick` while the evdev have names ending with `-event-joystick`.

Most new games will default to the evdev interface as it gives more detailed information about the buttons and axes available and also adds support for force feedback.

Many applications use SDL to access gamepads.

- SDL1 defaults to the evdev interface, but it can be forced to use Joystick by setting the environment variable `SDL_JOYSTICK_DEVICE=/dev/input/js0`.
- SDL2 and SDL3 default to using hidapi on the most popular controllers in order to get raw access. On other controllers, or if hidapi is disabled, they use evdev instead.
- SDL2 and SDL3 both ignore deadzone values set via `evdev-joystick`. If you use `evdev-joystick` to ignore the some inexact center area of your gamepad joystick, SDL application will [ignore that value](https://wiki.libsdl.org/SDL3/SDL_HINT_JOYSTICK_LINUX_DEADZONES) unless you set the `SDL_JOYSTICK_LINUX_DEADZONES=1` environment variable.

SDL itself offers different APIs, the selection of which depends on the application. Their usage is not mutually exclusive.

- `SDL_Joystick` is supported in all versions and maps the evdev (or Joystick) events 1:1 with SDL's own.
- `SDL_GameController`, supported on SDL2, offers standardardized mapping between devices. For a controller to be supported, it needs an evdev:SDL mapping in a database, `gamecontrollerdb.txt`. This API is replaced with `SDL_Gamepad` in SDL3.

## Parts of this page

- [Installation](Gamepad/installation.md)
- [Configuration](Gamepad/configuration.md)
- [Specific devices](Gamepad/specific-devices.md)
- [Tips and tricks](Gamepad/tips-and-tricks.md)
- [Troubleshooting](Gamepad/troubleshooting.md)
- [Example xboxdrv configurations](Gamepad/example-xboxdrv-configurations.md)
