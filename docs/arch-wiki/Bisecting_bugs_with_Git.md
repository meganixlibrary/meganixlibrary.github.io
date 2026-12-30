---
title: "Bisecting bugs with Git"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Bisecting_bugs_with_Git"
license: "GFDL-1.3-or-later"
aliases: ["Bisect"]
categories: ["Package management", "Version control system"]
revision: 876071
updated: "2026-05-22"
---

# Bisecting bugs with Git

**Related articles**

- [Kernel#Debugging regressions](Kernel.md#debugging-regressions)

When reporting bugs encountered with projects such as [Mesa](OpenGL.md) or Linux [kernel](Kernel.md), a user may often be asked to [bisect](https://en.wikipedia.org/wiki/Bisection_%28software_engineering%29) between the last known version that worked for them and the newer version which is causing them problems in order to see what is the troublesome commit.

On [Arch Linux](https://wiki.archlinux.org/title/Arch_Linux) this can be done fairly trivially thanks to the functionality of the [Arch User Repository](https://wiki.archlinux.org/title/Arch_User_Repository) (AUR).

## Reverting to an older release

It might be useful to confirm that it is the new package release that is causing the problem. [Downgrading packages](https://wiki.archlinux.org/title/Downgrading_packages) on Arch can be accomplished trivially as long as an older version of the package is still stored as cache on your system, or you can use [Arch Linux Archive](https://wiki.archlinux.org/title/Arch_Linux_Archive).

> **Note:** Even if the older version fixes the problem it is still possible that is not a bug within the program, but a problem with the packages as provided by Arch.

## Building package from git

In order to bisect we are going to need to build a version of package from [git](Git.md). This can be accomplished by building the *-git* package from the [AUR](https://wiki.archlinux.org/title/Arch_User_Repository).

## Setting up the bisect

Once package is successfully built you need to change into the git root directory in the `src/` directory. The name of the git root directory is often the same as `pkgname` (or without the `-git` suffix):

```
$ cd src/git_root
```

From there you can start the process of bisecting:

```
$ git bisect start
```

The following command will show you all the tags you can use to specify where to bisect:

```
$ git tag
```

Following on from the earlier example, we will assume that the version *oldver* worked for us while *newver* did not:

```
$ git bisect good oldver
$ git bisect bad newver
```

Now that we have our good and bad versions tagged we can proceed to test commits.

## Bisecting

Change back into the directory with the PKGBUILD. If you are still in the directory mentioned in the previous section this can be accomplished like so:

```
$ cd ../..
```

You can now rebuild and install the specific revision of the package:

```
$ makepkg -efsi
```

> **Note:** It is very important to keep the `-e` prefix intact as otherwise it will remove all the changes you have made.

> **Tip:** Alternatively, to build the package in a [clean chroot](https://wiki.archlinux.org/title/Clean_chroot), run `extra-x86_64-build` (provided by [devtools](https://archlinux.org/packages/?name=devtools)) and install it using `pacman -U` afterwards.

Once the new package is installed you can test for your previously discovered error. Return to the directory you were in the previous section:

```
$ cd src/git_root
```

If you encountered your problem, tell that the revision was bad:

```
$ git bisect bad
```

If you did not encounter your problem, tell that the revision it was good:

```
$ git bisect good
```

Then do as described at the beginning of this section again and repeat until git bisect names the troublesome commit.

> **Note:**
> - You may need to run a `make clean` after issuing the `git bisect` command.
> - It will actually count down the number of steps all the way down to zero, so it is important not to stop until it actually names the first bad commit.

## Speeding up builds

See [makepkg#Improving build times](https://wiki.archlinux.org/title/Makepkg#Improving_build_times).

### modprobed-db

If bisecting the kernel, build times can be cut by 50% to 80% by [disabling unused modules](Kernel.md#building-a-smaller-kernel).

### ccache

> **This article or section is a candidate for merging with [ccache](Ccache.md).** **Notes:** ccache usage is out of scope here. (Discuss in [Talk:Bisecting bugs with Git](https://wiki.archlinux.org/title/Talk:Bisecting_bugs_with_Git))

If you are bisecting a large project built using `gcc`, it might be possible to reduce build times by enabling [ccache](Ccache.md). It may take several build iterations before you start to see benefits from the cache, however. The likelihood of cache hits generally increases as the distance between bisection points decreases.

To be effective, before the first build configure

```
$ ccache --set-config=sloppiness=locale,time_macros,include_file_mtime,include_file_ctime
```

especially because each git checkout may update more mtimes and ctimes than strictly necessary.

To monitor the effectiveness of ccache, before starting each build run

```
$ ccache --zero-stats
$ watch ccache --show-stats
```

> **Note:** Ccache is effective *only when* compiling *exactly identical* sources.

## Restoring package

Reverting to an original version of the package can be done by installing the package from repositories with [pacman](https://wiki.archlinux.org/title/Pacman).

## See also

- [git-bisect(1)](https://man.archlinux.org/man/git-bisect.1)
- [Gentoo:Kernel git-bisect](https://wiki.gentoo.org/wiki/Kernel_git-bisect)
- [Fighting regressions with git bisect](https://git-scm.com/docs/git-bisect-lk2009.html)
