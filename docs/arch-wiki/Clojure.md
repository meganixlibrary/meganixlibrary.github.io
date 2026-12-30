---
title: "Clojure"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Clojure"
license: "GFDL-1.3-or-later"
categories: ["Lisp dialects"]
revision: 868577
updated: "2026-03-09"
---

# Clojure

**Related articles**

- [Common Lisp](Common_Lisp.md)
- [Emacs Lisp](Emacs.md)
- [Scheme](Scheme.md)

[Clojure](https://clojure.org/) is a dialect of Lisp and a dynamic, functional, general-purpose programming language that targets the [Java](Java.md) Virtual Machine, the [CLR](https://clojure.org/about/clojureclr) and [JavaScript](https://clojurescript.org/).

## Installation

[Install](Help/Reading.md#installation-of-packages) the [clojure](https://archlinux.org/packages/?name=clojure) package.

## REPL

To run the REPL, install [leiningen](https://leiningen.org/) by [leiningen](https://archlinux.org/packages/?name=leiningen) package. After installation, you will need to create this directory for lein.

```
mkdir -p ~/.lein
```

Then in a terminal type:

```
lein repl
```

### m2 repo location

To change the location of the m2 repo add this to your profiles.clj:

```
{:user {:local-repo #=(eval (str (System/getenv "XDG_CACHE_HOME") "/m2"))
        :repositories  {"local" {:url #=(eval (str "file://" (System/getenv "XDG_DATA_HOME") "/m2"))
                                 :releases {:checksum :ignore}}}
        }}
```

## See also

- [Wikipedia:Clojure](https://en.wikipedia.org/wiki/Clojure)
