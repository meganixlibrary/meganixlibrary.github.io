---
title: "Mono"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Mono"
license: "GFDL-1.3-or-later"
categories: ["Frameworks"]
revision: 871677
updated: "2026-04-19"
---

# Mono

**Related articles**

- [.NET](NET.md)

From [Wikipedia](https://en.wikipedia.org/wiki/Mono_%28software%29):

Mono is a \[...\] project to create a [.NET Framework](https://en.wikipedia.org/wiki/.NET_Framework)-compatible set of tools including, among others, a [C#](https://en.wikipedia.org/wiki/C_Sharp_%28programming_language%29) compiler and a [Common Language Runtime](https://en.wikipedia.org/wiki/Common_Language_Runtime).

## Installation

[Install](Help/Reading.md#installation-of-packages) the [mono](https://archlinux.org/packages/?name=mono) package.

If you need VisualBasic.Net support you have to [install](Help/Reading.md#installation-of-packages) the VisualBasic.Net interpreter with the package [mono-basic](https://aur.archlinux.org/packages/mono-basic/) (AUR).

> **Note:** Installing the package stores [certificate authorities](Transport_Layer_Security.md#certificate-authorities) in `/usr/share/.mono/certs/Trust/` but removing the package does not remove them.[\[1\]](https://bbs.archlinux.org/viewtopic.php?id=201926)

## Running Mono applications

You can execute Mono binaries by calling `mono` manually:

```
$ mono programsname.exe
```

You can also execute Mono binaries directly, just like native binaries:

```
$ chmod 755 exefile.exe
$ ./exefile.exe
```

## Testing Mono

Make a new file:

`test.cs`
```
using System;

public class Test {
 public static void Main(string[] args) {
  Console.WriteLine("Hello World!");
 }
}
```

Then run:

```
$ mcs test.cs
$ mono test.exe
Hello world!
```

## Development

[OmniSharp](https://www.omnisharp.net/#integrations) provides .NET/Mono development plugins/integrations for several editors, including [Vim](Vim.md), [Emacs](Emacs.md), and [Visual Studio Code](Visual_Studio_Code.md).

Alternatively, you can install the [rider](https://aur.archlinux.org/packages/rider/) (AUR) IDE. If you install Rider **not** from [AUR](https://wiki.archlinux.org/title/Arch_User_Repository), you would need to install [mono-msbuild](https://archlinux.org/packages/?name=mono-msbuild), as recent Rider versions [dropped support of xbuild](https://youtrack.jetbrains.com/issue/RIDER-50179/Mono-support-is-broken-on-Linux#focus=Comments-27-4408716.0-0) in favour of MSBuild from net-core.

If you want the API documentation browser and some testing and development tools you have to install [mono-tools](https://aur.archlinux.org/packages/mono-tools/) (AUR).

## Troubleshooting

### I get an error when I try to run Mono binaries directly: "cannot execute binary file"

The [binfmt_misc](https://en.wikipedia.org/wiki/Binfmt_misc) handler for Mono has not yet been set up, as explained in detail on the [Mono Project website](https://www.mono-project.com/Guide:Running_Mono_Applications#Registering_.exe_as_non-native_binaries_.28Linux_only.29).

To fix this, [restart](Systemd.md) the `systemd-binfmt` service.

### I get an TLS handshake (or similar certificate based) error

This can be caused by either certificates missing from Mono's certificate store, or stale broken certificates remaining in Mono's certificate store.

If possible, ensure that the system certificate store is in good order by running `curl -vI` or similar to replicate the failing request outside Mono.

- `cert-sync /etc/ssl/certs/ca-certificates.crt` synchronises the mono store with the system store, adding missing certificates.
- To remove broken certificates (i.e., if above did not help), remove the directory `/usr/share/.mono`, then re-run `cert-sync /etc/ssl/certs/ca-certificates.crt`
- As last resort, the older tool `mozroots --import --ask-remove` bypasses the system certificate store and directly downloads Mozilla's trust store. This again does not remove broken certificates, and can cause other problems if you rely on private CAs.

Both `cert-sync` and `mozroots` are part of the mono package.

## See also

- [Official Mono website](https://www.mono-project.com)
- [The Mono Handbook](https://mono-project.com/Monkeyguide)
- [The API reference of Mono](http://go-mono.org/docs)
- [ECMA-334: C# Language Specification](https://www.ecma-international.org/publications-and-standards/standards/ecma-334/)
- [ECMA-335: Common Language Infrastructure (CLI)](https://www.ecma-international.org/publications-and-standards/standards/ecma-335/)
- [Instructions for running Mono applications](https://www.mono-project.com/Guide:Running_Mono_Applications)
