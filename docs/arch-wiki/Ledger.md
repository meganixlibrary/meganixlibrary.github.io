---
title: "Ledger"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Ledger"
license: "GFDL-1.3-or-later"
categories: ["Office"]
revision: 806586
updated: "2024-04-21"
---

# Ledger

[Ledger](https://ledger-cli.org/) is a powerful, double-entry accounting system that is accessed from the UNIX command-line. Ledger, begun in 2003, is written by John Wiegley and released under the BSD license.

## Installation

There are several ports of ledger to various languages. [Install](Help/Reading.md#installation-of-packages) one of:

- [ledger](https://archlinux.org/packages/?name=ledger): the original implementation,
- [hledger](https://archlinux.org/packages/?name=hledger): a port to haskell, which is also popular.

## Usage

The [online documentation](https://www.ledger-cli.org/3.0/doc/ledger3.html) contains [a tutorial](https://www.ledger-cli.org/3.0/doc/ledger3.html#Ledger-Tutorial) to help new users get started.

> **Tip:** To avoid having to type `--file /path/to/finances.ledger` every time you invoke ledger, consider setting `LEDGER_FILE` as one of your [environment variables](Environment_variables.md) or add `--file /path/to/finances.ledger` to your `.ledgerrc`.

Emacs users may be interested in using ledger-mode. ledger-mode is available on MELPA and comes with info, accessible via `C-h i m Ledger mode RET`.

## Tips and tricks

### Assign commodity during ledger convert

By default, ledger does not assign a commodity when it converts from csv files to ledger format. To have it assign a currency when one is missing, you can make a currency the default commodity of a ledger file by adding something like this to the file:

```
commodity $
  note US Dollar
  default
  nomarket
  format $1,000.00
```
