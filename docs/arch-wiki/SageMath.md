---
title: "SageMath"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/SageMath"
license: "GFDL-1.3-or-later"
aliases: ["Sage-mathematics"]
categories: ["Numerical analysis"]
revision: 832344
updated: "2025-04-20"
---

# SageMath

**Related articles**

- [Matlab](MATLAB.md)
- [Octave](Octave.md)
- [Mathematica](Mathematica.md)

[SageMath](https://www.sagemath.org) (formerly **Sage**) is a program for numerical and symbolic mathematical computation that uses [Python](Python.md) as its main language. It is meant to provide an alternative for commercial programs such as Maple, Matlab, and Mathematica.

SageMath provides support for the following:

- **Calculus**: using [Maxima](https://en.wikipedia.org/wiki/Maxima_%28software%29) and [SymPy](https://en.wikipedia.org/wiki/SymPy).
- **Linear Algebra**: using the [GSL](https://en.wikipedia.org/wiki/GNU_Scientific_Library), [SciPy](https://en.wikipedia.org/wiki/SciPy) and [NumPy](https://en.wikipedia.org/wiki/NumPy).
- **Statistics**: using [R](https://en.wikipedia.org/wiki/R_%28programming_language%29) (through RPy) and SciPy.
- **Graphs**: using [matplotlib](https://en.wikipedia.org/wiki/matplotlib).
- An **interactive shell** using [IPython](https://en.wikipedia.org/wiki/IPython).
- Access to **Python modules** such as [PIL](https://en.wikipedia.org/wiki/Python_Imaging_Library), [SQLAlchemy](https://en.wikipedia.org/wiki/SQLAlchemy), etc.

## Installation

- [sagemath](https://archlinux.org/packages/?name=sagemath) contains the command-line version;
- [sagemath-doc](https://archlinux.org/packages/?name=sagemath-doc) for HTML documentation and inline help from the command line.

> **Note:** Many Sage packages are available as [optional dependencies](https://wiki.archlinux.org/title/Pacman#Installing_packages) of the [sagemath](https://archlinux.org/packages/?name=sagemath) package or in [AUR](https://wiki.archlinux.org/title/Arch_User_Repository), therefore they have to be installed additionally as normal Arch packages in order to take advantage of their features. Note that there is no need to install them with `sage -i`, in fact this command will not work if you installed SageMath with pacman.

## Usage

SageMath mainly uses Python as a scripting language with a few [modifications](https://doc.sagemath.org/html/en/tutorial/afterword.html#section-mathannoy) to make it better suited for mathematical computations.

### SageMath command-line

SageMath can be started from the command-line:

```
$ sage
```

For information on the SageMath command-line see [this page](https://doc.sagemath.org/html/en/reference/repl/index.html).

The command-line is based on the IPython shell so you can use all its [tricks](https://doc.sagemath.org/html/en/tutorial/interactive_shell.html) with SageMath. For an extensive tutorial on IPython see the community maintained [IPython Cookbook](https://ipython-books.github.io/).

Note, however, that it is not very comfortable for some uses such as plotting. When you try to plot something, for example:

```
sage: plot(sin,(x,0,10))
```

SageMath opens the plot in an external application.

### Jupyter Notebook

SageMath also provides a kernel for the [Jupyter](https://jupyter.org/) notebook. To use it, launch the notebook with the command

```
$ jupyter notebook
```

and choose "SageMath" in the drop-down "New..." menu. The SageMath Jupyter notebook supports [LaTeX](TeX_Live.md) output via the `%display latex` command and 3D plots if [jmol](https://archlinux.org/packages/?name=jmol) is installed.

### Cantor

[Cantor](https://apps.kde.org/cantor/) is an application included in the KDE Edu Project. It acts as a front-end for various mathematical applications such as Maxima, SageMath, Octave, Scilab, etc. See the [Cantor page](https://wiki.sagemath.org/Cantor) on the Sage wiki for more information on how to use it with SageMath.

Cantor can be installed with the [cantor](https://archlinux.org/packages/?name=cantor) package or as part of the [kde-applications](https://archlinux.org/groups/x86_64/kde-applications/) or [kde-education](https://archlinux.org/groups/x86_64/kde-education/) groups.

## Optional additions

### SageTeX

If you have [TeX Live](TeX_Live.md) installed on your system, you may be interested in [using SageTeX](https://doc.sagemath.org/html/en/tutorial/sagetex.html), a package that makes the inclusion of SageMath code in LaTeX files possible. TeX Live is made aware of SageTeX automatically so you can start using it straight away.

As a simple example, here is how you include a Sage 2D plot in your TEX document (assuming you use `pdflatex`):

- include the `sagetex` package in the preamble of your document with the usual

```
\usepackage{sagetex}
```

- create a `sagesilent` environment in which you insert your code:

```
\begin{sagesilent}
dob(x) = sqrt(x^2 - 1) / (x * arctan(sqrt(x^2 - 1)))
dpr(x) = sqrt(x^2 - 1) / (x * log( x + sqrt(x^2 - 1)))
p1 = plot(dob,(x, 1, 10), color='blue')
p2 = plot(dpr,(x, 1, 10), color='red')
ptot = p1 + p2
ptot.axes_labels(['$\\xi$','$\\frac{R_h}{\\max(a,b)}$'])
\end{sagesilent}
```

- create the plot, e.g. inside a `float` environment:

```
\begin{figure}
\begin{center}
\sageplot[width=\linewidth]{ptot}
\end{center}
\end{figure}
```

- compile your document with the following procedure:

```
$ pdflatex <doc.tex>
$ sage <doc.sagetex.sage>
$ pdflatex <doc.tex>
```

- you can have a look at your output document.

The full documentation of SageTeX is available on [CTAN](https://ctan.org/pkg/sagetex).

## Troubleshooting

### TeX Live does not recognize SageTex

If your TeX Live installation does not find the SageTex package, you can try the following procedure (as root or use a local folder):

- Copy the files to the texmf directory:

```
# cp /opt/sage/local/share/texmf/tex/* /usr/share/texmf/tex/
```

- Refresh TeX Live:

```
# texhash /usr/share/texmf/
texhash: Updating /usr/share/texmf/.//ls-R... 
texhash: Done.
```

## See also

- [Official Website](https://www.sagemath.org/)
- [SageMath Documentation](https://doc.sagemath.org/)
- [Planet Sage](https://planet.sagemath.org/)
- [SageMath Wiki](https://wiki.sagemath.org/)
- [Software Used by SageMath](https://www.sagemath.org/links-components.html)
