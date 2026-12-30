---
title: "NetHack"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/NetHack"
license: "GFDL-1.3-or-later"
categories: ["Gaming"]
revision: 885535
updated: "2026-09-11"
---

# NetHack

[NetHack](https://www.nethack.org/) is a single-player dungeon exploration game.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [nethack](https://archlinux.org/packages/?name=nethack) package.

## Configuration

Create the file `~/.nethackrc`.

Options can either be put one on each line, or on one line separated by commas. For a full list of available options, refer to the guidebook located at `/usr/share/doc/nethack/Guidebook.txt` or the [NetHack Wiki](https://nethackwiki.com/wiki/Options).

### Directional keys

By default, NetHack uses the `yuhjklbn` movement keys. You can change this to use a numerical pad by enabling it in the options.

`~/.nethackrc`
```
OPTIONS=number_pad
```

A `number_pad=-1` setting enables letter keys with compatibility for `qwertz` keyboards.

### Graphics

NetHack uses broken dashes and pipes to draw the walls, but can be configured to use continuous lines which often looks better.

`~/.nethackrc`
```
OPTIONS=symset:DECgraphics
```

### Pickup types

By default, you will automatically pick up any item you walk over which can get annoying since too many items will weight you down. You can either disable auto pickup all together, or specify which items to always pick up and ignore the rest.

To never auto pickup anything, add the following.

`~/.nethackrc`
```
OPTIONS=!autopickup
```

To only auto pickup gold but ignore anything else, add the following instead.

`~/.nethackrc`
```
OPTIONS=pickup_types:$
```

### Boulder visibility

By default boulders are hard to see since they use a grave `` ` `` symbol. The following option changes boulders to be easier to see by changing them to `0`.

`~/.nethackrc`
```
SYMBOLS=S_boulder:0
```

## See also

- [NetHack Wiki](https://nethackwiki.com)
- [Guidebook for NetHack 5.0](https://www.nethack.org/v500/Guidebook.html)
- [NetHack on Strategy Wiki](https://strategywiki.org/wiki/NetHack)
- [Dr. Kildeer's Guide to NetHack](https://www.alt.org/nethack/mirror/www.geocities.com/TimesSquare/Portal/2416/index.html)
