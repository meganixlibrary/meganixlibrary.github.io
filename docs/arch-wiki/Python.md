---
title: "Python"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Python"
license: "GFDL-1.3-or-later"
categories: ["Programming languages"]
revision: 883398
updated: "2026-08-15"
---

# Python

**Related articles**

- [/Virtual environment](Python/Virtual_environment.md)
- [Django](Django.md)
- [List of applications/Utilities#Python IDEs](List_of_applications/Utilities/development.md#python-ides)
- [List of programming languages](List_of_programming_languages.md)
- [Python package guidelines](https://wiki.archlinux.org/title/Python_package_guidelines)
- [mod_wsgi](Apache_HTTP_Server/mod_wsgi.md)

From [Wikipedia:Python (programming language)](https://en.wikipedia.org/wiki/Python_%28programming_language%29):

Python is a [high-level](https://en.wikipedia.org/wiki/High-level_programming_language), [general-purpose](https://en.wikipedia.org/wiki/General-purpose_programming_language) programming language that emphasizes [code readability](https://en.wikipedia.org/wiki/Computer_programming#Readability_of_source_code), simplicity, and ease-of-writing with the use of [significant indentation](https://en.wikipedia.org/wiki/Off-side_rule)… and [garbage collection](https://en.wikipedia.org/wiki/Garbage_collection_%28computer_science%29). Python supports multiple [programming paradigms](https://en.wikipedia.org/wiki/Programming_paradigm) but with an emphasis on [object-oriented programming](https://en.wikipedia.org/wiki/Object-oriented_programming) and [dynamic typing](https://en.wikipedia.org/wiki/Type_system#Dynamic_type_checking_and_runtime_type_information).

From [What is Python?](https://docs.python.org/3/faq/general.html#what-is-python):

- it is an interpreted, interactive, object-oriented programming language;
- it incorporates modules, exceptions, dynamic typing, very high level dynamic data types, and classes;
- it supports multiple programming paradigms beyond object-oriented programming, such as procedural and functional programming;
- it combines remarkable power with very clear syntax;
- it has interfaces to many system calls and libraries, as well as to various window systems, and is extensible in C or C++;
- it is also usable as an extension language for applications that need a programmable interface;
- it is portable—it runs on many Unix variants including Linux and macOS, and on Windows.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [python](https://archlinux.org/packages/?name=python) package.

### Other versions

Previous and future versions of Python are available via the [Arch User Repository](https://wiki.archlinux.org/title/Arch_User_Repository) (AUR). These are useful for applications or projects that require specific versions, or just for curiosity. See [Status of Python versions](https://devguide.python.org/versions/) and [Status key](https://devguide.python.org/versions/#status-key) for more information.

**Feature** (can accept new features) and **prerelease** (no new features can go in):

- Python 3.15: [python315](https://aur.archlinux.org/packages/python315/) (AUR) (prerelease)

**Bugfix** (also called **maintenance** or **stable**):

- Python 3.14: [python314-freethreaded](https://aur.archlinux.org/packages/python314-freethreaded/) (AUR) ([free-threaded](https://docs.python.org/3/howto/free-threading-python.html)—with [Global Interpreter Lock](https://wiki.python.org/moin/GlobalInterpreterLock), or GIL, disabled)
- Python 3.13: [python313](https://aur.archlinux.org/packages/python313/) (AUR)
- Python 3.13: [python313-freethreaded](https://aur.archlinux.org/packages/python313-freethreaded/) (AUR) (free-threaded)

**Security** (accept security fixes only):

- Python 3.12: [python312](https://aur.archlinux.org/packages/python312/) (AUR)
- Python 3.11: [python311](https://aur.archlinux.org/packages/python311/) (AUR)
- Python 3.10: [python310](https://aur.archlinux.org/packages/python310/) (AUR)

[End-of-life](https://endoflife.date/python) (unmaintained):

- Python 3.9: [python39](https://aur.archlinux.org/packages/python39/) (AUR) — [PEP 596](https://peps.python.org/pep-0596/)
- Python 3.8: [python38](https://aur.archlinux.org/packages/python38/) (AUR) — [PEP 569](https://peps.python.org/pep-0569/)
- Python 3.7: [python37](https://aur.archlinux.org/packages/python37/) (AUR) — [PEP 537](https://peps.python.org/pep-0537/)
- Python 3.6: [python36](https://aur.archlinux.org/packages/python36/) (AUR) — [PEP 494](https://peps.python.org/pep-0494/)
- Python 2.7: [python2](https://aur.archlinux.org/packages/python2/) (AUR) — [Sunsetting Python 2](https://www.python.org/doc/sunset-python-2/)

Each of these packages installs a distinct binary named after the version number, e.g. *python3.13* for Python 3.13, allowing multiple versions to coexist on a system. You can also use [pyenv(1)](https://man.archlinux.org/man/pyenv.1) or [uv](https://archlinux.org/packages/?name=uv) to easily install and switch between multiple versions of Python.

Extra modules and libraries for old versions of Python may be found in the AUR by searching for `python<version without period>`, e.g. searching for `python310` for Python 3.10 modules.

You can also download the source for any release on the <https://www.python.org/downloads/> page.

### Alternative implementations

The [python](https://archlinux.org/packages/?name=python) package installs [CPython](https://github.com/python/cpython), the [reference implementation](https://en.wikipedia.org/wiki/Python_%28programming_language%29#Reference_implementation) of Python. However, there are also [other implementations](https://en.wikipedia.org/wiki/Python_%28programming_language%29#Other_implementations) available. These implementations are usually based on older versions of Python and are not fully compatible with CPython.

Implementations available on Arch Linux include:

- **IronPython** — An implementation of the Python programming language which is tightly integrated with [.NET](NET.md). It can use .NET libraries and allows .NET programs to use Python libraries.
  <https://ironpython.net> || [ironpython2](https://aur.archlinux.org/packages/ironpython2/) (AUR), [ironpython3](https://aur.archlinux.org/packages/ironpython3/) (AUR)

- **Jython** — An implementation of the Python language written in Java. It can be used to embed Python scripting into Java programs or use Java libraries in Python programs.
  <https://www.jython.org/> || [jython](https://archlinux.org/packages/?name=jython)

- **micropython** — Python for microcontrollers. It includes a small subset of the Python standard library and is optimized to run on microcontrollers and in constrained environments.
  <https://micropython.org/> || [micropython](https://aur.archlinux.org/packages/micropython/) (AUR)

- **[PyPy](PyPy.md)** — A Python implementation written in Python. It has speed and memory usage advantages compared to CPython.
  <https://www.pypy.org> || [pypy](https://archlinux.org/packages/?name=pypy), [pypy3](https://archlinux.org/packages/?name=pypy3)

### Alternative shells

The [python](https://archlinux.org/packages/?name=python) package includes an interactive [Python shell](https://realpython.com/python-repl/) ([REPL](https://en.wikipedia.org/wiki/Read%E2%80%93eval%E2%80%93print_loop)) which can be launched with the `python` command. The following shells are also available:

- **bpython** — A fancy interface for the Python interpreter.
  <https://bpython-interpreter.org/> || [bpython](https://archlinux.org/packages/?name=bpython)

- **IPython** — A powerful interactive Python shell.
  <https://ipython.org/> || [ipython](https://archlinux.org/packages/?name=ipython)

- **[Jupyter](Jupyter.md)** — A web-based computation application powered by IPython.
  <https://jupyter.org/> || [jupyterlab](https://archlinux.org/packages/?name=jupyterlab), [jupyter-notebook](https://archlinux.org/packages/?name=jupyter-notebook)

- **ptpython** — An advanced Python REPL built with [prompt-toolkit](https://github.com/prompt-toolkit/python-prompt-toolkit).
  <https://github.com/prompt-toolkit/ptpython> || [ptpython](https://aur.archlinux.org/packages/ptpython/) (AUR)

## Package management

There are several ways to install Python packages on Arch Linux.

### Arch repositories

A large number of popular packages are available in the [official repositories](https://wiki.archlinux.org/title/Official_repositories) and [AUR](https://wiki.archlinux.org/title/Arch_User_Repository). This is [the preferred way](System_maintenance.md#use-the-package-manager-to-install-software) to install system-wide packages, and the only method officially supported on Arch Linux.

### Third-party packages

Developers working with Python may need to use packages or package versions not available in the Arch repositories. The recommended practice is to use a separate [virtual environment](Python.md#virtual-environment) to isolate each project, preventing conflicts with system packages in `/usr`. Various tools are available to install packages within a virtual environment:

- **[pip(1)](https://man.archlinux.org/man/pip.1)** — The official package installer for Python.
  <https://pip.pypa.io/> || [python-pip](https://archlinux.org/packages/?name=python-pip)

- **pipx** — A specialized package installer that can only be used to install packages with CLI entrypoints (but not library packages).
  <https://pipx.pypa.io> || [python-pipx](https://archlinux.org/packages/?name=python-pipx)

- **Poetry** — Python dependency management and packaging made easy. Poetry is a single tool to develop, build, publish, and track dependencies for Python projects.
  <https://python-poetry.org/> || [python-poetry](https://archlinux.org/packages/?name=python-poetry)

- **Conda** — Conda provides package, dependency, and environment management for any language. Conda was originally created for Python, and is popular for scientific computing, data science and machine learning. Conda is the package manager of the [miniforge](https://github.com/conda-forge/miniforge) community distribution and the [Anaconda](https://repo.anaconda.com/) and [Miniconda](https://docs.anaconda.com/miniconda/) distributions.
  <https://docs.conda.io> || [python-conda](https://aur.archlinux.org/packages/python-conda/) (AUR)

- **uv** — An extremely fast Python package installer and resolver, written in Rust. A single tool to replace *pip*, pip-tools, *pipx*, *poetry*, *pyenv*, *twine*, *virtualenv*, and more.
  <https://docs.astral.sh/uv/> || [uv](https://archlinux.org/packages/?name=uv)

*pip*, *pipx*, *poetry* and *uv* install packages from the [Python Package Index](https://pypi.org/) and other indexes. Conda and Miniconda use the [Anaconda repositories](https://repo.anaconda.com/).

As an alternative to virtual environments, `pip install --user` can be used to install packages into the [user scheme](https://pip.pypa.io/en/latest/user_guide/#user-installs) instead of `/usr`. This separates packages per-user rather than per-project. Virtual environments are usually the better choice.

See the [Python Packaging User Guide](https://packaging.python.org/) for the official best practices for package management.

> **Note:** There are also tools integrating *pip* with *pacman* by automatically generating PKGBUILDs for specified PyPI packages: see [Creating packages#PKGBUILD generators](https://wiki.archlinux.org/title/Creating_packages#PKGBUILD_generators).

> **Tip:** [pipenv](https://pipenv.pypa.io) provides a single CLI for [Pipfile](https://github.com/pypa/pipfile), *pip* and [virtualenv](Python/Virtual_environment.md). It is available as [python-pipenv](https://archlinux.org/packages/?name=python-pipenv).

### Historical notes

Historically, *easy_install* (part of [python-setuptools](https://archlinux.org/packages/?name=python-setuptools)) was used to install packages distributed as [Eggs](https://packaging.python.org/glossary/#term-Egg). *easy_install* and Eggs have been replaced with *pip* and [Wheels](https://packaging.python.org/glossary/#term-Wheel). See [pip vs easy_install](https://packaging.python.org/en/latest/discussions/pip-vs-easy-install/) and [Package Formats](https://packaging.python.org/en/latest/discussions/package-formats/) for more information.

Previous versions of *pip* could install third-party packages system-wide, but this caused a number of problems outlined in [PEP668](https://peps.python.org/pep-0668/). The system-wide environment is now marked as an [externally managed environment](https://packaging.python.org/en/latest/specifications/externally-managed-environments/), and *pip* no longer allows system-wide installation.

## Widget bindings

The following [widget toolkit](https://en.wikipedia.org/wiki/Widget_toolkit) bindings are available:

- **Tkinter** — The standard Python interface to the [Tk](https://www.tcl.tk/) GUI toolkit.
  <https://docs.python.org/3/library/tkinter.html> || [python](https://archlinux.org/packages/?name=python)

- **Qt for Python (PySide2)** — The official Python bindings for [Qt](Qt.md)5.
  <https://www.qt.io/qt-for-python> || [pyside2](https://aur.archlinux.org/packages/pyside2/) (AUR), [pyside2-tools](https://aur.archlinux.org/packages/pyside2-tools/) (AUR)

- **Qt for Python (PySide6)** — The official Python bindings for [Qt](Qt.md)6.
  <https://www.qt.io/qt-for-python> || [pyside6](https://archlinux.org/packages/?name=pyside6), [pyside6-tools](https://archlinux.org/packages/?name=pyside6-tools)

- **pyQt** — A set of Python bindings for Qt.
  <https://riverbankcomputing.com/software/pyqt/intro> || [python-pyqt5](https://archlinux.org/packages/?name=python-pyqt5), [python-pyqt6](https://archlinux.org/packages/?name=python-pyqt6)

- **PyGObject** — Python bindings for GObject based libraries such as [GTK](GTK.md), [GStreamer](GStreamer.md), WebKitGTK, GLib, and GIO.
  <https://pygobject.readthedocs.io/> || [python-gobject](https://archlinux.org/packages/?name=python-gobject)

- **wxPython** — A cross-platform GUI toolkit for Python which wraps [wxWidgets](https://www.wxwidgets.org/).
  <https://wxpython.org/> || [python-wxpython](https://archlinux.org/packages/?name=python-wxpython)

To use these with Python, you may also need to install the associated widget toolkit packages (e.g. [tk](https://archlinux.org/packages/?name=tk) must also be installed to use Tkinter).

## Tips and tricks

### Virtual environment

Python provides tools to create isolated *virtual environments* into which packages may be installed without conflicting with other virtual environments or the system packages. Virtual environments can also run applications with different versions of Python on the same system.

See [Python/Virtual environment](Python/Virtual_environment.md) for details.

### Tab completion in Python shell

[Tab completion](https://docs.python.org/3/tutorial/interactive.html) is available in the interactive shell by default. Note that the readline completer will only complete names in the global namespace. You can use [python-jedi](https://archlinux.org/packages/?name=python-jedi) for a richer tab completion experience [\[1\]](https://jedi.readthedocs.io/en/latest/docs/usage.html#tab-completion-in-the-python-shell).

### List packages built for a specific Python version

Sometimes it is useful to know which installed packages were built for a specific version of Python. For example,

```
$ pacman -Qoq /usr/lib/python3.12
```

will list all those built for Python version 3.12. This is especially useful when the official Python version is updated and one wants to get a list of packages from the [AUR](https://wiki.archlinux.org/title/Arch_User_Repository) that need rebuilding because they were built for a possibly no longer installed Python version, see [#Module not found after Python version update](Python.md#module-not-found-after-python-version-update).

## Troubleshooting

### Module not found after Python version update

A Python-based application might output `No module named module_name` for an installed dependency named `module_name` after having upgraded the [python](https://archlinux.org/packages/?name=python) package to a new minor version (e.g. from version 3.10 to 3.11).

The above scenario happens when a dependency is not available for that Python version or not installed at all. Python packages are installed in a versioned site-packages directory (`/usr/lib/pythonX.Y/site-packages` if system-wide, or `~/.local/lib/pythonX.Y/site-packages/` if per-user, where `X.Y` is a version like "3.11"). So whenever there is a new minor version upgrade, the Python-based package built with previous Python version must be rebuilt against the new one in order to be properly used.

Please notice it is the user's responsibility to rebuild non-official packages, including Python-based packages installed from AUR. See [AUR#Updating packages](https://wiki.archlinux.org/title/Arch_User_Repository#Updating_packages) and [FAQ#What if I run a full system upgrade and there will be an update for a shared library, but not for the applications that depend on it?](https://wiki.archlinux.org/title/Frequently_asked_questions#What_if_I_run_a_full_system_upgrade_and_there_will_be_an_update_for_a_shared_library,_but_not_for_the_applications_that_depend_on_it?)

## See also

### Official

- [Official Python documentation](https://docs.python.org/) (Can be installed with the [python-docs](https://archlinux.org/packages/?name=python-docs) package for offline access.)
- [Official Python tutorial](https://docs.python.org/3/tutorial/index.html)

### Third-Party

- [Automate the Boring Stuff with Python](https://automatetheboringstuff.com/) - Creative Commons book
- [Awesome Python](https://github.com/vinta/awesome-python) - A curated list of Python resources
- [A Byte of Python](https://python.swaroopch.com/) - Creative Commons book
- [Cracking Codes With Python](https://inventwithpython.com/cracking/) - Free online book
- [Crash into Python](https://stephensugden.com/crash_into_python/) - Free tutorial
- [Python Debugging With Pdb](https://realpython.com/python-debugging-pdb/) - Guide to using `pdb`, the Python debugger
- [Dive Into Python](https://diveintopython3.net/) - Creative Commons book
- [Fluent Python](https://www.oreilly.com/library/view/fluent-python-2nd/9781492056348/) - Commercial book
- [Introducing Python](https://www.oreilly.com/library/view/introducing-python-2nd/9781492051374/) - Commercial book
- [Invent Your Own Computer Games with Python](https://inventwithpython.com/invent4thed/) - Free online book
- [Learn Python](https://learnpython.org/) - Free interactive tutorial
- [Learn Python the Hard Way](https://learnpythonthehardway.org/) - Commercial book
- [Pythonspot Python Tutorials](https://pythonspot.com) - Free online tutorials
- [Think Python](https://greenteapress.com/wp/think-python-2e//) - Creative Commons book
