---
title: "Slime"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Slime"
license: "GFDL-1.3-or-later"
categories: ["Development"]
revision: 883917
updated: "2026-08-26"
---

# Slime

> **This article or section is a candidate for merging with [Common Lisp](Common_Lisp.md).** **Notes:** This could be a sub section in this article because its so short. (Discuss in [Talk:Slime](https://wiki.archlinux.org/title/Talk:Slime))

[SLIME](https://slime.common-lisp.dev/) (Superior Lisp Interaction Mode for [Emacs](Emacs.md)) provides a development environment for Common Lisp in [Emacs](Emacs.md). This article assumes that [SBCL](http://www.sbcl.org) will be used. It can be replaced with [other](https://en.wikipedia.org/wiki/Lisp_%28programming_language%29) implementations, e.g. [CMUCL](https://www.cons.org/cmucl/), [ECL](https://ecl.common-lisp.dev/), [CLISP](https://clisp.sourceforge.io/).

## Installation

[Install](Help/Reading.md#installation-of-packages) [emacs-slime](https://archlinux.org/packages/?name=emacs-slime) and your preferred Common Lisp implementation. Alternatively, SLIME can be installed via [quicklisp](https://archlinux.org/packages/?name=quicklisp).

## Configuration

To make use of SLIME, add the following lines to your [init file](https://www.gnu.org/software/emacs/manual/html_mono/emacs.html#Init-File):

```
(setq inferior-lisp-program "/path/to/lisp-executable")
(add-to-list 'load-path "/usr/share/emacs/site-lisp/slime/")
(require 'slime)
(slime-setup)
```

Then run `M-x slime` from within emacs.

Alternatively, for a fancier SLIME setup, you can change the above lines to:

```
(setq inferior-lisp-program "/path/to/lisp-executable")
(add-to-list 'load-path "/usr/share/emacs/site-lisp/slime/")
(require 'slime)
(slime-setup '(slime-fancy))
```

## Resources

- [The Common Lisp wiki](https://www.cliki.net/)
- [Practical Common Lisp](https://www.gigamonkeys.com/book/)
- [Structure and Interpretation of Computer Programs](https://github.com/sarabander/sicp-pdf)
- [Paul Graham's Lisp resources](https://www.paulgraham.com/lisp.html).
