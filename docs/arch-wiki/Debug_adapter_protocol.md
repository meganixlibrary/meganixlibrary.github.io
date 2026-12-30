---
title: "Debug adapter protocol"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Debug_adapter_protocol"
license: "GFDL-1.3-or-later"
categories: ["Programming languages"]
revision: 882311
updated: "2026-07-26"
---

# Debug adapter protocol

**Related articles**

- [Lint](Lint.md)
- [Language Server Protocol](Language_Server_Protocol.md)
- [Formatter](Formatter.md)

[Debug Adapter Protocol (DAP)](https://microsoft.github.io/debug-adapter-protocol/) defines the abstract protocol used between a development tool (e.g. IDE or editor) and a debugger.

Debuggers can be installed natively using the following packages. If your programming language is not in the list, search in the Arch [official repositories](https://wiki.archlinux.org/title/Official_repositories) or in the [AUR](https://wiki.archlinux.org/title/Arch_User_Repository).

| Language | Debuggers for [text editors](List_of_applications/Documents/text-editors.md) | Debuggers package |
|---|---|---|
| Arduino | [openocd](https://openocd.org/) | [openocd](https://archlinux.org/packages/?name=openocd) |
| Ansible | [ansibug](https://github.com/jborean93/ansibug) | [python-ansibug](https://aur.archlinux.org/packages/python-ansibug/) (AUR) |
| Bash | [bashdb](https://bashdb.sourceforge.net/) | [bashdb](https://aur.archlinux.org/packages/bashdb/) (AUR) |
| C, C++, Objective-C | [cpptools](https://github.com/Microsoft/vscode-cpptools) | [cpptools-debug-bin](https://aur.archlinux.org/packages/cpptools-debug-bin/) (AUR) |
| C# | [C#](https://github.com/Azure/bicep) | [omnisharp-roslyn](https://aur.archlinux.org/packages/omnisharp-roslyn/) (AUR) |
| Crystal | [crystal](https://crystal-lang.org/) | [crystal](https://archlinux.org/packages/?name=crystal) |
| Dart | [dartls](https://github.com/dart-lang/sdk/tree/main/pkg/analysis_server/tool/lsp_spec) | [dart](https://archlinux.org/packages/?name=dart) |
| Dockerfile, Dockercompose | [buildg](https://github.com/ktock/buildg) | [buildg](https://aur.archlinux.org/packages/buildg/) (AUR) |
| Elixir | [elixirls](https://elixir-lsp.github.io/elixir-ls/) | [elixir-ls](https://aur.archlinux.org/packages/elixir-ls/) (AUR) |
| Elm | [elmls](https://github.com/elm-tooling/elm-language-server) | [elm-language-server](https://aur.archlinux.org/packages/elm-language-server/) (AUR) |
| Flow | [flow](https://flow.org/) | [flow](https://aur.archlinux.org/packages/flow/) (AUR) |
| Fortran | [gdb](https://www.sourceware.org/gdb/) | [gdb](https://archlinux.org/packages/?name=gdb) |
| GDScript | [gdscript](https://godotengine.org/) | [godot](https://archlinux.org/packages/?name=godot) |
| GOlang | [delve](https://github.com/go-delve/delve) | [delve](https://archlinux.org/packages/?name=delve) |
| Haskell | [ghc](https://well-typed.github.io/haskell-debugger/) | [ghc](https://archlinux.org/packages/?name=ghc) |
| JavaScript | [vscode-js-debug](https://github.com/microsoft/vscode-js-debug) | [vscode-js-debug](https://aur.archlinux.org/packages/vscode-js-debug/) (AUR) |
| Java | [java-debug](https://github.com/microsoft/java-debug) | [java-debug](https://aur.archlinux.org/packages/java-debug/) (AUR) |
| Kotlin | [kotlin-debug-adapter-bin](https://github.com/fwcd/kotlin-debug-adapter) | [kotlin-debug-adapter-bin](https://aur.archlinux.org/packages/kotlin-debug-adapter-bin/) (AUR) |
| Lua | [lua-std-debug](https://github.com/lua-stdlib/_debug) | [lua-std-debug](https://archlinux.org/packages/?name=lua-std-debug) |
| OCaml, Reason | [earlybird](https://github.com/hackwaly/ocamlearlybird) |  |
| OmniSharp | [omnisharp](https://github.com/OmniSharp/omnisharp-roslyn) | [omnisharp-roslyn](https://aur.archlinux.org/packages/omnisharp-roslyn/) (AUR) |
| Perl | [perlls](https://metacpan.org/dist/Perl-LanguageServer) | [perl-perl-languageserver](https://aur.archlinux.org/packages/perl-perl-languageserver/) (AUR) |
| PHP | [phpdbg](https://www.php.net/) | [php-phpdbg](https://archlinux.org/packages/?name=php-phpdbg) |
| PowerShell | [powershell_es](https://github.com/PowerShell/PowerShellEditorServices) | [powershell-editor-services-bin](https://aur.archlinux.org/packages/powershell-editor-services-bin/) (AUR) |
| Python | [pylsp](https://github.com/python-lsp/python-lsp-server), [debugpy](https://github.com/microsoft/debugpy/) | [python-debugpy](https://archlinux.org/packages/?name=python-debugpy) |
| R | [r-vscdebugger](https://github.com/ManuelHentschel/VSCode-R-Debugger) | [r-vscdebugger](https://aur.archlinux.org/packages/r-vscdebugger/) (AUR) |
| Rome | [biome](https://biomejs.dev/) | [biome](https://archlinux.org/packages/?name=biome) |
| Rust | [bugstalker](https://github.com/godzie44/BugStalker) | [bugstalker](https://archlinux.org/packages/?name=bugstalker) |
| Ruby | [ruby-byebug](https://github.com/deivid-rodriguez/byebug) | [ruby-byebug](https://archlinux.org/packages/?name=ruby-byebug) |
| Scala | [scala-debug-adapter](https://github.com/scalacenter/scala-debug-adapter) |  |
| SQL | [pldebugger](https://github.com/EnterpriseDB/pldebugger) | [pldebugger-git](https://aur.archlinux.org/packages/pldebugger-git/) (AUR) |
| (La)TeX | [texlab](https://github.com/latex-lsp/texlab/) | [texlab](https://archlinux.org/packages/?name=texlab) |
| TypeScript | [vscode-js-debug](https://github.com/microsoft/vscode-js-debug) | [vscode-js-debug](https://aur.archlinux.org/packages/vscode-js-debug/) (AUR) |
| zig | [lldb](https://lldb.llvm.org/) | [lldb](https://archlinux.org/packages/?name=lldb) |

## See also

- [Comprehensive list of Debuggers](https://microsoft.github.io/debug-adapter-protocol/)
- [nvim-dap](https://codeberg.org/mfussenegger/nvim-dap/wiki/Debug-Adapter-installation) Comprehensive list of DAP configs for neovim
