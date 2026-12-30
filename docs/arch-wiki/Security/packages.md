---
title: "Security: Packages"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Security#Packages"
license: "GFDL-1.3-or-later"
categories: ["Security", "File systems", "Networking"]
revision: 888759
updated: "2026-10-25"
part_of: "Security.md"
---

# Security: Packages

## Authentication

[Attacks on package managers](https://www2.cs.arizona.edu/stork/packagemanagersecurity/attacks-on-package-managers.html#overview) are possible without proper use of package signing, and can affect even package managers with [proper signature systems](https://www2.cs.arizona.edu/stork/packagemanagersecurity/faq.html). Arch uses package signing by default and relies on a web of trust from 5 trusted master keys. See [Pacman-key](https://wiki.archlinux.org/title/Pacman/Package_signing) for details.

## Upgrades

It is important to regularly [upgrade the system](../System_maintenance.md#upgrading-the-system).

## Follow vulnerability alerts

Subscribe to the Common Vulnerabilities and Exposure (CVE) Security Alert updates, made available by National Vulnerability Database, and found on the [NVD Download webpage](https://nvd.nist.gov/download.cfm).

You should also consider subscribing to the release notifications for software you use, especially if you install software through means other than the main repositories or AUR. Some software have mailing lists you can subscribe to for security notifications. Source code hosting sites often offer RSS feeds for new releases. See [Arch Security Team#Resources](https://wiki.archlinux.org/title/Arch_Security_Team#Resources).

## Rebuilding packages

Packages can be rebuilt and stripped of undesired functions and features as a means to reduce attack surface. For example, [bzip2](https://archlinux.org/packages/?name=bzip2) can be rebuilt without `bzip2recover` in an attempt to circumvent [CVE-2016-3189](https://security.archlinux.org/CVE-2016-3189). Custom hardening flags can also be applied either manually or via a wrapper.

> **This article or section is a candidate for merging with [Arch package guidelines/Security](https://wiki.archlinux.org/title/Arch_package_guidelines/Security).** **Notes:** Security related build flags have their own article. (Discuss in [Talk:Security](https://wiki.archlinux.org/title/Talk:Security))

> **The factual accuracy of this article or section is disputed.** **Reason:** Copy-pasted from a 3 years old blog post. The compiler flags are specific to [GCC](../GNU_Compiler_Collection.md), some are hardly security related. (Discuss in [Talk:Security](https://wiki.archlinux.org/title/Talk:Security))

| Flag | Purpose |
|---|---|
| -D_FORTIFY_SOURCE=2 | Run-time buffer overflow detection |
| -D_GLIBCXX_ASSERTIONS | Run-time bounds checking for C++ strings and containers |
| -fasynchronous-unwind-tables | Increased reliability of backtraces |
| -fexceptions | Enable table-based thread cancellation |
| -fpie -Wl,-pie | Full ASLR for executables |
| -fpic -shared | No text relocations for shared libraries |
| -fplugin=annobin | Generate data for hardening quality control |
| -fstack-clash-protection | Increased reliability of stack overflow detection |
| -fstack-protector, -fstack-protector-all or -fstack-protector-strong | Stack smashing protector |
| -grecord-gcc-switches | Store compiler flags in debugging information |
| -mcet -fcf-protection | Control flow integrity protection |
| -Werror=format-security | Reject potentially unsafe format string arguments |
| -Werror=implicit-function-declaration | Reject missing function prototypes |
| -Wl,-z,defs | Detect and reject underlinking |
| -Wl,-z,now | Disable lazy binding |
| -Wl,-z,relro | Read-only segments after relocation |

- [Flags and info source](https://developers.redhat.com/blog/2018/03/21/compiler-and-linker-flags-gcc/)
