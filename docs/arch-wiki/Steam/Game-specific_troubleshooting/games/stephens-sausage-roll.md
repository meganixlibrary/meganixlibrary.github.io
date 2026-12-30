---
title: "Steam/Game-specific troubleshooting: Games: Stephen's Sausage Roll"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Steam/Game-specific_troubleshooting#Stephen's_Sausage_Roll"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 886286
updated: "2026-09-26"
part_of: "Steam/Game-specific_troubleshooting/games.md"
---

# Steam/Game-specific troubleshooting: Games: Stephen's Sausage Roll

## No sound

If using [native libraries](../../Troubleshooting.md#steam-native-runtime) and [libpulse](https://archlinux.org/packages/?name=libpulse) is installed, Unity may try to use that library for sound and fail. To test if this is the problem, try removing [libpulse](https://archlinux.org/packages/?name=libpulse) or renaming the package files that are named `libpulse-simple*`. To see which [libpulse](https://archlinux.org/packages/?name=libpulse) files are relevant, run:

`$ pacman -Qql libpulse | grep /usr/lib/libpulse-simple`
```
/usr/lib/libpulse-simple.so
/usr/lib/libpulse-simple.so.0
/usr/lib/libpulse-simple.so.0.1.0
```

If renaming any of those files works for you, you can proceed with the following instructions (revert any renaming you just did). Browse to the game's directory:

```
$ cd "$HOME/.steam/root/steamapps/common/Stephen's Sausage Roll"
```

And create a sub-directory that we can use to hold 0-byte look-alike library files:

```
$ mkdir noload/
```

Use `touch` to create 0-byte versions of the above files that we want the dynamic linker to skip, e.g.:

```
$ touch noload/{libpulse-simple.so,libpulse-simple.so.0,libpulse-simple.so.0.1.0}
```

> **Note:** Only a 0-byte `libpulse-simple.so.0` file may be required.

After you have created these 0-byte files, you can now attempt to run the game binary directly, telling the dynamic linker to use our 0-byte files:

```
$ LD_LIBRARY_PATH="noload/:$LD_LIBRARY_PATH" ./Sausage.x86_64
```

If everything works up to this point, prepend `noload/` to your `LD_LIBRARY_PATH`.

Again, this should work because Steam checks for a `noload/` directory relative to the game's directory. The dynamic linker should respect the `$LD_LIBRARY_PATH` variable and fail to load the necessary [libpulse](https://archlinux.org/packages/?name=libpulse) files. The game should then fallback to plain ALSA.
