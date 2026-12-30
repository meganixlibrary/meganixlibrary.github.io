---
title: "systemd-nspawn(1): Options"
source: "systemd-man"
url: "https://www.freedesktop.org/software/systemd/man/262/systemd-nspawn.html#Options"
license: "LGPL-2.1-or-later"
summary: "Spawn a command or OS in a lightweight container"
part_of: "systemd-nspawn.1.md"
---

# systemd-nspawn(1): Options

If option `--boot` is specified, the arguments are used as arguments for the init program. Otherwise, *`COMMAND`* specifies the program to launch in the container, and the remaining arguments are used as arguments for this program. If `--boot` is not used and no arguments are specified, a shell is launched in the container.

The following options are understood:

## Parts of this page

- [-q, --quiet](options/-q---quiet.md)
- [--settings=MODE](options/--settingsmode.md)
- [--cleanup](options/--cleanup.md)
- [Image Options](options/image-options.md)
- [Execution Options](options/execution-options.md)
- [System Identity Options](options/system-identity-options.md)
- [Property Options](options/property-options.md)
- [User Namespacing Options](options/user-namespacing-options.md)
- [Networking Options](options/networking-options.md)
- [Security Options](options/security-options.md)
- [Resource Options](options/resource-options.md)
- [Integration Options](options/integration-options.md)
- [Mount Options](options/mount-options.md)
- [Input/Output Options](options/inputoutput-options.md)
- [Credentials](options/credentials.md)
- [Other](options/other.md)
