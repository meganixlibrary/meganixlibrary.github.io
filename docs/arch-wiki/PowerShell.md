---
title: "PowerShell"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/PowerShell"
license: "GFDL-1.3-or-later"
categories: ["Command-line shells"]
revision: 860739
updated: "2026-01-10"
---

# PowerShell

**Related articles**

- [.NET](NET.md)

[PowerShell](https://microsoft.com/PowerShell) is a cross-platform task automation framework and scripting language developed by Microsoft. Designed for system administrators and power users, it facilitates the automation of administrative tasks through a [command-line shell](Command-line_shell.md) and a scripting language, enabling efficient management of Microsoft Windows and other operating systems.

## Installation

[Install](Help/Reading.md#installation-of-packages) [powershell](https://aur.archlinux.org/packages/powershell/) (AUR) or [powershell-bin](https://aur.archlinux.org/packages/powershell-bin/) (AUR).

PowerShell Core can also be installed via the [.NET SDK](NET.md#install-powershell-core), if this is already configured. Alternatively, PowerShell can also be installed with the [Snap](Snap.md) package manager. It's packaged as powershell in [Snapcraft](https://snapcraft.io/powershell).

After installation, PowerShell can be started with `pwsh` command. It's highly recommended to fetch the PowerShell help files from Internet. It can be done with `Update-Help` cmdlet.

## Telemetry

By default PowerShell collects telemetry. It can be disabled by setting the following [environment variable](Environment_variables.md)

```
POWERSHELL_TELEMETRY_OPTOUT=1
```

## PowerShell remoting over SSH

PowerShell has a built-in remote management system via the `PSSession` cmdlets. This system can run over [SSH](Secure_Shell.md). In order to configure a Linux SSH host for this, the [OpenSSH](OpenSSH.md) server configuration file `sshd_config` needs the following line:

`/etc/ssh/sshd_config`
```
Subsystem powershell /usr/bin/pwsh -sshs
```

It is then possible to use the `New-PSSession`, `Enter-PSSession` and `Invoke-Command` [cmdlets](https://en.wikipedia.org/wiki/cmdlets) to control the host. This can also be done from Linux to Windows or vice versa. For an usage example, see the [Microsoft documentation](https://learn.microsoft.com/en-us/powershell/scripting/security/remoting/ssh-remoting-in-powershell?view=powershell-7.5#linux-to-linux).

## See also

- Pleau, Rob. ["Powershell + Arch Linux = AWESOME!"](https://www.bobbycodes.io/posts/pwsh-archlinux/pwsh-archlinux/). Retrieved 2026-01-10.
- Diaz, Kevin. ["Powershell Remote Management From Linux"](https://kevrocks67.github.io/blog/powershell-remote-management-from-linux.html). Retrieved 2024-02-13.
- ["PowerShell remoting over SSH"](https://learn.microsoft.com/en-us/powershell/scripting/security/remoting/ssh-remoting-in-powershell). Retrieved 2025-03-09.
- [Getting Started with PowerShell 3.0 series - Microsoft Learn](https://learn.microsoft.com/en-us/shows/getstartedpowershell3/). Retrieved 2025-07-23.
