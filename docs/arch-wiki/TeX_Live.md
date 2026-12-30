---
title: "TeX Live"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/TeX_Live"
license: "GFDL-1.3-or-later"
aliases: ["LaTeX", "Latex", "TeX", "Tex"]
categories: ["TeX"]
revision: 868833
updated: "2026-03-12"
---

# TeX Live

**Related articles**

- [TeX Live/FAQ](TeX_Live/FAQ.md)
- [TeX Live/CJK](TeX_Live/CJK.md)
- [Tectonic](Tectonic.md)

According to [Wikipedia](https://en.wikipedia.org/wiki/TeX_Live):

**TeX Live** is a free software distribution for the [TeX](https://en.wikipedia.org/wiki/TeX) typesetting system that includes major TeX-related programs, macro packages, and fonts.

TeX Live includes:

- many TeX engines, such as:
  - [pdfTeX](https://en.wikipedia.org/wiki/pdfTeX)
  - [XeTeX](https://en.wikipedia.org/wiki/XeTeX)
  - [LuaTeX](https://en.wikipedia.org/wiki/LuaTeX)
- basic macro packages (called *formats* in TeX parlance), such as:
  - [LaTeX](https://en.wikipedia.org/wiki/LaTeX)
  - [ConTeXt](https://en.wikipedia.org/wiki/ConTeXt)
- many user-produced packages

Alternatives to TeX Live include MikTex and [Tectonic](Tectonic.md), they come with a minimal install, downloading the necessary packages on the go.

## Arch-packaged TeX Live vs native TeX Live

There are multiple ways to install TeX Live. While a snapshot of TeX Live should be available from the Arch Linux package repositories (as described below), that snapshot is in most cases updated only once a year. In contrast, TeX Live itself is a rolling release distribution, based on the model of the user having to upgrade once a year, but with individual package upgrades available on a sub-daily basis.

The advantages of having a native and up-to-date TeX Live installation include having access to the latest features and bug fixes and to the relevant documentation. While it *is* possible to upgrade or install an individual package without having native TeX Live (see `TEXMFLOCAL` and `TEXMFHOME`), this requires extra care - it is necessary to ensure that the versions of all relevant packages are mutually compatible.

> **Note:** Multiple installations of TeX Live can peacefully coexist on a single system.

### Native TeX Live

#### Installation

See the [quickinstall](https://tug.org/texlive/quickinstall.html) documentation, and, if necessary, the [full](https://tug.org/texlive/doc/texlive-en/texlive-en.html) documentation. The process boils down to:

1. downloading the netinstall [archive](https://mirror.ctan.org/systems/texlive/tlnet/install-tl-unx.tar.gz)
2. unpacking the archive and changing to the newly created directory
3. running the install script, `perl ./install-tl`, which starts an interactive installation procedure within a text interface
   1. setting the wanted installation path or paths
   2. optionally, choosing a subset of the package *collections* provided by TeX Live
   3. optionally, choosing the Letter paper size as the default, as opposed to A4
   4. waiting for everything to download
4. As the install script will notify you at the end of the process, it's necessary to add the TeX Live installation to the system executable and documentation paths: `PATH`, `MANPATH`, `INFOPATH`. The install script prints the exact additions that are required before exiting.

Or, alternatively, install the [texlive-installer](https://aur.archlinux.org/packages/texlive-installer/) (AUR) package and run `install-tl` while following above procedure.

#### Updating

See the [tlmgr](https://tug.org/texlive/doc/tlmgr.html) documentation, `tlmgr update --all` upgrades all packages from the collections chosen during the installation. It will also install any packages that are newly added to an installed TeX Live collection.

Once a year, when there's a new TeX Live release, `tlmgr update --all` will fail and it will be necessary to install TeX Live anew.

### Arch-packaged TeX Live

- The [texlive](https://archlinux.org/groups/x86_64/texlive/) group contains most TeX Live packages, categorised based on upstream collections (see [\[1\]](https://tex.stackexchange.com/questions/356831/tex-live-package-collection-organisation)).
  - [texlive-basic](https://archlinux.org/packages/?name=texlive-basic), the core installation, based on the *medium* upstream install scheme. The package includes [pacman hooks](https://wiki.archlinux.org/title/Pacman#Hooks) to automate *mktexlsr*, *fmtutil* and *updmap*.
  - [texlive-latex](https://archlinux.org/packages/?name=texlive-latex) contains essential LaTeX packages. (For instance, if you intend to use `pdflatex`, then you need this package).
  - [texlive-latexrecommended](https://archlinux.org/packages/?name=texlive-latexrecommended) and [texlive-latexextra](https://archlinux.org/packages/?name=texlive-latexextra) contain many useful LaTeX packages, such as `polyglossia`, `amsmath` and `graphicx`.
  - [texlive-fontsrecommended](https://archlinux.org/packages/?name=texlive-fontsrecommended) contains essential fonts (including the default Latin Modern)
  - [texlive-fontsextra](https://archlinux.org/packages/?name=texlive-fontsextra) contains additional fonts, which can be viewed on the [LaTeX Font Catalogue](https://www.tug.org/FontCatalogue/).
  - [texlive-xetex](https://archlinux.org/packages/?name=texlive-xetex) and [texlive-luatex](https://archlinux.org/packages/?name=texlive-luatex) contain packages for XeTeX and LuaTeX respectively.
  - [texlive-bibtexextra](https://archlinux.org/packages/?name=texlive-bibtexextra) contains the [BibLaTeX](https://ctan.org/pkg/biblatex) package and additional BibTeX styles and bibliography databases.
  - [texlive-mathscience](https://archlinux.org/packages/?name=texlive-mathscience) contains essential packages for mathematics, natural sciences and computer science.
  - [texlive-pictures](https://archlinux.org/packages/?name=texlive-pictures) contains packages for producing graphics, pictures and diagrams
- The [texlive-lang](https://archlinux.org/groups/x86_64/texlive-lang/) group contains packages providing character sets and features for languages with non-Latin characters.
- [biber](https://archlinux.org/packages/?name=biber) provides an alternative bibliography processing backend for BibLaTeX.

Note that some tools in [texlive-binextra](https://archlinux.org/packages/?name=texlive-binextra) have optional dependencies which are not automatically installed. For example, *latexindent* depends on [perl-yaml-tiny](https://archlinux.org/packages/?name=perl-yaml-tiny) and [perl-file-homedir](https://archlinux.org/packages/?name=perl-file-homedir).

> **Tip:** If you are missing specific *.sty* files, you can run `pacman -F` to find the Arch package that provides them:
>
> `$ pacman -F soul.sty`
> ```
> extra/texlive-plaingeneric 2023.66594-19 (texlive)
>     usr/share/texmf-dist/tex/generic/soul/soul.sty
> ```

Whenever there is a need to install a TeX package available on [CTAN](https://www.ctan.org/), run the following to determine whether it is included in an Arch *texlive-* package:

```
$ tlmgr info ctan_package_name | grep collection
```

This will potentially list the name of a TeX Live collection which corresponds to an Arch *texlive-* package (also check the [texlive](https://archlinux.org/groups/x86_64/texlive/) group to confirm whether such package exists). For instance, an output of `collection: collection-plaingeneric` means that TeX package is included in [texlive-plaingeneric](https://archlinux.org/packages/?name=texlive-plaingeneric).

Alternatively, `tlmgr` can be used to manually install a single TeX package (see below).

> **Note:** Some tools and utilities included in TeX Live rely on [ghostscript](https://archlinux.org/packages/?name=ghostscript), [perl](https://archlinux.org/packages/?name=perl), [python](https://archlinux.org/packages/?name=python), or [ruby](https://archlinux.org/packages/?name=ruby). See the optional dependencies of each package for details.

#### tllocalmgr

> **Warning:** It has been suggested that tllocalmgr will no longer work. See [\[2\]](https://bbs.archlinux.org/viewtopic.php?id=286197).

The *tllocalmgr* utility, provided by [tllocalmgr](https://aur.archlinux.org/packages/tllocalmgr/) (AUR), lets you install (and update) packages from CTAN as [pacman](https://wiki.archlinux.org/title/Pacman) packages. See [its usage](https://github.com/hv15/tllocalmgr/blob/master/tllocalmgr#L835) (`-h`) for details.

#### tlmgr

With [texlive-basic](https://archlinux.org/packages/?name=texlive-basic), the `tlmgr` utility should work out of the box. By default, it requires root privileges to run:

```
# tlmgr install package_name
```

If you want to run it without root privileges, use the built-in user mode feature. This installs the CTAN packages to `~/texmf` by default. `tlmgr` must first initialise this directory. To do this, run:

```
$ tlmgr init-usertree
```

Now, you can use user mode:

```
$ tlmgr --usermode install package_name
```

To change the package install location, change the `TEXMFHOME` environment variable.

```
$ export TEXMFHOME="$HOME/.local/texmf"
$ tlmgr init-usertree
$ ...
```

`tlmgr` will guess a good mirror on its own. If you want, though, you can explicitly set your preferred [mirror](https://www.ctan.org/mirrors). You need to append `/systems/texlive/tlnet` to the path of the mirror. For example:

```
$ tlmgr option repository http://mirrors.rit.edu/CTAN/systems/texlive/tlnet
```

#### Package documentation

The packages in the official repositories do not contain the documentation or source files of font/macro packages.

For offline access with `texdoc`, [install](Help/Reading.md#installation-of-packages) the whole TeX Live documentation and source files with [texlive-doc](https://archlinux.org/packages/?name=texlive-doc).

You can also access the documentation online at:

- <https://tug.org/texlive/Contents/live/doc.html>
- <https://ctan.org/> – the central place for all kinds of material around TeX
- <https://texdoc.org/> (`http://texdoc.org/pkg/packagename` directly yields the relevant PDF)

## Usage

See the following resources:

- [Wikibooks:LaTeX](https://en.wikibooks.org/wiki/LaTeX)
- [The Not So Short In­tro­duc­tion to LaTeX 2ε](https://tobi.oetiker.ch/lshort/lshort.pdf)
- [Getting to Grips with LaTeX – Andrew Roberts](https://www.andy-roberts.net/writing/latex)
- [The TeX FAQ](https://www.texfaq.org/)

Some use a [TeX editor](List_of_applications/Documents/markup-languages.md#tex-editors) for creating documents.

### High-level wrappers for compiling documents

It almost always makes more sense to use a higher-level automation tool such as [latexmk(1)](https://man.archlinux.org/man/latexmk.1) (used by Overleaf [\[3\]](https://www.overleaf.com/learn/how-to/How_does_Overleaf_compile_my_project%3F)), [rubber(1)](https://man.archlinux.org/man/rubber.1) or [arara(1)](https://man.archlinux.org/man/arara.1), instead of calling things like [pdflatex(1)](https://man.archlinux.org/man/pdflatex.1) directly, mostly because lower-level tools need to be run multiple times in general for completely compiling a single document.

### texmf trees and Kpathsea

texmf trees (*texmf* stands for TeX and [Metafont](https://en.wikipedia.org/wiki/Metafont)) should follow the [TeX Directory Structure](https://tug.org/tds/), or files may not be found.[\[4\]](https://www.tug.org/texlive/doc/texlive-en/texlive-en.html#x1-110002.3)

TeX Live uses the [Kpathsea](https://tug.org/texinfohtml/kpathsea.html) library to lookup paths by filename across multiple texmf trees and the current working directory.

Kpathsea searches the following variables in the reverse order (later trees override earlier ones).

| Variables | Arch default 1) | Used by [\[5\]](https://www.tug.org/texlive/doc/texlive-en/texlive-en.html#x1-110002.3) |
|---|---|---|
| `TEXMFDIST` | `/usr/share/texmf-dist` | files of the original distribution |
| `TEXMFLOCAL` | `/usr/local/share/texmf:/usr/share/texmf` | administrators for system-wide installation of additional or updated macros, fonts, etc. |
| `TEXMFSYSVAR` | `/var/lib/texmf` | updmap and fmtutil (user mode) to store (cached) runtime data |
| `TEXMFSYSCONFIG` | `/etc/texmf` | updmap and fmtutil (user mode) to store modified configuration data |
| `TEXMFHOME` | `~/texmf` | users for their own individual installations of additional or updated macros, fonts, etc. |
| `TEXMFVAR` | `~/.texlive/texmf-var` | updmap and fmtutil (sys mode) to store (cached) runtime data |
| `TEXMFCONFIG` | `~/.texlive/texmf-config` | updmap and fmtutil (sys mode) to store modified configuration data |
| `TEXMFCACHE` | `$TEXMFSYSVAR;$TEXMFVAR` | ConTeXt MkIV and LuaLaTeX to store (cached) runtime data |

> **Note:** The default values are defined in `/etc/texmf/web2c/texmf.cnf`[\[6\]](https://gitlab.archlinux.org/archlinux/packaging/packages/texlive-texmf/-/blob/main/texmf.cnf.patch); they can be overridden with [environment variables](Environment_variables.md).

Kpathsea provides the [kpsewhich(1)](https://man.archlinux.org/man/kpsewhich.1) command to lookup paths. When run with the `--var-brace-value=VARIABLE` argument it can also print the values of variables.

Kpathsea uses filename databases (`ls-R`) to speed up searches in system-wide texmf trees (configured with the `TEXMFDBS` variable). This means that when system-wide file trees are changed, [mktexlsr(1)](https://man.archlinux.org/man/mktexlsr.1) or `texhash` (a symlink) need to be run as [root](Users_and_groups.md#overview). Fortunately the [texlive-basic](https://archlinux.org/packages/?name=texlive-basic) automates this with a [pacman hook](https://wiki.archlinux.org/title/Pacman#Hooks) targeting all default system-wide texmf trees but `/usr/local/share/texmf`.[\[7\]](https://gitlab.archlinux.org/archlinux/packaging/packages/texlive-texmf/-/blob/main/70-mktexlsr.hook) So as long as you install system-wide packages via [pacman](https://wiki.archlinux.org/title/Pacman) you should not need to run *mktexlsr* or *texhash* at all.

> **Tip:** For setting up a local repository you can create the `~/texmf/tex/{format}/` directory structure (`{format}` is usually `latex`), where custom classes are located in the root of the `./{format}` folder and other local files get placed in a folder with the same name (e.g. `mycustompackage.sty` goes to `./{formats}/mycustompackage/mycustompackage.sty`), then run `texhash` to update the user database.

## Tips and tricks

### Changing default paper size

> **The factual accuracy of this article or section is disputed.** **Reason:** It is possible by directly editing the config files.[\[8\]](https://tug.org/pipermail/tex-live/2009-April/020692.html) (Discuss in [Talk:TeX Live](https://wiki.archlinux.org/title/Talk:TeX_Live))

It is currently impossible to set the default page size using the texlive tools, because they do not work with the standard Arch package.

Usually, you would run `texconfig` or `tlmgr`, which are also capable of changing other useful settings.

You can edit the configuration files as follows.

- To set the paper size for the *pdftex* family of commands (*pdftex*, *pdflatex*, etc) edit `/etc/texmf/tex/generic/tex-ini-files/pdftexconfig.tex` file.

which can also be discovered by running `kpsewhich pdftexconfig.tex`. Change the two lines that specify the `pdfpageheight` and `pdfpagewidth`. For example, to use letter size, change

```
\pdfpageheight = 297 true mm
\pdfpagewidth  = 210 true mm
```

to

```
\pdfpageheight = 11 true in
\pdfpagewidth  = 8.5 true in
```

Unfortunately, this will not have any effect until the binary *.fmt* files are rebuilt. You can do this with `fmtutil-sys`. Re-installing [texlive-bin](https://archlinux.org/packages/?name=texlive-bin) with [pacman](https://wiki.archlinux.org/title/Pacman) will also do this for you.

- For *dvips*, you can use the `-t` option to specify the paper size: `dvips -t letter foo.dvi`. To change the default, edit `/etc/texmf/dvips/config/config.ps` file.

which can also be discovered with `kpsewhich config.ps`. The end of this file has sections that list all the paper sizes that *dvips* knows about. The first listed paper size will be the default. Just move the one that you want to be the default to the top of the list. The behavior of *dvips* will be affected as soon as the file file is changed.

### Making fonts available to Fontconfig

By default, the fonts that come with the various TeX Live packages are not automatically available to [Fontconfig](Font_configuration.md). If you want to use them with, say XeTeX or [LibreOffice](LibreOffice.md), the easiest approach is to create a symlink in the font directory to a subdirectory in your [user's font path](Font_configuration.md#font-paths). Run the following for an OpenType font:

```
$ ln -s /usr/share/texmf-dist/fonts/opentype/public/some_fonts_you_want ~/font_path/OTF/
```

To make them available to fontconfig, run:

```
$ fc-cache ~/font_path
$ mkfontscale ~/font_path/OTF
$ mkfontdir ~/font_path/OTF
```

Similar steps follow for TrueType fonts and Type 1 fonts. In the lines above, substitute `opentype` with `truetype` or `type1` and substitute `OTF` with `TTF` or `Type1`.

Alternatively, [texlive-basic](https://archlinux.org/packages/?name=texlive-basic) contains the file `/usr/share/fontconfig/conf.avail/09-texlive-fonts.conf` that contains a list of the font directories used by TeX Live. You can use this file with:

```
# ln -s /usr/share/fontconfig/conf.avail/09-texlive-fonts.conf /etc/fonts/conf.d/09-texlive-fonts.conf
```

And then update fontconfig:

```
$ fc-cache && mkfontscale && mkfontdir
```

> **Note:**
> - This may cause conflicts with XeTeX/XeLaTeX if the same fonts are (separately) available to both TeX and Fontconfig, i.e. if multiple copies of the same font are available on the search path.
> - Type 1 fonts will not be available in LibreOffice 5.3 and later.

### Updating babelbib language definitions

If you have the very specific problem of [babelbib](https://www.ctan.org/pkg/babelbib) not having the latest language definitions that you need, and you do not want to recompile everything, you can get them manually from <https://www.tug.org/texlive/devsrc/Master/texmf-dist/tex/latex/babelbib/> and put them in `/usr/share/texmf-dist/tex/latex/babelbib/`. For example:

```
$ cd /usr/share/texmf-dist/tex/latex/babelbib/ 
# wget https://www.tug.org/texlive/devsrc/Master/texmf-dist/tex/latex/babelbib/romanian.bdf
# wget [...all-other-language-files...]
# wget https://www.tug.org/texlive/devsrc/Master/texmf-dist/tex/latex/babelbib/babelbib.sty
```

Afterwards, you need to run `texhash` to update the TeX database:

```
# texhash
```

## Troubleshooting

### Mismatched LaTeX support files detected

If you receive the following error when compiling a LaTeX document,

```
! LaTeX Error: Mismatched LaTeX support files detected.
(LaTeX)        Loading 'expl3.sty' aborted!
(LaTeX)        
(LaTeX)        The L3 programming layer in the LaTeX format
(LaTeX)        is dated 2025-01-18, but in your TeX tree the files require
(LaTeX)        at least 2026-01-19.
```

then you probably have outdated `fmt` files in your home directory (specifically in `$(kpsewhich -var-value TEXMFVAR)/web2c`) that are not compatible with the system-wide TeX Live installation. These files are not managed by `pacman` so they have to be removed manually after updating an Arch-packaged TeX Live installation.[\[9\]](https://tex.stackexchange.com/questions/585664/how-to-solve-mismatched-latex-support-files-problem-permanently/598609#598609)[\[10\]](https://tug.org/texlive/scripts-sys-user.html#returntosys)

## See also

- [TeX Live documentation](https://tug.org/texlive/doc.html)
- Question and answer sites
  - [TeX - LaTeX Stack Exchange](https://tex.stackexchange.com/)
  - [TopTeX (TeX site on TopAnswers)](https://topanswers.xyz/tex)
- [Detexify LaTeX handwritten symbol recognition](http://detexify.kirelabs.org/)
