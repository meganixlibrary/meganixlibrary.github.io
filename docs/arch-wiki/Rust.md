---
title: "Rust"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Rust"
license: "GFDL-1.3-or-later"
categories: ["Programming languages"]
revision: 872370
updated: "2026-04-28"
---

# Rust

**Related articles**

- [List of programming languages](List_of_programming_languages.md)
- [Rust package guidelines](https://wiki.archlinux.org/title/Rust_package_guidelines)

From [Wikipedia](https://en.wikipedia.org/wiki/Rust_%28programming_language%29):

[Rust](https://rust-lang.org) is a multi-paradigm, general-purpose programming language that emphasizes performance, type safety, and concurrency. It enforces memory safety—meaning that all references point to valid memory—without a garbage collector. To simultaneously enforce memory safety and prevent data races, its "borrow checker" tracks the object lifetime of all references in a program during compilation. Rust was influenced by ideas from functional programming, including immutability, higher-order functions, and algebraic data types. It is popular for systems programming.

## Core language

### Rust Core Library

The [Rust Core Library](https://doc.rust-lang.org/core/) is the dependency-free foundation of the Rust Standard Library. It interfaces directly with LLVM primitives, which allows Rust to be platform and hardware-agnostic. It is this integration with LLVM that allows Rust to obtain greater performance than equivalent C applications compiled with Clang, making Rust software designed with libcore lower level than C. It contains only basic platform-independent types such as `Option`, `Result`, and `Iterator`. Developers looking to target software for embedded platforms may forego the standard library with `#![no_std]` to exclusively use the no-batteries-included core library for smaller binary sizes and improved performance. However, using `#![no_std]` limits the amount of software support that you can get from the larger Rust community as a majority of libraries require the standard library.

### Rust Standard Library

The [Rust Standard Library](https://doc.rust-lang.org/std/index.html) provides the convenient high level abstractions by which a majority of portable Rust software is created with. It includes the `Vec` and `String` types; a vast amount of methods for language primitives; a large number of standard macros; I/O and multithreading support; heap allocations with `Box`; and many more high level features not available in the core library.

### Release cycle

Rust follows a regular six-week release cycle, similar to the release cycle of Firefox. With each new release, the core and standard libraries are improved to support more platforms, improve performance, and stabilize new features for use with stable Rust.

## Installation

The two main ways to install Rust are:

- The Native installation, recommended if you only use Rust for building or installing software made with Rust
- The *rustup* installation, recommended if you intend to program anything in Rust

### Native installation

To install the latest stable version of Rust from the official Arch Linux software repository, [install](Help/Reading.md#installation-of-packages) the [rust](https://archlinux.org/packages/?name=rust) package. This will install the `rustc` compiler and [Cargo](Rust.md#cargo).

### rustup

The official and recommended method of installing Rust for the purpose of developing software is to use the [rustup toolchain manager](https://www.rustup.rs/), written in Rust.

The benefit of using the *rustup* toolchain manager instead of the standalone prepackaged Rust in the software repository is the ability to install multiple toolchains (stable, beta, nightly) for multiple targets (windows, mac, android) and architectures (x86, x86_64, arm). It should be noted that installing *rustup* does not automatically install a Rust toolchain with it, nor does updating *rustup* through any method automatically provide the latest toolchain release of Rust. See [#Usage](Rust.md#usage) or [rustup toolchain documentation](https://rust-lang.github.io/rustup/concepts/toolchains.html) for more on toolchains.

There are two choices for a *rustup* installation, one is supported by Arch Linux via *pacman*, while the other is officially supported by Rust via their installation script.

#### Arch Linux package

[rustup](https://archlinux.org/packages/?name=rustup) is available on the Arch Linux software repository. Note that `rustup self update` will **not** work when installed this way, the package needs to be updated by *pacman*. However, this change does not extend to other *rustup* functionality, such as `rustup update` for updating Rust toolchains.

This package has the advantage that the various Rust executables live in `/usr/bin`, instead of `~/.cargo/bin`, removing the need to add another directory to your `PATH`.

> **Note:** The [rustup](https://archlinux.org/packages/?name=rustup) package does **not** install a toolchain by default. It provides instead symlinks between `/usr/bin/rustup` to the common binaries such as `/usr/bin/rustc` and `/usr/bin/cargo`. As stated above, the user still needs to install a toolchain manually for these Rust commands to do anything.

In order to install the toolchain, you need to tell *rustup* which version to use, between `stable` and `nightly`:

```
$ rustup default stable
```

#### Building Rust against a new version of LLVM

Since Rust builds using a bootstrap strategy, a functional Rust package is required. In the case of building a version of [llvm](https://archlinux.org/packages/?name=llvm) which is **newer** than the version in the official repos, users will encounter the need to have a shared object from a previous version of [llvm-libs](https://archlinux.org/packages/?name=llvm-libs) (one which was used to build the repo version of Rust) in order to build against the newer version of LLVM.

Example: the official repos offer llvm-18.1.8 and the goal is to build llvm-19.1.6.

The bootstrap step requires `/usr/lib/libLLVM.so.18.1` from llvm-libs-18.1.8. This file can be manually placed in the build root or placed by a package such as [llvm18-libs](https://archlinux.org/packages/?name=llvm18-libs).

#### Upstream installation script

*rustup* is also available to download and install manually via [rustup's official web page](https://rustup.rs/).

Download the file with `curl --proto '=https' --tlsv1.3 -sSf https://sh.rustup.rs -o rust.sh`, view it: `less ./rust.sh`, and run the script `./rust.sh` to start *rustup* installation. The script makes PATH changes only to login shell [configuration files](Bash.md#invocation). You need to `source ~/.cargo/env` until you logout and login back into the system. To update *rustup* afterwards, run `rustup self update`.

The script installs and activates the default toolchain by default (the one used by the [rust](https://archlinux.org/packages/?name=rust) package), so there is no need to manually install it to start using Rust.

> **Warning:** Running `curl some-url | sh`, as the Rust documentation suggests, is considered a security risk, because it executes unknown code, that might even be corrupted during the download. Therefore it is recommended to manually download the script and check it, before executing it.

> **Note:** Please make sure that `~/.cargo/bin` is in your `PATH` when you run `rustup`.

#### Usage

You might need to manually install a toolchain, e.g. `stable`, `beta`, `nightly` or `1.58.0`. You also need to do this if you want to use/test another toolchain.

```
$ rustup toolchain install toolchain
```

You can now run the Rust commands by running, `rustup run toolchain command`. However, to use these commands directly, you need to activate the toolchain:

```
$ rustup default toolchain
```

> **Note:**
> - Rust does not call the linker directly, instead doing so through `cc` by default (provided by its optional dependency [gcc](https://archlinux.org/packages/?name=gcc)). Without it, attempting to build a binary (e.g. `cargo build --bin foo`) will generate the error ``error: linker `cc` not found.``
> - *rustup* does not automatically update provided toolchains. If users are wishing to use the latest releases of Rust, crates, and other relevant packages, they may occasionally wish to update their toolchains with `rustup update`. See [Official rustup documentation](https://rust-lang.github.io/rustup/basics.html) for more.

### Test your installation

Check the installed Rust version using `rustc -V`:

`$ rustc -V`
```
rustc 1.94.0 (4a4ef493e 2026-03-02)
```

Check that Rust is installed correctly by building a simple program, as follows:

`~/hello.rs`
```
fn main() {
    println!("Hello, World!");
}
```

You can compile it with `rustc`, then run it:

`$ rustc hello.rs && ./hello`
```
Hello, World!
```

## Cross compiling

### Setup

Cross-compiling Rust requires installing the appropriate standard library ([a separate compiler is not necessary](https://doc.rust-lang.org/stable/rustc/targets/index.html#:~:text=rustc%20is%20a%20cross%2Dcompiler%20by%20default%2E%20This%20means%20that%20you%20can%20use%20any%20compiler%20to%20build%20for%20any%20architecture%2E)), but also downloading the appropriate low-level tools (most often, a C compiler). For example, for cross-compiling to Windows, the `i686-pc-windows-gnu` (32-bit) and/or `x86_64-pc-windows-gnu` (64-bit) Rust [target triple(s)](https://doc.rust-lang.org/stable/cargo/appendix/glossary.html#target) must be set up, *and* [mingw-w64-gcc](https://archlinux.org/packages/?name=mingw-w64-gcc) must be installed.

> **Note:** Strictly speaking, [mingw-w64-binutils](https://archlinux.org/packages/?name=mingw-w64-binutils) is sufficient, as that's the package providing the linker itself, but it is strongly advised to use the GCC program as a wrapper to automatically pass some necessary options to the linker.

#### Using rustup

*rustup* is the recommended way to cross-compile Rust. [The documentation](https://rust-lang.github.io/rustup/cross-compilation.html) explains the steps involved, how to list targets, etc.

> **Note:** As explained in the documentation, *rustup* “only installs the Rust standard library for a given target. There are typically other tools necessary to cross-compile, particularly a linker.”

Let's take cross-compiling to 64-bit Windows as an example:

1. [Install](Help/Reading.md#installation-of-packages) the [mingw-w64-gcc](https://archlinux.org/packages/?name=mingw-w64-gcc) package
2. Run `rustup target add x86_64-pc-windows-gnu` to install the Rust standard library and compiler for your architecture.
3. Tell Cargo where to find MinGW's GCC by adding the following to [its configuration](https://doc.rust-lang.org/stable/cargo/reference/config.html#hierarchical-structure):
   ```
   [target.x86_64-pc-windows-gnu]
   linker = "/usr/bin/x86_64-w64-mingw32-gcc"
   ```
4. Finally, you can cross compile for Windows by passing the `--target x86_64-pc-windows-gnu` flag to cargo:
   ```
   cargo build --release --target x86_64-pc-windows-gnu
   ```

> **Tip:** Cross-compiling to 32-bit Windows can be set up by following the above but replacing `x86_64` with `i686`.

#### Arch packages

Some packages can be installed on top of the Arch-provided [rust](https://archlinux.org/packages/?name=rust), such as [rust-aarch64-gnu](https://archlinux.org/packages/?name=rust-aarch64-gnu); they take care of installing the necessary compiler toolchains also.

The [unofficial repository archlinuxcn](https://wiki.archlinux.org/title/Unofficial_user_repositories#archlinuxcn) provides the Rust standard library for some targets as *rust-std-nightly-\** packages. [Some of them](https://github.com/archlinuxcn/repo/blob/ba6d9b1edda35eb2028ca1a1dbbad46a87c290e0/archlinuxcn/rust-nightly/PKGBUILD#L318) have optional dependencies on the necessary compiler toolchains, but others will require you to e.g. find an ARM toolchain by yourself.

### Running cross-compiled programs

`cargo run` and friends [can be configured](https://doc.rust-lang.org/stable/cargo/reference/config.html#targettriplerunner) to execute the built binaries using a runner. For example, to use [Wine](Wine.md) to run 64-bit Windows programs, add the following to [Cargo's configuration](https://doc.rust-lang.org/stable/cargo/reference/config.html#hierarchical-structure):

```
[target.x86_64-pc-windows-gnu]
runner = "wine"
```

## Cargo

[Cargo](https://crates.io/), Rust's package manager, is part of the [rust](https://archlinux.org/packages/?name=rust) package. If you use [rustup](https://archlinux.org/packages/?name=rustup), it already includes cargo.

Cargo is a tool that allows Rust projects to declare their various dependencies, and ensure that you will always get a repeatable build. You are encouraged to read the [official guide](https://doc.crates.io/guide.html).

### Usage

To create a new project using Cargo:

```
$ cargo new hello_world 
```

This creates a directory with a default `Cargo.toml` file, set to build an executable.

> **Note:** Cargo uses this `Cargo.toml` as a manifest containing all of the metadata required to compile your project.
>
> `Cargo.toml`
> ```
> [package]
> name = "hello_world"
> version = "0.1.0"
> edition = "2021"
>
> [dependencies]
> ```

### Optimizing for native CPU platform

In order to instruct Cargo to always compile optimal code for your CPU platform, you can achieve this by adding a flag to `~/.cargo/config.toml`. Please be aware that the resulting binaries can not be distributed for use on other computers, and might even fail on your own system if you decide to change your CPU in the future.

Find out which target platform is used by default on your installation:

`$ rustup toolchain list`
```
stable-x86_64-unknown-linux-gnu (default)
```

In this example, we are using `stable` Rust on the `x86_64-unknown-linux-gnu` platform.

Instruct Cargo to always compile code optimized for the native CPU platform:

`~/.cargo/config.toml`
```
[target.x86_64-unknown-linux-gnu]
rustflags = ["-C", "target-cpu=native"]
```

### sccache

Compilation times can be greatly reduced by using [sccache](https://github.com/mozilla/sccache) ([sccache](https://archlinux.org/packages/?name=sccache) package). This will maintain a local cache of compiler artifacts, eliminating the need to recompile code that has not changed since the last time it was compiled.

To enable sccache, you can use `RUSTC_WRAPPER` [environment variable](Environment_variables.md):

```
$ export RUSTC_WRAPPER=sccache
$ cargo build
```

or

```
$ RUSTC_WRAPPER=sccache cargo build
```

Alternatively, add the following configuration to `~/.cargo/config.toml`:

`~/.cargo/config.toml`
```
[build]
rustc-wrapper = "sccache"
```

## IDE support

### Tools

See <https://www.rust-lang.org/tools> for the recommended tools of the Rust project.

#### rust-analyzer

[rust-analyzer](https://rust-analyzer.github.io/) is the official Language Server Protocol implementation for Rust which has replaced [RLS](https://github.com/rust-lang/rls).

It is available as the [rust-analyzer](https://archlinux.org/packages/?name=rust-analyzer) package, and the latest Git version is available as [rust-analyzer-git](https://aur.archlinux.org/packages/rust-analyzer-git/) (AUR). Alternatively, if you have [rustup](https://archlinux.org/packages/?name=rustup) installed, you can install *rust-analyzer* with:

```
$ rustup component add rust-analyzer
```

*rust-analyzer* needs the source code of the standard library. If it is not present, *rust-analyzer* will attempt to install it automatically using *rustup*. To install the source code manually using *rustup*, run the following command:

```
$ rustup component add rust-src
```

#### Clippy

[Clippy](https://github.com/rust-lang/rust-clippy) takes advantage of compiler plugin support to provide a large number of additional lints for detecting and warning about a larger variety of errors and non-idiomatic Rust.

Clippy is included in the [rust](https://archlinux.org/packages/?name=rust) package. To install it with *rustup* use:

```
$ rustup component add clippy
```

#### Rustfmt

[Rustfmt](https://github.com/rust-lang/rustfmt) is a tool to format Rust code according to the official style guidelines.

Rustfmt is included in the [rust](https://archlinux.org/packages/?name=rust) package. To install it with *rustup* use:

```
$ rustup component add rustfmt
```

### Editors

#### Emacs

[Emacs](Emacs.md) support for Rust can be obtained via the official [rust-mode](https://github.com/rust-lang/rust-mode) plugin.

#### GNOME Builder

GNOME Builder support for Rust is achieved using Language Server Protocol. It uses [rust-analyzer](Rust.md#rust-analyzer) by default; all you need to do is install it along with the Rust source.

#### Helix

[Helix](Helix.md) editor is written in Rust and has the Rust language server protocol included. Helix is inspired by Neovim and Kakoune.

#### Kate

Kate support for Rust is achieved using Language Server Protocol. It uses [rust-analyzer](Rust.md#rust-analyzer) by default; all you need to do is install it along with the Rust source.

#### IntelliJ IDEA

[IntelliJ IDEA](https://www.jetbrains.com/idea/) has a [Rust plugin](https://github.com/intellij-rust/intellij-rust). The same plugin also works with CLion.

If using *rustup*, use *rustup* to download the source (`rustup component add rust-src`), and then select `~/.rustup/toolchains/<your toolchain>/bin` as the toolchain location.

If using Rust from the official Arch Linux software repository, select `/usr/bin` as the toolchain location and `/usr/lib/rustlib/src/rust/library/` as the stdlib sources location.

#### Jetbrains RustRover

[Jetbrains](https://www.jetbrains.com/idea/) is also working on a special Editor just for Rust. It can be found and downloaded under their official [Website](https://www.jetbrains.com/rust/) or in the AUR under [rustrover](https://aur.archlinux.org/packages/rustrover/) (AUR) and [rustrover-eap](https://aur.archlinux.org/packages/rustrover-eap/) (AUR).

#### Visual Studio Code

[Visual Studio Code](Visual_Studio_Code.md) support for Rust can be obtained via [rust-analyzer](Rust.md#rust-analyzer) with the [rust-lang.rust-analyzer](https://marketplace.visualstudio.com/items?itemName=rust-lang.rust-analyzer) extension.

#### Vim

[Vim](Vim.md) support for Rust can be obtained via the official [rust.vim](https://github.com/rust-lang/rust.vim) plugin, which provides file detection, syntax highlighting, formatting and support for the [Syntastic](https://github.com/vim-syntastic/syntastic) syntax checking plugin. Many completion engines have Rust support, like [coc](https://github.com/neoclide/coc.nvim) (via the [coc-rust-analyzer](https://github.com/fannheyward/coc-rust-analyzer) plugin) and [YouCompleteMe](https://github.com/ycm-core/YouCompleteMe).

## See also

- [Official website of the Rust Programming Language](https://rust-lang.org/)
- [Rust Documentation](https://www.rust-lang.org/documentation.html)
- [Official Rust Book](https://doc.rust-lang.org/stable/book/)
- [Standard Library API Lookup](https://doc.rust-lang.org/std/)
- [Examples with small descriptions](https://doc.rust-lang.org/stable/rust-by-example/)
- [Page listing of Rust tutorials](https://github.com/ctjhoa/rust-learning)
- [Libraries(crates) available through Cargo](https://crates.io/)
- [This Week in Rust](https://this-week-in-rust.org/)
- [The Rust Programming Language Blog](https://blog.rust-lang.org/)
- [The Rust Users Forum](https://users.rust-lang.org/)
- [The Rust Internals Forum](https://internals.rust-lang.org/)
- [Awesome Rust: A curated list of Rust libraries and resources](https://rust.libhunt.com/)
- [Wikipedia:Rust (programming language)](https://en.wikipedia.org/wiki/Rust_%28programming_language%29)
