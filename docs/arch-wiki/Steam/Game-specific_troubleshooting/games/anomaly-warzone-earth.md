---
title: "Steam/Game-specific troubleshooting: Games: Anomaly Warzone Earth"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Anomaly_Warzone_Earth"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Anomaly Warzone Earth

## Leave fullscreen

There are no in-game settings for this, but fullscreen can be toggled with `Alt+Enter`

## Infinite loading

Create file `loadfix.c` next to the game executable: [src](https://steamcommunity.com/app/282070/discussions/0/610573751159186268/?ctp=4#c530647080133257413)

```
#define _GNU_SOURCE
#include <dlfcn.h>
#include <semaphore.h>
#include <stdio.h>
#include <time.h>
#include <unistd.h>
static int (*_realSemTimedWait)(sem_t *, const struct timespec *) = NULL;

int sem_timedwait(sem_t *sem, const struct timespec *abs_timeout)
{
    if (abs_timeout->tv_nsec >= 1000000000)
    {
        //fprintf(stderr, "to: %lu:%lu\n", abs_timeout->tv_sec, abs_timeout->tv_nsec);
        ((struct timespec *)abs_timeout)->tv_nsec -= 1000000000;
        ((struct timespec *)abs_timeout)->tv_sec++;
    }
    return _realSemTimedWait(sem, abs_timeout);
}

__attribute__((constructor)) void init(void)
{
    _realSemTimedWait = dlsym(RTLD_NEXT, "sem_timedwait");
}
```

Compile with `gcc -m32 -o loadfix.so loadfix.c -ldl -shared -fPIC -Wall -Wextra`

Launch with `LD_PRELOAD=$LD_PRELOAD:./loadfix.so %command%`

## Gamepad not working

You have to enable keyboard control and map gamepad to keys.

Config for Steam: `steam://controllerconfig/91200/1498735506`
