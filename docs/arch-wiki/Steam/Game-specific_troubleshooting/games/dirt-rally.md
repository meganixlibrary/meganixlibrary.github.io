---
title: "Steam/Game-specific troubleshooting: Games: Dirt Rally"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Dirt_Rally"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Dirt Rally

Run the beta version: right click on the game, then *Properties… > Betas*, enter the code: "feraldirtsupport" and click *Check Code*, finally, choose *feral_support_branch* as the version.

To use the native libraries, [installing](../../../Help/Reading.md#installation-of-packages) [gconf](https://aur.archlinux.org/packages/gconf/) (AUR) and [libldap24](https://aur.archlinux.org/packages/libldap24/) (AUR) is required.

If you use [Wayland](../../../Wayland.md), start the game with `SDL_VIDEODRIVER=x11`. Similarly, if you use [PipeWire](../../../PipeWire.md), start the game with `SDL_AUDIODRIVER=pulseaudio` - other backends might also work, but the default one does not.

Due to changes in how linking works, the game might not properly load its bundled dependencies. To fix this, you can either run the game with `LD_LIBRARY_PATH="GAME/lib/x86_64/"` or symlink the libraries from `GAME/lib/x86_64/*` to `GAME/lib/*`.[\[15\]](https://github.com/FeralInteractive/ferallinuxscripts/issues/3#issuecomment-326052969)

The game may also segfault if you use an AMD Zen 3 or newer CPU. To fix this you can hack together a small shared library to replace the `mprotect` function and make sure the allocated memory has the `PROT_READ` access flag.[\[16\]](https://news.ycombinator.com/item?id=25821288). Here is an example:

```
$ cat game.c
#include <sys/mman.h>
#include <unistd.h>
#include <sys/syscall.h>

int mprotect(void *addr, size_t len, int prot) {
  if (prot == PROT_EXEC) {
    prot |= PROT_READ;
  }
  return syscall(__NR_mprotect, addr, len, prot);
}
```

You can then compile the library and move the shared object to the game libraries:

```
$ gcc game.c -shared -o game.so
$ mv game.so GAME/lib/
```

After that you can add `LD_PRELOAD=game.so` to the game launch options.
