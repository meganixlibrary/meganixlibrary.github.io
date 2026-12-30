---
title: "Steam/Game-specific troubleshooting: Games: Victor Vran"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Victor_Vran"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Victor Vran

## Launch failure

The game might die on launch with the following (or similar) console print:

```
Auto configuration failed
4034673992:error:25066067:DSO support routines:DLFCN_LOAD:could not load the shared library:dso_dlfcn.c:185:filename(libssl_conf.so): libssl_conf.so: cannot open shared object file: No such file or directory
```

Add the following line to your [launch options](../../../Steam.md#launch-options):

```
OPENSSL_CONF=/dev/null %command%
```
