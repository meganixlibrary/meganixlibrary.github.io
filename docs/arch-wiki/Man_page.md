---
title: "man page"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Man_page"
license: "GFDL-1.3-or-later"
aliases: ["Man", "Manpage"]
categories: ["Command-line", "Document markup languages"]
revision: 883748
updated: "2026-08-21"
---

# man page

**Related articles**

- [Color output in console#man](Color_output_in_console.md#man)

[man pages](https://en.wikipedia.org/wiki/Man_page)—abbreviation for "manual pages"—are the form of documentation that is available on almost all UNIX-like operating systems, including [Arch Linux](https://wiki.archlinux.org/title/Arch_Linux). The command used to display them is [man(1)](https://man.archlinux.org/man/man.1).

In spite of their scope, manual pages are designed to be self-contained documents, consequently limiting themselves to referring to other manual pages when discussing related subjects. This is in sharp contrast with the hyperlink-aware [Info documents](GNU.md#texinfo)—[GNU](GNU.md) attempt at replacing the traditional manual page format.

## Installation

[man-db](https://archlinux.org/packages/?name=man-db) implements *man* on Arch Linux, and [less](Core_utilities.md#essentials) is the default pager used with *man*. [mandoc](https://archlinux.org/packages/?name=mandoc) can also be used.

[man-pages](https://archlinux.org/packages/?name=man-pages) provides both the Linux and the POSIX.1 man pages [\[1\]](https://gitlab.archlinux.org/archlinux/packaging/packages/man-pages/-/blob/main/PKGBUILD#L64-67).

Some localized man pages are also available:

- [man-pages-cs](https://archlinux.org/packages/?name=man-pages-cs) for Czech
- [man-pages-da](https://archlinux.org/packages/?name=man-pages-da) for Danish
- [man-pages-de](https://archlinux.org/packages/?name=man-pages-de) for German
- [man-pages-el](https://archlinux.org/packages/?name=man-pages-el) for Greek
- [man-pages-es](https://archlinux.org/packages/?name=man-pages-es) for Spanish
- [man-pages-fi](https://archlinux.org/packages/?name=man-pages-fi) for Finnish
- [man-pages-fr](https://archlinux.org/packages/?name=man-pages-fr) for French
- [man-pages-hu](https://archlinux.org/packages/?name=man-pages-hu) for Hungarian
- [man-pages-id](https://archlinux.org/packages/?name=man-pages-id) for Indonesian
- [man-pages-it](https://archlinux.org/packages/?name=man-pages-it) for Italian
- [man-pages-ja](https://aur.archlinux.org/packages/man-pages-ja/) (AUR) for Japanese
- [man-pages-mk](https://archlinux.org/packages/?name=man-pages-mk) for Macedonian
- [man-pages-nl](https://archlinux.org/packages/?name=man-pages-nl) for Dutch
- [man-pages-pl](https://archlinux.org/packages/?name=man-pages-pl) for Polish
- [man-pages-pt_br](https://archlinux.org/packages/?name=man-pages-pt_br) for Brazilian Portuguese
- [man-pages-ro](https://archlinux.org/packages/?name=man-pages-ro) for Romanian
- [man-pages-ru](https://archlinux.org/packages/?name=man-pages-ru) for Russian
- [man-pages-sr](https://archlinux.org/packages/?name=man-pages-sr) for Serbian
- [man-pages-sv](https://archlinux.org/packages/?name=man-pages-sv) for Swedish
- [man-pages-tr](https://aur.archlinux.org/packages/man-pages-tr/) (AUR) for Turkish
- [man-pages-uk](https://archlinux.org/packages/?name=man-pages-uk) for Ukrainian
- [man-pages-vi](https://archlinux.org/packages/?name=man-pages-vi) for Vietnamese
- [man-pages-zh_cn](https://archlinux.org/packages/?name=man-pages-zh_cn) for Simplified Chinese
- [man-pages-zh_tw](https://archlinux.org/packages/?name=man-pages-zh_tw) for Traditional Chinese

You can also search for all of the available localized man pages [on the official repositories](https://archlinux.org/packages/?sort=&q=man-pages-) and [on the AUR](https://aur.archlinux.org/packages?K=man-pages-).

## Accessing man pages

To read a man page, simply enter:

```
$ man page_name
```

Manuals are sorted into several [sections](https://en.wikipedia.org/wiki/Man_page#Manual_sections). Each section has an intro, such as [intro(1)](https://man.archlinux.org/man/intro.1), [intro(2)](https://man.archlinux.org/man/intro.2) and so on. For a full listing see [man-pages(7) § Sections of the manual pages](https://man.archlinux.org/man/man-pages.7#Sections_of_the_manual_pages).

Man pages are usually referred to by their name, followed by their section number in parentheses. Often there are multiple man pages of the same name, such as [man(1)](https://man.archlinux.org/man/man.1) and [man(7)](https://man.archlinux.org/man/man.7). In this case, give man the section number followed by the name of the man page, for example:

```
$ man 5 passwd
```

to read the man page on `/etc/passwd`, rather than the `passwd` utility.

Or equivalently, the man page followed by the section number, separated by a period:

```
$ man passwd.5
```

## Searching manuals

Man pages can be searched when the exact name of a page is not known using any of the following equivalent commands:

```
$ man -k expression
$ man --apropos expression
$ apropos expression
```

`expression` is interpreted as a regular expression by default.

To search for keywords in whole page texts, use the `-K` option instead.

> **Note:** The search feature is provided by a dedicated cache. By default, maintenance of that cache is handled by `man-db.service` which gets periodically triggered by `man-db.timer`. If you are getting a "nothing appropriate" message for every search, try manually regenerating the cache by running `mandb` as root.

One-line descriptions of man pages can be displayed using the `whatis` command. For example, for a brief description of the man page sections about `ls`, type:

`$ whatis ls`
```
ls (1p)              - list directory contents
ls (1)               - list directory contents
```

## Page width

The man page width is controlled by the `MANWIDTH` environment variable.

If the number of columns in the terminal is too small (e.g. the window width is narrow), the line breaks will be wrong. This can be very disturbing for reading. You can fix this by setting the `MANWIDTH` on `man` invocation. With [Bash](Bash.md), that would be:

`~/.bashrc`
```
man() {
    local width=$(tput cols)
    [ $width -gt $MANWIDTH ] && width=$MANWIDTH
    env MANWIDTH=$width \
    man "$@"
}
```

## Reading local man pages

You can use some applications to view man pages:

- **[Emacs](Emacs.md)** — The extensible and self-documenting editor can also be used to read man pages with the built-in M-x `man` command.
  <https://www.gnu.org/software/emacs/> || [emacs](https://archlinux.org/packages/?name=emacs)

- **GNOME Help** — Help viewer for [GNOME](GNOME.md). Part of [gnome](https://archlinux.org/groups/x86_64/gnome/). It can show man pages via `yelp man:<name>` or the undocumented `Ctrl+L` keybinding from an existing window.
  <https://apps.gnome.org/Yelp/> || [yelp](https://archlinux.org/packages/?name=yelp)

- **KHelpCenter** — Application to show [KDE](KDE.md) Applications' documentation. Part of [kde-system](https://archlinux.org/groups/x86_64/kde-system/). Man pages are in *UNIX manual pages* or by running `khelpcenter man:<name>`.
  <https://apps.kde.org/khelpcenter/> || [khelpcenter](https://archlinux.org/packages/?name=khelpcenter)

- **[Konqueror](https://en.wikipedia.org/wiki/Konqueror)** — KDE file manager and web browser. It can show man pages via `man:<name>`.
  <https://konqueror.org/> || [konqueror](https://archlinux.org/packages/?name=konqueror)

- **[neovim](Neovim.md)** — The editor can be used to read man pages using the built-in `:Man name` command, or configured as a man pager with `export MANPAGER='nvim +Man!'`. Supports highlighting and navigation between command-line flags, keywords, and other man pages. Automatically generates an outline using section headers, command-line flags, and keywords as entries (available via `gO`).
  <https://neovim.io/> || [neovim](https://archlinux.org/packages/?name=neovim)

- **xman** — Provides a categorized look at man pages.
  <https://xorg.freedesktop.org/> || [xorg-xman](https://archlinux.org/packages/?name=xorg-xman)

Using browsers such as [lynx](https://archlinux.org/packages/?name=lynx) and [Firefox](Firefox.md) to view man pages allows users to reap info pages' main benefit of hyperlinked text. Alternatives include the following:

### Conversion to HTML

#### mandoc

Install the [mandoc](https://archlinux.org/packages/?name=mandoc) package. To convert a page, for example `free(1)`:

```
$ mandoc -Thtml -Ostyle=style.css /usr/share/man/man1/free.1.gz > free.html
```

Now open the file called `free.html` in your favourite browser.

#### man2html

First, install [man2html](https://archlinux.org/packages/?name=man2html) from the official repositories.

Now, convert a man page:

```
$ man free | man2html -compress -cgiurl man$section/$title.$section$subsection.html > ~/man/free.html
```

Another use for `man2html` is exporting to raw, printer-friendly text:

```
$ man free | man2html -bare > ~/free.txt
```

#### man -H

The [man-db](https://archlinux.org/packages/?name=man-db) implementation also has the ability to do this on its own:

```
$ man -H free
```

This will read your `BROWSER` [environment variable](Environment_variables.md) to determine the browser. You can override this by passing the binary to the `-H` option.

#### roffit

First install [roffit](https://aur.archlinux.org/packages/roffit/) (AUR).

To convert a man page:

```
$ gunzip -c /usr/share/man/man1/free.1.gz | roffit > free.html
```

### Conversion to PDF

man pages have always been printable: they are written in [troff(1)](https://man.archlinux.org/man/troff.1), which is fundamentally a typesetting language. Therefore, you can easily convert man pages to any of the formats supported as output devices by *groff*, which is used by [man-db](https://archlinux.org/packages/?name=man-db). For a list of output devices, see the `-T` option in [groff(1)](https://man.archlinux.org/man/groff.1) (or [mandoc(1)](https://man.archlinux.org/man/mandoc.1) if you use the [mandoc](https://archlinux.org/packages/?name=mandoc) package).

This will produce a PDF file:

```
$ man -Tpdf manpage > filename
```

Caveats: Fonts are generally limited to Times at hardcoded sizes. Some man pages were specifically designed for terminal viewing, and will not look right in PS or PDF form.

### Qman

For an alternative interface for reading manual pages, one that supports modern features such as hyperlinks and history, install [qman](https://aur.archlinux.org/packages/qman/) (AUR). You can now use `qman` in the place of `man`:

```
$ qman ls    # Display the manual page for ls
$ qman -k ls # Perform apropos on 'ls'
```

> **Note:** Qman will not function without a properly configured mandb search cache. Instructions on how to set this up are provided in section [#Searching manuals](Man_page.md#searching-manuals).

For more information and troubleshooting, see the project's [GitHub page](https://github.com/plp13/qman).

## Online man pages

> **Warning:** Some distributions provide patched or outdated manual pages that differ from those provided by Arch Linux.

- [Arch Linux manual pages](https://man.archlinux.org) – Contains man pages from Arch Linux packages. Used for [man page links](https://wiki.archlinux.org/title/Template:Man) from the wiki. You can also use the `!archman` bang with search engines like [DuckDuckGo](https://duckduckgo.com/bangs) or [Brave](https://search.brave.com/bangs) to search through the Arch manual pages directly.
- [man7.org](https://man7.org/linux/man-pages/index.html) – The Linux man-pages project. Upstream of the [man-pages](https://archlinux.org/packages/?name=man-pages) package.
- [manned.org](https://manned.org/) – Collection from various Linux distributions, BSD, etc., with multiple package versions.
- [linux.die.net](https://linux.die.net/man/)
- [man.cx](https://man.cx/) – Man pages extracted from Debian testing.
- [Debian man pages](https://manpages.debian.org/)
- [Ubuntu man pages](https://manpages.ubuntu.com/)
- [DragonFlyBSD man pages](https://leaf.dragonflybsd.org/cgi/web-man)
- [FreeBSD man pages](https://www.freebsd.org/cgi/man.cgi)
- [NetBSD man pages](https://man.netbsd.org/)
- [OpenBSD man pages](https://man.openbsd.org)
- [Plan 9 Manual – Volume 1](https://man.cat-v.org/plan_9/)
- [Inferno Manual – Volume 1](https://man.cat-v.org/inferno/)
- [The UNIX and Linux forums man page repository](https://www.unix.com/man-page-repository.php)

Note that while [man-pages](https://archlinux.org/packages/?name=man-pages) provides man pages for POSIX.1-2017 (see [\[2\]](https://gitlab.archlinux.org/archlinux/packaging/packages/man-pages/-/blob/main/PKGBUILD#L64-67)), an official online reference also exists:

- [POSIX.1-2024](https://pubs.opengroup.org/onlinepubs/9799919799/)
- [POSIX.1-2017](https://pubs.opengroup.org/onlinepubs/9699919799/)

There is also a [comparison table](https://gist.github.com/rixx/6cb5fa38f694009ad0bd50c275bb61f2) of the online databases.

> **Tip:** The online Arch manual pages can be rendered in the terminal using this command: `curl -sL 'https://man.archlinux.org/man/clang.raw' | man -l -`

## Noteworthy man pages

Here follows a non-exhaustive list of noteworthy pages that might help you understand a lot of things more in-depth. Some of them might serve as a good reference (like the ASCII table).

- [ascii(7)](https://man.archlinux.org/man/ascii.7)
- [boot(7)](https://man.archlinux.org/man/boot.7)
- [charsets(7)](https://man.archlinux.org/man/charsets.7)
- [chmod(1)](https://man.archlinux.org/man/chmod.1)
- [credentials(7)](https://man.archlinux.org/man/credentials.7)
- [fstab(5)](https://man.archlinux.org/man/fstab.5)
- [file-hierarchy(7)](https://man.archlinux.org/man/file-hierarchy.7)
- [systemd(1)](https://man.archlinux.org/man/systemd.1)
- [locale(1p)](https://man.archlinux.org/man/locale.1p), [locale(5)](https://man.archlinux.org/man/locale.5), [locale(7)](https://man.archlinux.org/man/locale.7)
- [printf(3)](https://man.archlinux.org/man/printf.3)
- [proc(5)](https://man.archlinux.org/man/proc.5)
- [regex(7)](https://man.archlinux.org/man/regex.7)
- [signal(7)](https://man.archlinux.org/man/signal.7)
- [term(5)](https://man.archlinux.org/man/term.5), [term(7)](https://man.archlinux.org/man/term.7)
- [termcap(5)](https://man.archlinux.org/man/termcap.5)
- [terminfo(5)](https://man.archlinux.org/man/terminfo.5)
- [utf-8(7)](https://man.archlinux.org/man/utf-8.7)

More generally, have a look at [category 7 (miscellaneous) pages](https://man7.org/linux/man-pages/dir_section_7.html):

```
$ man -s 7 -k ".*" 
```

Arch Linux specific pages:

- [alpm-hooks(5)](https://man.archlinux.org/man/alpm-hooks.5)
- [libalpm(3)](https://man.archlinux.org/man/libalpm.3)
- [makepkg(8)](https://man.archlinux.org/man/makepkg.8)
- [makepkg.conf(5)](https://man.archlinux.org/man/makepkg.conf.5)
- [makepkg-template(1)](https://man.archlinux.org/man/makepkg-template.1)
- [mkinitcpio(8)](https://man.archlinux.org/man/mkinitcpio.8)
- [pacman(8)](https://man.archlinux.org/man/pacman.8)
- [pacman.conf(5)](https://man.archlinux.org/man/pacman.conf.5)
- [pacman-conf(8)](https://man.archlinux.org/man/pacman-conf.8)
- [pacman-key(8)](https://man.archlinux.org/man/pacman-key.8)

> **This article or section needs expansion.** **Reason:** Add a section on writing man pages, including conversion tools like [pandoc-cli](https://archlinux.org/packages/?name=pandoc-cli), [ruby-ronn-ng](https://archlinux.org/packages/?name=ruby-ronn-ng), [asciidoc](https://archlinux.org/packages/?name=asciidoc), [help2man](https://archlinux.org/packages/?name=help2man), [go-md2man](https://archlinux.org/packages/?name=go-md2man), [txt2man](https://archlinux.org/packages/?name=txt2man), [scdoc](https://archlinux.org/packages/?name=scdoc), [info2man](https://aur.archlinux.org/packages/info2man/) (AUR), [pod2man](https://aur.archlinux.org/packages/pod2man/) (AUR), [go-md2man](https://archlinux.org/packages/?name=go-md2man), etc. (Discuss in [Talk:Man page](https://wiki.archlinux.org/title/Talk:Man_page))

## See also

- [Gentoo:man page](https://wiki.gentoo.org/wiki/man_page)
- [Write The Fine Manual with pod2man](https://linuxtidbits.wordpress.com/2013/08/21/wtfm-write-the-fine-manual-with-pod2man-text-converter/)
- [History of UNIX Manpages](https://manpages.bsd.lv/history.html)
