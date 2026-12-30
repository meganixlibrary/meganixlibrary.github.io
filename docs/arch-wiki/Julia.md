---
title: "Julia"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Julia"
license: "GFDL-1.3-or-later"
categories: ["Programming languages"]
revision: 871992
updated: "2026-04-24"
---

# Julia

**Related articles**

- [List of programming languages](List_of_programming_languages.md)

[Julia](https://julialang.org/) is a high-level, high-performance dynamic programming language for numerical computing. It provides a sophisticated compiler, distributed parallel execution, numerical accuracy, and an extensive mathematical function library.

> **Tip:** <https://julialang.org/> has an open-source [documentation](https://docs.julialang.org/), non-Arch-specific information should be contributed there.

## Installation

You can [install](Help/Reading.md#installation-of-packages) one of three packages:

- The [julia](https://archlinux.org/packages/?name=julia) package.
  > **Note:** This package is compiled against system libraries and is therefore **unsupported** by the upstream. While it may be suitable for basic usage, it is incompatible with external packages (or their dependents) which rely on Julia's bundled versions of its dependencies (e.g. [Sundials.jl](https://github.com/SciML/Sundials.jl/issues/358)). Bugs reported to Julia's maintainers against this binary [will be closed](https://github.com/JuliaLinearAlgebra/MKL.jl/issues/105#issuecomment-1025985667).

- [julia-bin](https://aur.archlinux.org/packages/julia-bin/) (AUR) provides official builds compiled against [patched LLVM libs](https://github.com/maleadt/LLVM.jl/issues/253).
- [juliaup](https://aur.archlinux.org/packages/juliaup/) (AUR) provides a binary manager, similar to *rustup*, that allows to use different versions of Julia.

## Troubleshooting

If you get the following error while using `pyplots()` with [julia-bin](https://aur.archlinux.org/packages/julia-bin/) (AUR),

```
WARNING: You are using Matplotlib 0.0.0, which is no longer officialy supported by the Plots community. To ensure smooth Plots.jl integration update your Matplotlib library to a version >= 2.0.0
```

first install [python-matplotlib](https://archlinux.org/packages/?name=python-matplotlib) and [tk](https://archlinux.org/packages/?name=tk). Then, install [VersionParsing.jl](https://github.com/JuliaInterop/VersionParsing.jl) with `] add VersionParsing` within the Julia prompt[\[1\]](https://github.com/JuliaPlots/Plots.jl/issues/1432), and restart Julia.

## Integration with editors

### Vim

#### Syntax highlighting and more

[julia-vim](https://github.com/JuliaEditorSupport/julia-vim)

#### Linting

The [julialint](https://github.com/zyedidia/julialint.vim) plugin combined with the [Lint.jl](https://github.com/tonyhffong/Lint.jl) package can provide linting.

#### REPL vim bindings

The [VimBindings.jl](https://github.com/caleb-allen/VimBindings.jl) package provides [vim](Vim.md) emulation within the Julia REPL.

### Emacs

#### Syntax highlighting

[julia-emacs](https://github.com/JuliaEditorSupport/julia-emacs).

#### Linting

[lsp-julia](https://github.com/non-Jedi/lsp-julia): provides linting using the LSP protocol.

#### REPL integration

[julia-repl](https://github.com/tpapp/julia-repl): for interacting with a Julia REPL running inside [Emacs](Emacs.md).
