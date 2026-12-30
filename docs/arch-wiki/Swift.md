---
title: "Swift"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Swift"
license: "GFDL-1.3-or-later"
categories: ["Programming languages"]
revision: 868555
updated: "2026-03-09"
---

# Swift

**Related articles**

- [List of programming languages](List_of_programming_languages.md)

According to [Wikipedia](https://en.wikipedia.org/wiki/Swift_%28programming_language%29):

Swift is a general-purpose, multi-paradigm, compiled programming language developed by Apple Inc. and the open-source community. First released in 2014, Swift was developed as a replacement for Apple's earlier programming language Objective-C, as Objective-C had been largely unchanged since the early 1980s and lacked modern language features.

Running Swift-language builds and doing Swift development is possible on Linux.

## Installation

[Install](Help/Reading.md#installation-of-packages) [swift-bin](https://aur.archlinux.org/packages/swift-bin/) (AUR) for the released version, which is a repackaged Fedora binary, or [swift-language](https://aur.archlinux.org/packages/swift-language/) (AUR) for a native build from source.

For code completion the sourcekit language server protocol, [sourcekit-lsp](https://github.com/apple/sourcekit-lsp) is available, e.g. as plugin to visual studio code, [code](https://archlinux.org/packages/?name=code). See below.

### Editing and code completion

[Install](Help/Reading.md#installation-of-packages) [code](https://archlinux.org/packages/?name=code), [nodejs](https://archlinux.org/packages/?name=nodejs) and make sure that a Swift toolchain providing sourcekit-lsp (e.g. [swift-language](https://aur.archlinux.org/packages/swift-language/) (AUR) or [swift-bin](https://aur.archlinux.org/packages/swift-bin/) (AUR)) is installed.

```
$ git clone git@github.com:swift-server/vscode-swift.git
$ cd vscode-swift
$ npm install
$ npm run dev-package
$ code --install-extension swift-lang-*-dev.vsix
```

## Hello world

The Swift package manager allows to create example programs.

```
$ swift package init --type executable
$ swift run
```

For a library:

```
$ swift package init
$ swift build
```

## Read eval print loop, REPL

For details on the swift REPL, see [here](https://swift.org/getting-started/#using-the-repl).

`$ swift repl`
```
Welcome to Swift version 5.3 (swift-5.3-RELEASE).
Type :help for assistance.
  1> 1+1
$R0: Int = 2
  2>
```
