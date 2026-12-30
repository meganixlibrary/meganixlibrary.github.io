---
title: "Formatter"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Formatter"
license: "GFDL-1.3-or-later"
categories: ["Programming languages"]
revision: 880838
updated: "2026-07-05"
---

# Formatter

**Related articles**

- [Language Server Protocol](Language_Server_Protocol.md)
- [Lint](Lint.md)
- [Debug adapter protocol](Debug_adapter_protocol.md)

A formatter is a program that automatically indents program source code according to some rules, either predefined or declared in a configuration file.

A formatter for your programming language can be installed natively using the following packages.

> **Tip:** If your language is not in the list, search in the Arch [official repositories](https://wiki.archlinux.org/title/Official_repositories) or in the [AUR](https://wiki.archlinux.org/title/Arch_User_Repository). Some programming languages have their own package registry and you may have better luck finding formatter for that language there if it is not packaged in the Arch official repositories or AUR. Lastly, you can try package mangers focusing on development tools like [Nix](Nix.md) or [mise](https://archlinux.org/packages/?name=mise).

> **Note:**
> - If you want to integrate a formatter into your text editor (e.g. add format-on-save functionality), refer to [Language Server Protocol](Language_Server_Protocol.md) page. Some Language Servers provide formatting functionality built in, while others require external formatting provider. In such case, look for it in this list.
> - Some programming languages provide a formatter out of the box, so you only need to install the package for their official compiler/interpreter or build system. If this is the case, it will be listed here as "Formatter package".

| Language | Formatter | Formatter package |
|---|---|---|
| Ada/SPARK |  |  |
| Angular | [prettier](https://prettier.io/), [oxfmt](https://oxc.rs/#feature-formatter) | [prettier](https://archlinux.org/packages/?name=prettier), [oxfmt](https://aur.archlinux.org/packages/oxfmt/) (AUR) |
| Ansible | [ansible-lint --fix](https://docs.ansible.com/projects/lint/autofix/) | [ansible-lint](https://archlinux.org/packages/?name=ansible-lint) |
| Arduino | [clang-format](https://clang.llvm.org/docs/ClangFormat.html) | [clang](https://archlinux.org/packages/?name=clang) |
| Assembly |  |  |
| Astrojs | [biome](https://biomejs.dev/) | [biome](https://archlinux.org/packages/?name=biome) |
| Autotools |  |  |
| AWK |  |  |
| Bash | [shfmt](https://github.com/mvdan/sh?tab=readme-ov-file#shfmt), [beautysh](https://github.com/lovesegfault/beautysh) | [shfmt](https://archlinux.org/packages/?name=shfmt), [beautysh](https://aur.archlinux.org/packages/beautysh/) (AUR) |
| Bazel | [buildifier](https://github.com/bazelbuild/buildtools/blob/main/buildifier/README.md) | [buildifier](https://aur.archlinux.org/packages/buildifier/) (AUR) |
| Bicep | [bicep format](https://github.com/Azure/bicep) | [bicep](https://aur.archlinux.org/packages/bicep/) (AUR) |
| C# | [csharpier](https://csharpier.com/) | [csharpier](https://aur.archlinux.org/packages/csharpier/) (AUR) |
| C3 |  |  |
| C, C++, Objective-C | [clang-format](https://clang.llvm.org/docs/ClangFormat.html) | [clang](https://archlinux.org/packages/?name=clang) |
| Cabal | [cabal-fmt](https://github.com/phadej/cabal-fmt) | [cabal-fmt](https://archlinux.org/packages/?name=cabal-fmt) |
| Clojure | [cljfmt](https://github.com/weavejester/cljfmt), [joker](https://github.com/candid82/joker), [cljstyle](https://github.com/greglook/cljstyle), [zprint](https://github.com/kkinnear/zprint) | [cljfmt-bin](https://aur.archlinux.org/packages/cljfmt-bin/) (AUR), [joker-bin](https://aur.archlinux.org/packages/joker-bin/) (AUR), [cljstyle-bin](https://aur.archlinux.org/packages/cljstyle-bin/) (AUR), [zprint-bin](https://aur.archlinux.org/packages/zprint-bin/) (AUR) |
| CMake | [cmake_format](https://github.com/cheshirekow/cmake_format), [gersemi](https://github.com/BlankSpruce/gersemi/) | [cmake-format](https://aur.archlinux.org/packages/cmake-format/) (AUR), [python-gersemi](https://archlinux.org/packages/?name=python-gersemi) |
| Crystal | [crystal tool format](https://crystal-lang.org/reference/1.19/man/crystal/index.html#crystal-tool-format) | [crystal](https://archlinux.org/packages/?name=crystal) |
| CSS, LESS, SASS | [prettier](https://prettier.io/), [biome](https://biomejs.dev/), [oxfmt](https://oxc.rs/#feature-formatter) | [prettier](https://archlinux.org/packages/?name=prettier), [biome](https://archlinux.org/packages/?name=biome), [oxfmt](https://aur.archlinux.org/packages/oxfmt/) (AUR) |
| D | [dfmt](https://github.com/dlang-community/dfmt) | [dfmt](https://archlinux.org/packages/?name=dfmt) |
| Dart | [dart format](https://dart.dev/tools/dart-format) | [dart](https://archlinux.org/packages/?name=dart) |
| Dhall | [dhall format](https://dhall-lang.org/) | [dhall](https://archlinux.org/packages/?name=dhall) |
| Dockerfile, Dockercompose | [dockerfmt](https://github.com/reteps/dockerfmt) | [dockerfmt](https://aur.archlinux.org/packages/dockerfmt/) (AUR) |
| DOT |  |  |
| Elixir | [mix format](https://hexdocs.pm/mix/main/Mix.Tasks.Format.html) | [elixir](https://archlinux.org/packages/?name=elixir) |
| Elm | [elm-format](https://github.com/avh4/elm-format) | [elm-format-bin](https://aur.archlinux.org/packages/elm-format-bin/) (AUR) |
| Erlang | [erlfmt](https://github.com/WhatsApp/erlfmt) | [erlfmt-git](https://aur.archlinux.org/packages/erlfmt-git/) (AUR) |
| F# | [fantomas](https://fsprojects.github.io/fantomas/) | [fantomas-bin](https://aur.archlinux.org/packages/fantomas-bin/) (AUR) |
| Fennel | [fnlfmt](https://git.sr.ht/~technomancy/fnlfmt) | [fnlfmt](https://archlinux.org/packages/?name=fnlfmt) |
| Fish | [fish_indent](https://fishshell.com/docs/current/cmds/fish_indent.html) | [fish](https://archlinux.org/packages/?name=fish) |
| Flow | [prettier](https://prettier.io/) | [prettier](https://archlinux.org/packages/?name=prettier) |
| Fortran | [fprettify](https://github.com/fortran-lang/fprettify) | [fprettify](https://aur.archlinux.org/packages/fprettify/) (AUR) |
| GDScript | [gdscript-formatter](https://github.com/GDQuest/GDScript-formatter), [gdtoolkit](https://github.com/Scony/godot-gdscript-toolkit) | [gdscript-formatter-bin](https://aur.archlinux.org/packages/gdscript-formatter-bin/) (AUR), [python-gdtoolkit](https://aur.archlinux.org/packages/python-gdtoolkit/) (AUR) |
| General purpose | [prettier](https://prettier.io/), [uncrustify](https://uncrustify.sourceforge.net/), [astyle](https://astyle.sourceforge.net/), [clang-format](https://clang.llvm.org/docs/ClangFormat.html) | [prettier](https://archlinux.org/packages/?name=prettier), [uncrustify](https://archlinux.org/packages/?name=uncrustify), [astyle](https://archlinux.org/packages/?name=astyle), [clang](https://archlinux.org/packages/?name=clang) |
| Gleam | [gleam format](https://github.com/gleam-lang/gleam) | [gleam](https://archlinux.org/packages/?name=gleam) |
| GOlang | [go fmt](https://go.dev/blog/gofmt), [gofumpt](https://github.com/mvdan/gofumpt) | [go](https://archlinux.org/packages/?name=go), [gofumpt](https://archlinux.org/packages/?name=gofumpt) |
| GraphQL | [prettier](https://prettier.io/), [biome](https://biomejs.dev/), [oxfmt](https://oxc.rs/#feature-formatter) | [prettier](https://archlinux.org/packages/?name=prettier), [biome](https://archlinux.org/packages/?name=biome), [oxfmt](https://aur.archlinux.org/packages/oxfmt/) (AUR) |
| Groovy | [npm-groovy-lint --format](https://github.com/nvuillam/npm-groovy-lint) |  |
| Haskell | [ormolu](https://github.com/tweag/ormolu), [fourmolu](https://fourmolu.github.io/), [stylish-haskell](https://github.com/haskell/stylish-haskell), [hindent](https://github.com/mihaimaruseac/hindent) | [haskell-ormolu](https://archlinux.org/packages/?name=haskell-ormolu), [haskell-fourmolu](https://archlinux.org/packages/?name=haskell-fourmolu), [stylish-haskell](https://archlinux.org/packages/?name=stylish-haskell), [hindent](https://archlinux.org/packages/?name=hindent) |
| Haxe | [haxe-formatter](https://github.com/HaxeCheckstyle/haxe-formatter) |  |
| HTML | [prettier](https://prettier.io/), [biome](https://biomejs.dev/), [oxfmt](https://oxc.rs/#feature-formatter) | [prettier](https://archlinux.org/packages/?name=prettier), [biome](https://archlinux.org/packages/?name=biome), [oxfmt](https://aur.archlinux.org/packages/oxfmt/) (AUR) |
| Hyprlang |  |  |
| Janet | [spork](https://github.com/janet-lang/spork) | [janet-spork-git](https://aur.archlinux.org/packages/janet-spork-git/) (AUR) |
| Java | [google-java-format](https://github.com/google/google-java-format), [clang-format](https://clang.llvm.org/docs/ClangFormat.html) | [google-java-format](https://aur.archlinux.org/packages/google-java-format/) (AUR), [clang](https://archlinux.org/packages/?name=clang) |
| JavaScript | [prettier](https://prettier.io/), [biome](https://biomejs.dev/), [oxfmt](https://oxc.rs/#feature-formatter), [deno fmt](https://docs.deno.com/runtime/reference/cli/fmt/) | [prettier](https://archlinux.org/packages/?name=prettier), [biome](https://archlinux.org/packages/?name=biome), [oxfmt](https://aur.archlinux.org/packages/oxfmt/) (AUR), [deno](https://archlinux.org/packages/?name=deno) |
| JSON | [prettier](https://prettier.io/), [biome](https://biomejs.dev/), [jqlang](https://jqlang.org/), [oxfmt](https://oxc.rs/#feature-formatter), [deno fmt](https://docs.deno.com/runtime/reference/cli/fmt/) | [prettier](https://archlinux.org/packages/?name=prettier), [biome](https://archlinux.org/packages/?name=biome), [jq](https://archlinux.org/packages/?name=jq), [oxfmt](https://aur.archlinux.org/packages/oxfmt/) (AUR), [deno](https://archlinux.org/packages/?name=deno) |
| Julia | [JuliaFormatter](https://github.com/domluna/JuliaFormatter.jl) |  |
| Just | [just --fmt](https://just.systems/man/en/formatting-and-dumping-justfiles.html#formatting-and-dumping-justfiles) | [just](https://archlinux.org/packages/?name=just) |
| KDL | [kdlfmt](https://github.com/hougesen/kdlfmt) | [kdlfmt](https://archlinux.org/packages/?name=kdlfmt) |
| Kotlin | [ktlint](https://github.com/pinterest/ktlint), [ktfmt](https://github.com/facebook/ktfmt) | [ktlint](https://archlinux.org/packages/?name=ktlint), [ktfmt](https://aur.archlinux.org/packages/ktfmt/) (AUR) |
| Kubernetes |  |  |
| Lean |  |  |
| Lua | [stylua](https://github.com/JohnnyMorganz/StyLua), [LuaFormatter](https://github.com/Koihik/LuaFormatter) | [stylua](https://archlinux.org/packages/?name=stylua), [lua-format](https://aur.archlinux.org/packages/lua-format/) (AUR) |
| Makefile | [mbake](https://github.com/EbodShojaei/bake) | [mbake](https://aur.archlinux.org/packages/mbake/) (AUR) |
| Markdown | [prettier](https://prettier.io/), [mdformat](https://mdformat.readthedocs.io/en/stable/), [oxfmt](https://oxc.rs/#feature-formatter), [deno fmt](https://docs.deno.com/runtime/reference/cli/fmt/) | [prettier](https://archlinux.org/packages/?name=prettier), [mdformat](https://archlinux.org/packages/?name=mdformat), [oxfmt](https://aur.archlinux.org/packages/oxfmt/) (AUR), [deno](https://archlinux.org/packages/?name=deno) |
| Meson | [meson format](https://mesonbuild.com/Commands.html#format) | [meson](https://archlinux.org/packages/?name=meson) |
| Mojo | [mojo format](https://docs.modular.com/mojo/cli/format/) | [mojo-git](https://aur.archlinux.org/packages/mojo-git/) (AUR) |
| Nginx | [nginx-config-formatter](https://github.com/slomkowski/nginx-config-formatter), [nginxbeautifier](https://github.com/vasilevich/nginxbeautifier) | [nginx-config-formatter](https://aur.archlinux.org/packages/nginx-config-formatter/) (AUR), [nginxbeautifier](https://aur.archlinux.org/packages/nginxbeautifier/) (AUR) |
| Nickel |  |  |
| Nim | [nimpretty](https://github.com/nim-lang/nim), [nph](https://github.com/arnetheduck/nph) | [nim](https://archlinux.org/packages/?name=nim), [nph-bin](https://aur.archlinux.org/packages/nph-bin/) (AUR) |
| nix | [nixfmt](https://github.com/NixOS/nixfmt) | [nixfmt](https://aur.archlinux.org/packages/nixfmt/) (AUR) |
| Nushell | [numft](https://github.com/nushell/nufmt) |  |
| OCaml, Reason | [dune fmt](https://dune.readthedocs.io/en/latest/reference/aliases/fmt.html) | [dune](https://archlinux.org/packages/?name=dune) |
| Odin | [odinfmt](https://github.com/DanielGavin/ols) | [odinfmt](https://archlinux.org/packages/?name=odinfmt) |
| OmniSharp |  |  |
| Perl | [perltidy](https://metacpan.org/pod/perltidy) | [perl-tidy](https://archlinux.org/packages/?name=perl-tidy) |
| PHP | [php-cs-fixer](https://cs.symfony.com/), [mago](https://github.com/carthage-software/mago), [pretty-php](https://github.com/lkrms/pretty-php) | [php-cs-fixer](https://aur.archlinux.org/packages/php-cs-fixer/) (AUR), [mago](https://aur.archlinux.org/packages/mago/) (AUR), [pretty-php](https://aur.archlinux.org/packages/pretty-php/) (AUR) |
| Pkl | [pkl format](https://pkl-lang.org/main/current/pkl-cli/index.html#command-format) | [pkl](https://aur.archlinux.org/packages/pkl/) (AUR) |
| Pony |  |  |
| PowerShell | [PSScriptAnalyzer](https://github.com/PowerShell/PSScriptAnalyzer/blob/main/docs/Cmdlets/Invoke-Formatter.md) |  |
| PureScript | [purescript-tidy](https://github.com/natefaubion/purescript-tidy) |  |
| Python | [black](https://github.com/psf/black), [ruff](https://docs.astral.sh/ruff/) | [python-black](https://archlinux.org/packages/?name=python-black), [ruff](https://archlinux.org/packages/?name=ruff) |
| QML | [qmlformat](https://doc.qt.io/qt-6//qtqml-tooling-qmlformat.html) | [qt5-declarative](https://archlinux.org/packages/?name=qt5-declarative) |
| R | [air](https://github.com/posit-dev/air), [styler](https://github.com/r-lib/styler), [formatR](https://github.com/yihui/formatR) | [r-air-bin](https://aur.archlinux.org/packages/r-air-bin/) (AUR), [r-styler](https://aur.archlinux.org/packages/r-styler/) (AUR), [r-formatr](https://aur.archlinux.org/packages/r-formatr/) (AUR) |
| Racket | [raco fmt](https://github.com/sorawee/fmt) |  |
| ReScript | [rescript format](https://github.com/rescript-lang/rescript) |  |
| Roc | [roc fmt](https://github.com/roc-lang/roc/blob/main/src/fmt/README.md) | [roc-nightly-bin](https://aur.archlinux.org/packages/roc-nightly-bin/) (AUR) |
| RST |  |  |
| Ruby | [rubocop](https://rubocop.org/) | [rubocop](https://archlinux.org/packages/?name=rubocop) |
| Rust | [rustfmt](https://github.com/rust-lang/rustfmt) | [rust](https://archlinux.org/packages/?name=rust) |
| Scala | [scalafmt](https://scalameta.org/scalafmt/) | [scalafmt](https://aur.archlinux.org/packages/scalafmt/) (AUR) |
| Solidity |  |  |
| SQL | [sqlfluff](https://www.sqlfluff.com/), [sqlparse](https://github.com/andialbrecht/sqlparse), [sqruff](https://github.com/quarylabs/sqruff), [sqlfmt](https://sqlfmt.com/), [sql-formatter](https://github.com/sql-formatter-org/sql-formatter) | [sqlfluff](https://archlinux.org/packages/?name=sqlfluff), [python-sqlparse](https://archlinux.org/packages/?name=python-sqlparse), [sqruff-bin](https://aur.archlinux.org/packages/sqruff-bin/) (AUR), [sqlfmt-bin](https://aur.archlinux.org/packages/sqlfmt-bin/) (AUR), [sql-formatter](https://aur.archlinux.org/packages/sql-formatter/) (AUR) |
| Standard ML | [smlfmt](https://github.com/shwestrick/smlfmt) | [smlfmt](https://aur.archlinux.org/packages/smlfmt/) (AUR) |
| Svelte | [biome](https://biomejs.dev/) | [biome](https://archlinux.org/packages/?name=biome) |
| Swift | [swift-format](https://github.com/swiftlang/swift-format) | [swift-format](https://aur.archlinux.org/packages/swift-format/) (AUR) |
| Systemd |  |  |
| SystemVerilog | [verible](https://github.com/chipsalliance/verible) | [verible](https://aur.archlinux.org/packages/verible/) (AUR) |
| Tcl |  |  |
| Terraform | [terraform fmt](https://developer.hashicorp.com/terraform/cli/commands/fmt) | [terraform](https://archlinux.org/packages/?name=terraform) |
| (La)TeX | [tex-fmt](https://github.com/WGUNDERWOOD/tex-fmt), [latexindent](https://github.com/cmhughes/latexindent.pl) | [tex-fmt](https://aur.archlinux.org/packages/tex-fmt/) (AUR), [texlive-binextra](https://archlinux.org/packages/?name=texlive-binextra) |
| TOML | [taplo](https://github.com/tamasfe/taplo), [tombi](https://github.com/tombi-toml/tombi), [oxfmt](https://oxc.rs/#feature-formatter) | [taplo-cli](https://archlinux.org/packages/?name=taplo-cli), [tombi](https://archlinux.org/packages/?name=tombi), [oxfmt](https://aur.archlinux.org/packages/oxfmt/) (AUR) |
| TypeScript | [prettier](https://prettier.io/), [biome](https://biomejs.dev/), [oxfmt](https://oxc.rs/#feature-formatter), [deno fmt](https://docs.deno.com/runtime/reference/cli/fmt/) | [prettier](https://archlinux.org/packages/?name=prettier), [biome](https://archlinux.org/packages/?name=biome), [oxfmt](https://aur.archlinux.org/packages/oxfmt/) (AUR), [deno](https://archlinux.org/packages/?name=deno) |
| Typst | [typstyle](https://github.com/typstyle-rs/typstyle) | [typstyle](https://archlinux.org/packages/?name=typstyle) |
| V | [v fmt](https://docs.vlang.io/tools.html#v-fmt) | [vlang](https://aur.archlinux.org/packages/vlang/) (AUR) |
| Vala |  |  |
| Vimscript |  |  |
| Vue | [prettier](https://prettier.io/), [biome](https://biomejs.dev/), [oxfmt](https://oxc.rs/#feature-formatter) | [prettier](https://archlinux.org/packages/?name=prettier), [biome](https://archlinux.org/packages/?name=biome), [oxfmt](https://aur.archlinux.org/packages/oxfmt/) (AUR) |
| WebAssembly |  |  |
| XML | [tidy](https://www.html-tidy.org/), [xmlformatter](https://github.com/pamoller/xmlformatter) | [tidy](https://archlinux.org/packages/?name=tidy), [python-xmlformatter](https://aur.archlinux.org/packages/python-xmlformatter/) (AUR) |
| YAML | [yamlfmt](https://github.com/google/yamlfmt), [prettier](https://prettier.io/), [yamlfix](https://github.com/lyz-code/yamlfix), [oxfmt](https://oxc.rs/#feature-formatter) | [yamlfmt](https://archlinux.org/packages/?name=yamlfmt), [prettier](https://archlinux.org/packages/?name=prettier), [yamlfix](https://aur.archlinux.org/packages/yamlfix/) (AUR), [oxfmt](https://aur.archlinux.org/packages/oxfmt/) (AUR) |
| Zig | [zig fmt](https://codeberg.org/ziglang/zig) | [zig](https://archlinux.org/packages/?name=zig) |
| Zsh | [shfmt](https://github.com/mvdan/sh?tab=readme-ov-file#shfmt) | [shfmt](https://archlinux.org/packages/?name=shfmt) |
