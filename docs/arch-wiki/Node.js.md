---
title: "Node.js"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Node.js"
license: "GFDL-1.3-or-later"
categories: ["Development"]
revision: 888755
updated: "2026-10-25"
---

# Node.js

**Related articles**

- [List of programming languages](List_of_programming_languages.md)

[Node.js](https://en.wikipedia.org/wiki/Node.js) is a [JavaScript](https://en.wikipedia.org/wiki/JavaScript) [runtime environment](https://en.wikipedia.org/wiki/Runtime_system) combined with useful [libraries](https://nodejs.org/docs/latest/api/). [Node.js](https://nodejs.org/) uses [Google](https://en.wikipedia.org/wiki/Google) [V8 engine](https://v8.dev) to execute code outside of the [web browser](List_of_applications/Internet/web-browsers.md). Due to its event-driven, non-blocking I/O model, it is suitable for real-time web applications.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [nodejs](https://archlinux.org/packages/?name=nodejs) package. There are [long-term support](https://en.wikipedia.org/wiki/Long-term_support#Software_with_separate_LTS_versions) (LTS) releases, too:

- [nodejs-lts-krypton](https://archlinux.org/packages/?name=nodejs-lts-krypton)—version 24.x
- [nodejs-lts-jod](https://archlinux.org/packages/?name=nodejs-lts-jod)—version 22.x
- [nodejs-lts-iron](https://aur.archlinux.org/packages/nodejs-lts-iron/) (AUR)—version 20.x

### Node version manager

It is not uncommon to need or desire to work in different versions of Node.js. A preferred method among Node.js users is to use [Node Version Manager](https://github.com/nvm-sh/nvm) ([nvm](https://archlinux.org/packages/?name=nvm)), which allows for cheap and easy alternative installs. You can set *nvm* up by adding this to your [Command-line shell#Configuration files](Command-line_shell.md#configuration-files):

```
. /usr/share/nvm/init-nvm.sh
```

Usage is well documented on the project's GitHub but is as simple as:

```
$ nvm install 8.0
Downloading and installing node v8.0.0...
[..]

$ nvm use 8.0
Now using node v8.0.0 (npm v5.0.0)
```

> **Tip:** If you decide to use [nvm](https://archlinux.org/packages/?name=nvm), previously it was suggested to use `nodejs-fake` package from [AUR](https://wiki.archlinux.org/title/Arch_User_Repository), which is now [deleted](https://lists.archlinux.org/archives/list/aur-requests@lists.archlinux.org/thread/TYTIO6DSUNM2XR57IEJKMWFZVG3KJWSD/). Suggested way is to use `--assume-installed nodejs=<version>`, as per the manual [pacman(8) § TRANSACTION OPTIONS (APPLY TO -S, -R AND -U)](https://man.archlinux.org/man/pacman.8#TRANSACTION_OPTIONS_%28APPLY_TO_-S,_-R_AND_-U%29).

If you want to run `nvm use` automatically every time there is a `.nvmrc` file on the directory, add [this recipe](https://github.com/nvm-sh/nvm#deeper-shell-integration) in [shell initialization files](Environment_variables.md#using-shell-initialization-files).

## Node packaged modules

[npm](https://www.npmjs.org/) is the official package manager for Node.js. It can be [installed](Help/Reading.md#installation-of-packages) with the [npm](https://archlinux.org/packages/?name=npm) package.

### Managing packages with npm

#### Installing packages

> **This article or section is being considered for removal.** **Reason:** Repetition and bad practices see edit page for more info (Discuss in [Talk:Node.js](https://wiki.archlinux.org/title/Talk:Node.js))

Any package can be installed using:

```
$ npm install packageName
```

This command installs the package in the current directory under `node_modules` and executables under `node_modules/.bin`.

For a system-wide installation global switch `-g` can be used:

> **The factual accuracy of this article or section is disputed.** **Reason:** Running foreign package managers (in this case *npm*) as root *will* cause conflicts with [pacman](https://wiki.archlinux.org/title/Pacman). (Discuss in [Talk:Node.js](https://wiki.archlinux.org/title/Talk:Node.js))

```
# npm -g install packageName
```

By default this command installs the package under `/usr/lib/node_modules/npm` and requires root privileges to do so. (If using a secure umask like `umask 0077`, you will need to set up a [permissive sudo umask](Sudo.md#permissive-umask) for the package to be usable.)

##### Allow user-wide installations

To allow *global* package installations for the current [user](Users_and_groups.md), set the `npm_config_prefix` [environment variable](Environment_variables.md#per-user). This is used by both npm and [yarn](https://yarnpkg.com/en/).

`~/.profile`
```
PATH="$HOME/.local/bin:$PATH"
export npm_config_prefix="$HOME/.local"
```

Re-login or *source* to update changes.

> **Note:** `bin` and `lib` directories will be automatically created in your prefix directory once you install a package globally.

You can also specify the `--prefix` parameter for `npm install`. However, this is **not** recommended, since you will need to add it every time you install a global package.

```
$ npm -g install packageName --prefix ~/.local
```

Another option is to set `prefix` field in `$HOME/.npmrc`. This achieves the same effect as using `npm_config_prefix="$HOME/.local"` in one's `.profile`:

```
$ npm set prefix="$HOME/.local"
```

> **Note:** The last method is specific to *npm* only.

#### Updating packages

Updating packages is as simple as

```
$ npm update packageName
```

For the case of globally installed packages (`-g`)

> **The factual accuracy of this article or section is disputed.** **Reason:** Running foreign package managers (in this case *npm*) as root *will* cause conflicts with [pacman](https://wiki.archlinux.org/title/Pacman). (Discuss in [Talk:Node.js](https://wiki.archlinux.org/title/Talk:Node.js))

```
# npm update -g packageName
```

> **Note:** Remember that globally installed packages require administrator privileges unless `prefix` is set to a user-writable directory

##### Updating all packages

However, sometimes you may just wish to update all packages, either locally or globally. Leaving off the packageName `npm` will attempt to update all packages

```
$ npm update
```

or add the `-g` flag to update globally installed packages

> **The factual accuracy of this article or section is disputed.** **Reason:** Running foreign package managers (in this case *npm*) as root *will* cause conflicts with [pacman](https://wiki.archlinux.org/title/Pacman). (Discuss in [Talk:Node.js](https://wiki.archlinux.org/title/Talk:Node.js))

```
# npm update -g
```

#### Removing packages

To remove a package installed with the `-g` switch simply use:

> **The factual accuracy of this article or section is disputed.** **Reason:** Running foreign package managers (in this case *npm*) as root *will* cause conflicts with [pacman](https://wiki.archlinux.org/title/Pacman). (Discuss in [Talk:Node.js](https://wiki.archlinux.org/title/Talk:Node.js))

```
# npm -g uninstall packageName
```

> **Note:** Remember that globally installed packages require administrator privileges

to remove a local package drop the switch and run:

```
$ npm uninstall packageName
```

#### Listing packages

To show a tree view of the installed globally packages use:

```
$ npm -g list
```

This tree is often quite deep. To only display the top level packages use:

```
$ npm -g list --depth=0
```

To display obsolete packages that may need to be updated:

```
$ npm -g outdated
```

### Managing packages with pacman

Some Node.js packages can be found in [Arch User Repository](https://wiki.archlinux.org/title/Arch_User_Repository) (AUR) with the name `nodejs-package_name`.

See the [Node.js package guidelines](https://wiki.archlinux.org/title/Node.js_package_guidelines) for best practices in packaging Node.js packages for AUR.

## Troubleshooting

### npm help does not display documentation

Using `npm help topic` may not display the documentation for *topic*. Instead, use `man npm-topic`. For example:

```
$ npm help install
Top hits for "install"
...
$ man npm-install
... shows the documentation for the npm install subcommand
```

This is [a bug](https://bugs.archlinux.org/task/69969) with Arch's npm package.

### node-gyp errors

In case of errors like `gyp WARN EACCES user "root" does not have permission to access the ... dir`, `--unsafe-perm` option might help:

> **The factual accuracy of this article or section is disputed.** **Reason:** Running foreign package managers (in this case *npm*) as root *will* cause conflicts with [pacman](https://wiki.archlinux.org/title/Pacman). (Discuss in [Talk:Node.js](https://wiki.archlinux.org/title/Talk:Node.js))

```
# npm install --unsafe-perm -g node-inspector
```

### Cannot find module ... errors

Since npm 5.x.x. package-lock.json file is generated along with the package.json file. Conflictions may arise when the two files refer to different package versions. A temporary method to solving this problem has been:

```
$ rm package-lock.json
$ npm install
```

However, fixes were made after npm 5.1.0 or above. For further information, see: [missing dependencies](https://github.com/npm/npm/pull/17508)

## See also

- Node.js [documentation](https://nodejs.org/en/docs/)
- npm [documentation](https://docs.npmjs.com/)
- [IRC channel](https://en.wikipedia.org/wiki/IRC#Channels) #node.js on [Libera Chat](https://en.wikipedia.org/wiki/Libera_Chat)
