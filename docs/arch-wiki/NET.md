---
title: ".NET"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/.NET"
license: "GFDL-1.3-or-later"
categories: ["Frameworks"]
revision: 865853
updated: "2026-02-15"
---

# .NET

**Related articles**

- [Mono](Mono.md)
- [PowerShell](PowerShell.md)

**.NET** (previously named .NET Core) is a FOSS software framework from Microsoft for C#, Visual Basic, and F#. It is designed to be cross-platform, modular and apt for modern applications, as opposed to its predecessor, the .NET Framework.

The .NET source is available at [dotnet/dotnet](https://github.com/dotnet/dotnet) on GitHub.

## Installation

If you only want to run .NET managed applications, [install](Help/Reading.md#installation-of-packages) the [dotnet-runtime](https://archlinux.org/packages/?name=dotnet-runtime) package. In order to build apps with .NET, install [dotnet-sdk](https://archlinux.org/packages/?name=dotnet-sdk) as well. Lastly, to build dynamic web sites, applications, and services using ASP.NET Core, install [aspnet-runtime](https://archlinux.org/packages/?name=aspnet-runtime) and [aspnet-targeting-pack](https://archlinux.org/packages/?name=aspnet-targeting-pack).

Microsoft recommends using [Visual Studio Code](Visual_Studio_Code.md) , their [Electron](https://www.electronjs.org/)-based IDE, to build & debug .NET apps. You can also use the .NET CLI to build and run apps.

To use .NET 8.0 or 9.0 (instead of the current latest, 10.0), suffix above package with "-8.0" or "-9.0" respectively, such as [dotnet-runtime-8.0](https://archlinux.org/packages/?name=dotnet-runtime-8.0), [dotnet-sdk-8.0](https://archlinux.org/packages/?name=dotnet-sdk-8.0), [aspnet-runtime-8.0](https://archlinux.org/packages/?name=aspnet-runtime-8.0), and [aspnet-targeting-pack-8.0](https://archlinux.org/packages/?name=aspnet-targeting-pack-8.0). ([more versions](NET.md#install-multiple-versions-via-aur))

> **Tip:** If you install any .NET tools it will be necessary to add `~/.dotnet/tools` to `PATH`, otherwise they will not work from shell.

### Version differences

.NET SDKs are published under several version schemes. Only SDK versions `1xx` can be built from source and will be available in the official repositories. Should you require any other version you will need one of the `*-bin` packages from AUR.

### Install multiple versions manually

You can install multiple versions of the .NET SDK or runtime side by side by using the [dotnet-install.sh](https://dot.net/v1/dotnet-install.sh) script provided by the .NET Foundation. You can find the documentation of the script [here](https://docs.microsoft.com/en-us/dotnet/core/tools/dotnet-install-script).

For instance, this command would install the latest version found in the "STS"(Standard Term Support) channel in `/usr/share/dotnet`:

```
# ./dotnet-install.sh --install-dir /usr/share/dotnet -channel STS -version latest
```

You may want to simulate the installation first by using the `-Dryrun` flag.

Once installed, you can verify the SDKs available:

`$ dotnet --list-sdks`
```
2.2.108 [/usr/share/dotnet/sdk]
3.0.103 [/usr/share/dotnet/sdk]
```

`$ dotnet --version`
```
3.0.103
```

### Uninstall manually installed version

You may want to remove outdated versions installed with `dotnet-install.sh`. The automated [.NET Uninstall Tool](https://docs.microsoft.com/en-us/dotnet/core/additional-tools/uninstall-tool) does still not support Linux, so the deinstallation has to be done manually.

`$ dotnet --list-sdks`
```
5.0.100 [/usr/share/dotnet/sdk]
5.0.102 [/usr/share/dotnet/sdk]
```

Deinstallation of the sdk:

```
$ SDK_VERSION="5.0.100"
$ DOTNET_UNINSTALL_PATH="/usr/share/dotnet"
# rm -rf $DOTNET_UNINSTALL_PATH/sdk/$SDK_VERSION
```

Using `dotnet-install.sh` also dotnet host and shared packages are getting installed, which may have to get removed additionally depending on the release.

Complete deinstallation of the .NET Version (sdk, host, shared):

```
$ SDK_VERSION="5.0.100"
$ DOTNET_VERSION="5.0.0"
$ DOTNET_UNINSTALL_PATH="/usr/share/dotnet"
# rm -rf $DOTNET_UNINSTALL_PATH/sdk/$SDK_VERSION
# rm -rf $DOTNET_UNINSTALL_PATH/shared/Microsoft.NETCore.App/$DOTNET_VERSION
# rm -rf $DOTNET_UNINSTALL_PATH/shared/Microsoft.AspNetCore.All/$DOTNET_VERSION
# rm -rf $DOTNET_UNINSTALL_PATH/shared/Microsoft.AspNetCore.App/$DOTNET_VERSION
# rm -rf $DOTNET_UNINSTALL_PATH/host/fxr/$DOTNET_VERSION
```

### Install multiple versions via AUR

Some of the AUR dotnet packages are made to be installed alongside each other. Only one host package ([dotnet-host-bin](https://aur.archlinux.org/packages/dotnet-host-bin/) (AUR) or [dotnet-host](https://archlinux.org/packages/?name=dotnet-host)) is needed containing the command-line tool and you can install any of the available SDKs and Runtimes (latest packages of all major versions) next to it. List of compatible packages:

- [dotnet-host-bin](https://aur.archlinux.org/packages/dotnet-host-bin/) (AUR), [dotnet-runtime-bin](https://aur.archlinux.org/packages/dotnet-runtime-bin/) (AUR), [aspnet-runtime-bin](https://aur.archlinux.org/packages/aspnet-runtime-bin/) (AUR), [dotnet-sdk-bin](https://aur.archlinux.org/packages/dotnet-sdk-bin/) (AUR)
- [dotnet-host-preview-bin](https://aur.archlinux.org/packages/dotnet-host-preview-bin/) (AUR), [dotnet-runtime-preview-bin](https://aur.archlinux.org/packages/dotnet-runtime-preview-bin/) (AUR), [aspnet-runtime-preview-bin](https://aur.archlinux.org/packages/aspnet-runtime-preview-bin/) (AUR), [dotnet-sdk-preview-bin](https://aur.archlinux.org/packages/dotnet-sdk-preview-bin/) (AUR)
- [dotnet-runtime-8.0-bin](https://aur.archlinux.org/packages/dotnet-runtime-8.0-bin/) (AUR), [aspnet-runtime-8.0-bin](https://aur.archlinux.org/packages/aspnet-runtime-8.0-bin/) (AUR), [dotnet-sdk-8.0-bin](https://aur.archlinux.org/packages/dotnet-sdk-8.0-bin/) (AUR),
- [dotnet-runtime-7.0-bin](https://aur.archlinux.org/packages/dotnet-runtime-7.0-bin/) (AUR), [aspnet-runtime-7.0-bin](https://aur.archlinux.org/packages/aspnet-runtime-7.0-bin/) (AUR), [dotnet-sdk-7.0-bin](https://aur.archlinux.org/packages/dotnet-sdk-7.0-bin/) (AUR),
- [dotnet-runtime-3.0](https://aur.archlinux.org/packages/dotnet-runtime-3.0/) (AUR), [aspnet-runtime-3.0](https://aur.archlinux.org/packages/aspnet-runtime-3.0/) (AUR), [dotnet-sdk-3.0](https://aur.archlinux.org/packages/dotnet-sdk-3.0/) (AUR),
- [dotnet-runtime-2.2](https://aur.archlinux.org/packages/dotnet-runtime-2.2/) (AUR), [aspnet-runtime-2.2](https://aur.archlinux.org/packages/aspnet-runtime-2.2/) (AUR), [dotnet-sdk-2.2](https://aur.archlinux.org/packages/dotnet-sdk-2.2/) (AUR), [dotnet-sdk-2.2-vs2017](https://aur.archlinux.org/packages/dotnet-sdk-2.2-vs2017/) (AUR)
- [dotnet-runtime-2.1](https://aur.archlinux.org/packages/dotnet-runtime-2.1/) (AUR), [aspnet-runtime-2.1](https://aur.archlinux.org/packages/aspnet-runtime-2.1/) (AUR), [dotnet-sdk-2.1](https://aur.archlinux.org/packages/dotnet-sdk-2.1/) (AUR)

### Install PowerShell Core

You can install PowerShell Core as a "global" tool also [\[1\]](https://devblogs.microsoft.com/powershell/introducing-powershell-as-net-global-tool/) [\[2\]](https://github.com/powershell/powershell)

```
# dotnet tool install --global PowerShell
```

to update to the current version

```
# dotnet tool update --global PowerShell
```

See also [PowerShell](PowerShell.md).

## Telemetry

The Microsoft build of the .NET SDK collects telemetry, by default. AUR .NET SDK packages (the `*-bin` variants) are based on Microsoft builds of .NET. .NET runtime components do not collect telemetry in any scenario.

Community builds (including those in Arch; starting with .NET 7) do not collect telemetry, per a [change to the .NET SDK](https://github.com/dotnet/sdk/pull/25935) by Red Hat.

Telemetry can be disabled by [setting environment variable](Environment_variables.md) `DOTNET_CLI_TELEMETRY_OPTOUT=1`.

## Tab-completion

All dotnet programs that use `System.CommandLine.Parser` to parse their arguments have auto-complete support. Enabling it just requires adding a few lines to your `.bashrc` / `.zshrc` file, as described in [their documentation](https://docs.microsoft.com/en-us/dotnet/core/tools/enable-tab-autocomplete#zsh). Instructions for standalone binaries are [here](https://github.com/dotnet/command-line-api/blob/main/docs/dotnet-suggest.md).

## Troubleshooting

### It was not possible to find any compatible framework version

If you get the following error when you try to run a newly created project, you no longer need to set a `DOTNET_ROOT` variable as described in the solutions of various GitHub issues. Arch's dotnet package (as of 3.1) installs it to the Microsoft recommended location of `/usr/share/dotnet`.

`$ dotnet run`
```
It was not possible to find any compatible framework version
The framework 'Microsoft.AspNetCore.App', version '3.1.0' was not found.
  - No frameworks were found.

You can resolve the problem by installing the specified framework and/or SDK.

The specified framework can be found at:
  - https://aka.ms/dotnet-core-applaunch?framework=Microsoft.AspNetCore.App&framework_version=3.1.0&arch=x64&rid=arch-x64
```

This is caused because the runtime is shipped as a separate package in Arch. You just need to make sure you have the [aspnet-runtime](https://archlinux.org/packages/?name=aspnet-runtime) package installed as well. You can check that both runtimes are installed with the following command.

`$ dotnet --list-runtimes`
```
Microsoft.AspNetCore.App 10.0.0 [/usr/share/dotnet/shared/Microsoft.AspNetCore.App]
Microsoft.NETCore.App 10.0.0 [/usr/share/dotnet/shared/Microsoft.NETCore.App]
```

### "the required library libhostfxr.so could not be found" error

Some of the dotnet SDK tools (for example *libman*, *dotnet-watch* etc.) may expect you to have the environment variable `DOTNET_ROOT` pre-configured. If it is not, an error like this one could be observed: [\[3\]](https://github.com/dotnet/cli/issues/9114)

```
A fatal error occurred, the required library libhostfxr.so could not be found.
If this is a self-contained application, that library should exist in [/home/my_user/.dotnet/tools/.store/microsoft.web.librarymanager.cli/1.0.172/microsoft.web.librarymanager.cli/1.0.172/tools/netcoreapp2.1/any/].
If this is a framework-dependent application, install the runtime in the default location [/usr/share/dotnet] or use the DOTNET_ROOT environment variable to specify the runtime location.
```

The workaround is to manually export `DOTNET_ROOT` in your shell:

`~/.bashrc`
```
export DOTNET_ROOT=/opt/dotnet
```

### Error MSB4019: The imported project "/usr/share/dotnet/sdk/.../Sdks/Microsoft.NET.Sdk/targets/Microsoft.NET.Sdk.Common.targets" was not found. Confirm that the expression in the Import declaration ... is correct, and that the file exists on disk.

This happens after an update. The currently running shell / login session is storing environment variables for the dotnet SDK version different from one installed. Restarting the shell or logging in again should fix this.

### SDK specified could not be found

This is believed to be caused by a conflict between the Mono and MSBuild SDK libs and the dotnet ones. To fix this export the path manually in your shell (replacing the version number as necessary) e.g:

`~/.bashrc`
```
export MSBuildSDKsPath=$( echo /usr/share/dotnet/sdk/3.*/Sdks );
```

### dotnet command still installed

Installed packages do not uninstall dotnet-host, so uninstall [dotnet-host](https://archlinux.org/packages/?name=dotnet-host)

## See also

- [.NET homepage](https://dotnet.microsoft.com/)
- [The .NET Foundation](https://github.com/dotnet)
- [.NET API Browser](https://docs.microsoft.com/en-us/dotnet/api/index)
