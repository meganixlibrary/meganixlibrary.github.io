---
title: "Python/Virtual environment"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Python/Virtual_environment"
license: "GFDL-1.3-or-later"
aliases: ["Virtualenv"]
categories: ["Development"]
revision: 880449
updated: "2026-07-01"
---

# Python/Virtual environment

Virtual environment tools are used to create an isolated workspace for a [Python](../Python.md) application. They have various advantages such as the ability to install modules locally, export a working environment, and execute a [Python](../Python.md) program in that environment.

## Overview

A virtual environment is a directory into which some binaries and shell scripts are installed. The binaries include *python* for executing scripts and *pip* for installing other modules within the environment. There are also shell scripts (one for [bash](../Bash.md), csh, and [fish](../Fish.md)) to activate the environment. Essentially, a virtual environment mimics a full system install of [Python](../Python.md) and all of the desired modules without interfering with any system on which the application might run.

In 2017, [Pipenv](https://pipenv.readthedocs.io/) was published which manages all the above tools - managing virtual environments of python interpreters, package dependencies, their activation and reproducible locking of versions in Pipfiles.

## Installation

[Python](../Python.md) 3.3+ comes with a module called *venv*. For applications that require an older version of Python, *virtualenv* must be used.

### Packages

[Install](../Help/Reading.md#installation-of-packages) one of these packages to use a Python virtual environment:

- Python 3.3+: [python](https://archlinux.org/packages/?name=python)
- Python 3: [python-virtualenv](https://archlinux.org/packages/?name=python-virtualenv)

For Pipenv:

- Python 3: [python-pipenv](https://archlinux.org/packages/?name=python-pipenv)

## Usage

All three tools use a similar workflow.

### Creation

Use *venv* or *virtualenv* to create the virtual environment within your project directory. Be sure to exclude the venv directory from version control--a copy of `pip freeze` will be enough to rebuild it.

#### venv

> **Note:** This method replaces the *pyvenv* script, which is removed in [python](https://archlinux.org/packages/?name=python) 3.8.

This tool is provided by [python](https://archlinux.org/packages/?name=python) (3.3+):

```
$ python -m venv envname
```

#### virtualenv

Use *virtualenv* for Python 3, available in [python-virtualenv](https://archlinux.org/packages/?name=python-virtualenv).

```
$ virtualenv envname
```

### Activation

Use one of the provided shell scripts to activate and deactivate the environment. This example assumes bash is used.

```
$ source envname/bin/activate
(envname) $
```

Once inside the virtual environment, modules can be installed with *pip* and scripts can be run as normal.

To exit the virtual environment, run the function provided by `bin/activate`:

```
(envname) $ deactivate
```

## Python versions

By default, virtual environments are created using system Python. The *bin/python* binary is just a symlink to system *python*:

```
$ ls -l envname/bin/python
lrwxrwxrwx 1 foo foo 15 Jan 29 18:48 envname/bin/python -> /usr/bin/python
```

If you want to use a different Python version inside the virtual environment, you can use the `-p`/`--python` option of *virtualenv*:

```
$ virtualenv -p 3.8 envname
$ ls -l envname/bin/python
lrwxrwxrwx 1 foo foo 18 Jan 29 18:48 envname/bin/python -> /usr/bin/python3.8
```

[pypy3](https://archlinux.org/packages/?name=pypy3) can also be used:

```
$ virtualenv -p pypy3 envname
```

## virtualenvwrapper

*virtualenvwrapper* allows more natural command line interaction with your virtual environments by exposing several useful commands to create, activate and remove virtual environments. This package is a wrapper for [python-virtualenv](https://archlinux.org/packages/?name=python-virtualenv).

### Installation

[Install](../Help/Reading.md#installation-of-packages) the [python-virtualenvwrapper](https://aur.archlinux.org/packages/python-virtualenvwrapper/) (AUR) package and add the following lines to your `~/.bashrc`:

`~/.bashrc`
```
export WORKON_HOME=~/.virtualenvs
source /usr/bin/virtualenvwrapper.sh
```

The line `source /usr/bin/virtualenvwrapper.sh` can cause some slowdown when starting a new shell. To fix this try using `source /usr/bin/virtualenvwrapper_lazy.sh`, which will load virtualenvwrapper the first time virtualenvwrapper functions are called.

Re-open your console to apply changes. The `WORKON_HOME` directory will be created automatically.

### Basic usage

See <https://virtualenvwrapper.readthedocs.io/en/latest/> for usage (and extension capability).

Create the virtual environment (all command line options except `-a`, `-i`, `-r`, and `-h` are passed directly to *virtualenv*, so you can use `-p` to select Python version):

```
$ mkvirtualenv envname
```

Activate the virtual environment:

```
$ workon envname
```

Install some package inside the virtual environment (say, [Django](../Django.md)):

```
(envname) $ pip install django
```

After you have done your things, leave the virtual environment:

```
(envname) $ deactivate
```

## Pipenv

*pipenv* allows better managed CLI interactions by providing a single program that does all the functions of the above tools.

### Installation

[Install](../Help/Reading.md#installation-of-packages) the [python-pipenv](https://archlinux.org/packages/?name=python-pipenv) package.

### Basic usage

All commands can be executed in the project folder, and pipenv will recognize the specific situation - whether a virtualenv exists in the directory, locating it, and running on the specific virtual interpreter when pipenv is executed.

More information at [\[1\]](https://pipenv.readthedocs.io/en/latest/), [\[2\]](https://realpython.com/pipenv-guide/), [\[3\]](https://docs.python-guide.org/dev/virtualenvs/#pipenv-virtual-environments).

## See also

- [Python venv](https://docs.python.org/3/library/venv.html)
- [virtualenv PyPI page](https://pypi.org/project/virtualenv/)
- [virtualenvwrapper documentation](https://virtualenvwrapper.readthedocs.io/en/latest/)
