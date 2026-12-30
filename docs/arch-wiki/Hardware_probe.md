---
title: "Hardware probe"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Hardware_probe"
license: "GFDL-1.3-or-later"
aliases: ["Hw-probe"]
categories: ["Hardware detection and troubleshooting"]
revision: 888910
updated: "2026-10-28"
---

# Hardware probe

**Related articles**

- [List of applications/Utilities#System information viewers](List_of_applications/Utilities/system.md#system-information-viewers)

[hw-probe](https://github.com/linuxhw/hw-probe?tab=readme-ov-file#about) *(hardware probe)* is a [Perl](https://en.wikipedia.org/wiki/Perl) program which is able to:

- collect output from a number of utilities (e.g. [lspci(8)](https://man.archlinux.org/man/lspci.8) and [hwinfo(8)](https://man.archlinux.org/man/hwinfo.8)) and some other logs,
- analyze collected data:
  - check if drivers were loaded,
  - check for driver or hardware operability status (partially),
- benchmark (quick and simple) by using several tools such as [7-Zip](7-Zip.md) and [hdparm](Hdparm.md),
- contribute this information to the [Linux Hardware Database](https://linux-hardware.org/?distro=Arch).

Statistics that is based on the database data (both current and historical one) can be viewed at [Trends](https://linux-hardware.org/?view=trends&d=Arch).

## Installation

[Install](Help/Reading.md#installation-of-packages) the [hw-probe](https://aur.archlinux.org/packages/hw-probe/) (AUR) package. Additional packages that might be useful:

- [7zip](https://archlinux.org/packages/?name=7zip) — benchmarking (with `--check-7z` or `--check-extended` option),
- [hdparm](https://archlinux.org/packages/?name=hdparm) — probing and benchmarking storage devices,
- [memtester](https://archlinux.org/packages/?name=memtester) — memory testing during benchmarking,
- [mesa-utils](https://archlinux.org/packages/?name=mesa-utils) — probing and benchmarking [OpenGL](OpenGL.md) on [X](Xorg.md),
- [perl-json-xs](https://archlinux.org/packages/?name=perl-json-xs) — JSON-formatted `devices.json` [output file](https://unix.stackexchange.com/a/564060).

## Usage

> **Tip:** *hw-probe* does not have a [man page](Man_page.md). See the output of `hw-probe --help`, the project [README](https://github.com/linuxhw/hw-probe?tab=readme-ov-file#contents) and the [source code](https://github.com/linuxhw/hw-probe/blob/master/hw-probe.pl).

Make a probe:

```
# hw-probe --all --upload
```

Decode ACPI tables (requires [acpica](https://archlinux.org/packages/?name=acpica) package):

```
# hw-probe --all --upload --decode-acpi
```

### Benchmarking

Specific benchmarking options:

- `--check-7z` — test CPU and RAM with `7z b`,
- `--check-cpu` — test CPU by applying [md5sum(1)](https://man.archlinux.org/man/md5sum.1) to 512 MB of zeroes from [dd(1)](https://man.archlinux.org/man/dd.1),
- `--check-graphics` — test GPU with *glxgears*,
- `--check-hdd` — test storage devices with [hdparm(8) § t](https://man.archlinux.org/man/hdparm.8#t),
  - `--limit-check-hdd=number` — limit *number* of drives to be tested, i.e. test only the first *number* of them,

- `--check-memory` — test 8 [megabytes](https://github.com/linuxhw/hw-probe/blob/ab1b903c2acd3eeb7296880239faee9a9fc659d5/hw-probe.pl#L17512) of RAM with [memtester(8)](https://man.archlinux.org/man/memtester.8).

> **Note:**
> - These specific benchmarking options are not listed in the output of `hw-probe --help`, but most of them are mentioned in the [Operability](https://github.com/linuxhw/hw-probe?tab=readme-ov-file#operability) section of README.
> - If some testing tool−e.g. *memtester* or *glxgears*−is not present on your system, *hw-probe* silently skips its usage with no notice displayed, even if `--list` option was used.

Perform all benchmarking tests mentioned above, including 7-Zip one:

```
# hw-probe --check-extended
```

## See also

- [lspci, lsusb, hwinfo, lshw](https://en.wikipedia.org/wiki/Lspci)
