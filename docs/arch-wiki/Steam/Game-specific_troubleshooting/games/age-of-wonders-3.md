---
title: "Steam/Game-specific troubleshooting: Games: Age of Wonders 3"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Age_of_Wonders_3"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Age of Wonders 3

If game fails to start at launch you will need to create a pthread_yield.so file. Do the following in a text editor:

```
extern int sched_yield(void);

int pthread_yield()
{
	return sched_yield();
}
```

Then save file as a pthread_yield.c then issue following command in terminal in the directory that has the file:

```
$ gcc -m32 -shared -fPIC pthread_yield.c -o pthread_yield.so
```

Copy pthread_yield.so in the AOW3 game directory and then edit the AoW3Launcher.sh file and add the following:

```
export LD_PRELOAD="pthread_yield.so"
```

Do this at the bottom of the file but before exec ./AoW3Launcher after this the game should then launch as normal.
