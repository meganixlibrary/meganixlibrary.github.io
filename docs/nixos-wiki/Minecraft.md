---
title: "Minecraft"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Minecraft"
license: "MIT"
updated: "2026-12-23"
revision: 36113
categories: ["Applications", "Gaming"]
---

# Minecraft

> **Disambiguation:** This page is about Minecraft *clients*, for server setup see [Minecraft Server](Minecraft_Server.md).

[Minecraft](https://www.minecraft.net/about-minecraft) is a sandbox game about building, surviving, fighting, and being creative, developed by Mojang Studios.[^1] [Minecraft](https://www.minecraft.net/about-minecraft) currently has two supported variants known as:

- **Minecraft: Java Edition**, which is only available on Windows, MacOS, and Linux, and is known for modding.
- **Minecraft: Bedrock Edition**, which is available on Windows, Xbox One, Xbox Series S and X, PlayStation 4 and 5, Nintendo Switch, Android, and iOS. Bedrock is not playable on Linux due to UWP applications not being supported on Linux.[^2][^3]

## Launchers

**Official Minecraft Launcher:** [Website](https://www.minecraft.net/download) — Not packaged since 25.11, due to incompatibility issues. See alternative launchers below.

**[Prism Launcher](Prism_Launcher.md):** A free, open source launcher. [Website](https://prismlauncher.org/) — [`prismlauncher`](https://search.nixos.org/packages?show=prismlauncher)

**ATLauncher:** A simple and easy to use Minecraft launcher which contains many different modpacks for you to choose from and play. [Website](https://atlauncher.com/about) — [`atlauncher`](https://search.nixos.org/packages?show=atlauncher)

**Badlion Client:** A closed source PvP modpack. [Website](https://www.badlion.net/) — [`badlion-client`](https://search.nixos.org/packages?show=badlion-client)

**Lunar Client:** A free Minecraft client with mods, cosmetics, and performance boost. [Website](https://www.lunarclient.com/) — [`lunar-client`](https://search.nixos.org/packages?show=lunar-client)

**[HMCL](HMCL.md):** A Minecraft Launcher which is multi-functional, cross-platform and popular. [Website](https://hmcl.huangyuhui.net/) — [`hmcl`](https://search.nixos.org/packages?show=hmcl)

**Modrinth App:** Open source launcher with first class modding integration -- [Website](https://modrinth.com/app) [`modrinth-app`](https://search.nixos.org/packages?show=modrinth-app)

## Installation

Your preferred client can be installed by adding the package to your configuration:

```nix
environment.systemPackages = [
  pkgs.<LAUNCHER>
];
```

Alternatively, the package can be installed per-user with `users.users.<USER>.packages` or [home-manager](Home_Manager.md).

For a NixOS configuration, use:

```nix
users.users.<USER>.packages = [
  pkgs.<LAUNCHER>
];
```

For [home-manager](Home_Manager.md), use:

```nix
home.packages = [
  pkgs.<LAUNCHER>
];
```

Alternatively, it can be imperatively installed by running `nix-env -iA nixos.<LAUNCHER>` or `nix profile install nixpkgs#<LAUNCHER>` if [Flakes](Flakes.md) are enabled.

## Troubleshooting

### ATlauncher can't start instance

By default, ATlauncher installs its own Java runtime in `**USERSDIR**/runtimes/minecraft`, which gets selected in the settings' `Java Path`.

To fix this, make sure to select the java version installed in the system store from the `Settings > Java/Minecraft > Java Path` menu and also disable the `Use Java Provided By Minecraft?` option.

If your instance still doesn't start, check the instance settings and apply the same changes there.

### Prism Launcher doesn't have Java Version XX.

The [Prism Launcher](Prism_Launcher.md) package can be overridden to add additional [Java](Java.md) runtimes. Check [Prism_Launcher#Advanced](Prism_Launcher.md#advanced) to see an example.

### Minecraft Launch Error with NVIDIA Graphics and System GLFW.

When using the system GLFW together with an NVIDIA graphics card in the launcher, Minecraft may fail to start and display the following error message: `GLFW error 65544: EGL: Failed to clear current context: An EGLDisplay argument does not name a valid EGL display connection`.

In this case, setting the environment variable `__GL_THREADED_OPTIMIZATIONS` to `0` resolves the issue.

### Minecraft can’t start without Java Version XX.

Different Minecraft versions need different [Java](Java.md) versions

| Minecraft Version | Minimum Compatible JRE Version |
|---|---|
| \< 1.17 | 8 |
| 1.17 | 16 |
| >= 1.18 | 17 |
| >= 1.20.5 | 21 |

### Official Minecraft Launcher fails to start the game.

It is possible that you are attempting to start a version of Minecraft that is 1.19 or higher. **Unfortunately, this is broken on NixOS**. It is strongly recommended to use alternative launchers.

## See Also

- [Minecraft on Arch Wiki](https://wiki.archlinux.org/title/Minecraft)

## References

[^1]: [https://www.minecraft.net/about-minecraft](https://www.minecraft.net/en-us/about-minecraft)
[^2]: <https://www.minecraft.net/article/java-or-bedrock-edition>
[^3]: [https://learn.microsoft.com/windows/uwp/get-started/universal-application-platform-guide](https://learn.microsoft.com/en-us/windows/uwp/get-started/universal-application-platform-guide)
