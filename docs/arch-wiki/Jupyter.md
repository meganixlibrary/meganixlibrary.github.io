---
title: "Jupyter"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Jupyter"
license: "GFDL-1.3-or-later"
categories: ["Science"]
revision: 842220
updated: "2025-07-30"
---

# Jupyter

[Jupyter](https://en.wikipedia.org/wiki/Project_Jupyter) is a project which produces browser-based interactive environments for programming, mathematics, and data science. It supports a number of languages via plugins ("kernels"), such as [Python](Python.md), [Ruby](Ruby.md), [Haskell](Haskell.md), [R](R.md), [Scala](Scala.md), [Julia](Julia.md) and [Kotlin](https://en.wikipedia.org/wiki/Kotlin_%28programming_language%29).

JupyterLab is "Jupyter’s Next-Generation Notebook Interface", while Jupyter Notebook is the original. See the [Jupyter website](https://jupyter.org/) for a comparison.

## Installation

- For JupyterLab, [install](Help/Reading.md#installation-of-packages) the [jupyterlab](https://archlinux.org/packages/?name=jupyterlab) package.
- For Jupyter Notebook, [install](Help/Reading.md#installation-of-packages) the [jupyter-notebook](https://archlinux.org/packages/?name=jupyter-notebook) package.

To install third-party Jupyter Notebook extensions for the current user, use the `--user` option while executing `jupyter nbextension install`. To do the same for [installation of JupyterLab extensions](https://jupyterlab.readthedocs.io/en/stable/user/extensions.html?highlight=advanced%20usage#advanced-usage), set the following [environment variable](Environment_variables.md):

```
JUPYTERLAB_DIR=$HOME/.local/share/jupyter/lab
```

and verify it by running `jupyter lab paths`. Then onwards follow usual installation instructions.

## Running

To start JupyterLab run:

```
$ jupyter lab
```

To start Jupyter Notebook run:

```
$ jupyter notebook
```

Navigate to the URL given on the standard output if a web browser does not automatically open.

To start JupyterLab without launching browser and listening on port `9999` run

```
$ jupyter lab --no-browser --port 9999
```

To change the default behavior, edit the configuration file:

`~/.jupyter/jupyter_lab_config.py`
```
c = get_config()
c.ExtensionApp.open_browser = False
c.ServerApp.port = 9999
```

See `jupyter lab --help-all` for an overview of all options or run `jupyter lab --generate-config` to generate a default configuration file.

## Kernels

### C++

Install the [cling-jupyter-git](https://aur.archlinux.org/packages/cling-jupyter-git/) (AUR) package.

### Haskell

Install the [ihaskell](https://archlinux.org/packages/?name=ihaskell) package. Then run `ihaskell install`.

### Julia

Install the [julia](https://archlinux.org/packages/?name=julia) package and run `julia` to get a REPL prompt. Then run:

```
using Pkg
Pkg.add("IJulia")
```

See the [Julia manual](https://docs.julialang.org/en/v1/stdlib/Pkg/) for more details on package management.

### Python

Python 3 kernel is used by default via [python-ipykernel](https://archlinux.org/packages/?name=python-ipykernel).

### Perl

Install the [iperl](https://aur.archlinux.org/packages/iperl/) (AUR) package and run `iperl`. Then press `Ctrl+d`. Now if you run jupyter you will see perl there.

### R

Install the [r-irkernel](https://aur.archlinux.org/packages/r-irkernel/) (AUR) package. Then in an R console run:

```
require(IRkernel)
IRkernel::installspec()
```

Alternatively you could follow the [installation instructions](R.md#jupyter-notebook) in [IR Kernel](https://github.com/IRkernel/IRkernel).

### Rust

Install the [evcxr_jupyter](https://aur.archlinux.org/packages/evcxr_jupyter/) (AUR) package.

### SageMath

Install the [sagemath](https://archlinux.org/packages/?name=sagemath) package.

### Octave

Install the [jupyter-octave_kernel](https://aur.archlinux.org/packages/jupyter-octave_kernel/) (AUR) package.

### Maxima

Install the [maxima-jupyter-git](https://aur.archlinux.org/packages/maxima-jupyter-git/) (AUR) package.

### Cadabra

Install the [cadabra2](https://aur.archlinux.org/packages/cadabra2/) (AUR) package.

### Kotlin

Install the [python-kotlin-jupyter-kernel](https://aur.archlinux.org/packages/python-kotlin-jupyter-kernel/) (AUR) package.

## Interactive widgets in JupyterLab

> **The factual accuracy of this article or section is disputed.** **Reason:** The linked issue is specific to [python-matplotlib](https://archlinux.org/packages/?name=python-matplotlib), the title of this section is overly general. The linked comment says to use `%matplotlib ipympl`, while the following instruction here contains `%matplotlib widget`. It would be much better to link to a proper documentation on matplotlib's magic commands. (Discuss in [Talk:Jupyter](https://wiki.archlinux.org/title/Talk:Jupyter))

In order to enable interactive widgets in Jupyter Lab [install](Help/Reading.md#installation-of-packages) [python-ipympl](https://archlinux.org/packages/?name=python-ipympl) and [jupyterlab-widgets](https://archlinux.org/packages/?name=jupyterlab-widgets) according to [this github issue](https://github.com/matplotlib/ipympl/issues/9#issuecomment-341908855). Afterwards, in your notebook use:

```
%matplotlib widget
```

Don't forget to restart you JupyterLab instance after installing extensions.

It also might be helpful to **RMB->Clear Outputs of All Cells** after your extension manipulations

## See also

- [Official website](https://jupyter.org/)
- [JupyterHub](JupyterHub.md)
