---
title: "Git"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Git"
license: "GFDL-1.3-or-later"
categories: ["Version control system", "Commands", "OpenPGP"]
revision: 888578
updated: "2026-10-23"
---

# Git

**Related articles**

- [Bisecting bugs with Git](Bisecting_bugs_with_Git.md)
- [Concurrent Versions System](Concurrent_Versions_System.md)
- [Git server](Git_server.md)
- [Gitweb](Gitweb.md)
- [HTTP tunneling#Tunneling Git](HTTP_tunneling.md#tunneling-git)
- [Subversion](Subversion.md)
- [VCS package guidelines](https://wiki.archlinux.org/title/VCS_package_guidelines)

"I've met people who thought git is a front-end to GitHub. They were wrong, git is a front-end to the AUR." — [Linus T.](https://public-inbox.org/git/#didyoureallythinklinuswouldsaythat)

[Git](https://en.wikipedia.org/wiki/Git_%28software%29) is the version control system (VCS) designed and developed by Linus Torvalds, the creator of the Linux kernel. Git is now used to maintain [AUR](https://wiki.archlinux.org/title/Arch_User_Repository) packages, as well as many other projects, including sources for the Linux kernel.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [git](https://archlinux.org/packages/?name=git) package. For the development version, install the [git-git](https://aur.archlinux.org/packages/git-git/) (AUR) package. Check the optional dependencies when using tools such as *git svn*, *git gui* and *gitk*.

### Graphical front-ends

See also [git GUI Clients](https://git-scm.com/download/gui/linux).

- **Commit** — Editor that helps you write better Git and Mercurial commit messages.
  <https://apps.gnome.org/Commit/> || [commit](https://archlinux.org/packages/?name=commit)

- **Forge Sparks** — Simple notifier app with support for Github, GitLab, Gitea and Forgejo.
  <https://apps.gnome.org/ForgeSparks/> || [forge-sparks](https://archlinux.org/packages/?name=forge-sparks)

- **Giggle** — GTK frontend for git.
  <https://wiki.gnome.org/Apps/giggle/> || [giggle](https://archlinux.org/packages/?name=giggle)

- **GitAhead** — Graphical git client including a built-in Merge Tool.
  <https://gitahead.github.io/gitahead.com/> || [gitahead](https://aur.archlinux.org/packages/gitahead/) (AUR)

- **GitButler** — Version control client, backed by Git, powered by Tauri/Rust/Svelte.
  <https://gitbutler.com/> || [gitbutler](https://aur.archlinux.org/packages/gitbutler/) (AUR)

- **Git Cola** — Sleek and powerful graphical user interface for Git written in Python.
  <https://git-cola.github.io/> || [git-cola](https://aur.archlinux.org/packages/git-cola/) (AUR)

- **Git Extensions** — Graphical user interface for Git that allows you to control Git without using the commandline.
  <https://gitextensions.github.io/> || [gitextensions](https://aur.archlinux.org/packages/gitextensions/) (AUR)

- **GitFourchette** — Qt GUI to explore and understand your Git repositories.
  <https://gitfourchette.org/> || [gitfourchette](https://archlinux.org/packages/?name=gitfourchette)

- **gitg** — GNOME GUI client to view git repositories. Part of [gnome-extra](https://archlinux.org/groups/x86_64/gnome-extra/).
  <https://wiki.gnome.org/Apps/Gitg> || [gitg](https://archlinux.org/packages/?name=gitg)

- **git-gui** — Tcl/Tk based portable graphical interface to Git.
  <https://git-scm.com/docs/git-gui> || [git](https://archlinux.org/packages/?name=git) + [tk](https://archlinux.org/packages/?name=tk)

  > **Note:** To enable spell checking in *git-gui*, [aspell](https://archlinux.org/packages/?name=aspell) is required, along with the dictionary corresponding to the `LC_MESSAGES` [environment variable](Environment_variables.md). See [FS#28181](https://bugs.archlinux.org/task/28181) and the [aspell](Language_checking.md#spell-checkers) article.

- **GitHub Desktop** — Electron-based graphical user interface built by the GitHub team.
  <https://github.com/desktop/desktop> || [github-desktop](https://aur.archlinux.org/packages/github-desktop/) (AUR) [github-desktop-bin](https://aur.archlinux.org/packages/github-desktop-bin/) (AUR)

- **gitk** — Tcl/Tk based Git repository browser.
  <https://git-scm.com/docs/gitk> || [git](https://archlinux.org/packages/?name=git) + [tk](https://archlinux.org/packages/?name=tk)

- **Gittyup** — Qt based Git client.
  <https://github.com/Murmele/Gittyup> || [gittyup](https://aur.archlinux.org/packages/gittyup/) (AUR)

- **Gitnuro** — Git client that allows you to manage multiple repositories with a modern experience and live visual representation of your repositories' state.
  <https://gitnuro.com/> || [gitnuro-bin](https://aur.archlinux.org/packages/gitnuro-bin/) (AUR)

- **Guitar** — Git GUI Client.
  <https://github.com/soramimi/Guitar> || [guitar](https://aur.archlinux.org/packages/guitar/) (AUR)

- **gitui** — fast terminal-ui for git written in rust.
  <https://github.com/extrawurst/gitui> || [gitui](https://archlinux.org/packages/?name=gitui)

- **Kommit** — Git GUI client for KDE.
  <https://apps.kde.org/kommit/> || [kommit](https://archlinux.org/packages/?name=kommit)

- **lazygit** — simple terminal UI for git commands.
  <https://github.com/jesseduffield/lazygit> || [lazygit](https://archlinux.org/packages/?name=lazygit)

- **QGit** — Git GUI viewer to browse revisions history, view patch content and changed files, graphically following different development branches.
  <https://github.com/tibirna/qgit> || [qgit](https://archlinux.org/packages/?name=qgit)

- **[RabbitVCS](https://en.wikipedia.org/wiki/RabbitVCS)** — Set of graphical tools written to provide simple and straightforward access to the version control systems you use.
  <http://rabbitvcs.org/> || [rabbitvcs](https://aur.archlinux.org/packages/rabbitvcs/) (AUR)

- **Sublime Merge** — Proprietary Git client from the makers of Sublime Text.
  <https://www.sublimemerge.com/> || [sublime-merge](https://aur.archlinux.org/packages/sublime-merge/) (AUR)

- **Tig** — ncurses-based text-mode interface for git.
  <https://jonas.github.io/tig/> || [tig](https://archlinux.org/packages/?name=tig)

- **ungit** — Brings user friendliness to git without sacrificing the versatility of git.
  <https://github.com/FredrikNoren/ungit> || [nodejs-ungit](https://aur.archlinux.org/packages/nodejs-ungit/) (AUR)

## Configuration

In order to use Git you need to set at least a name and email:

```
$ git config --global user.name  "John Doe"
$ git config --global user.email "johndoe@example.com"
```

See [Getting Started - First-Time Git Setup](https://git-scm.com/book/en/v2/Getting-Started-First-Time-Git-Setup).

See [#Tips and tricks](Git.md#tips-and-tricks) for more settings.

## Usage

A Git repository is contained in a `.git` directory, which holds the revision history and other metadata. The directory tracked by the repository, by default the parent directory, is called the working directory. Changes in the working tree need to be staged before they can be recorded (committed) to the repository. Git also lets you restore, previously committed, working tree files.

See [Getting Started](https://git-scm.com/book/en/v2/Getting-Started-About-Version-Control).

### Getting a Git repository

See [Getting a Git Repository - Git Basics](https://git-scm.com/book/en/v2/Git-Basics-Getting-a-Git-Repository)

### Recording changes

See [Recording Changes to the Repository - Git Basics](https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository)

### Viewing change history

See [Viewing the Commit History - Git Basics](https://git-scm.com/book/en/v2/Git-Basics-Viewing-the-Commit-History)

### Undoing things

See [Undoing Things - Git Basics](https://git-scm.com/book/en/v2/Git-Basics-Undoing-Things)

### Working with remotes

See [Working with Remotes - Git Basics](https://git-scm.com/book/en/v2/Git-Basics-Working-with-Remotes)

### Branching

See [Branching in a Nutshell - Git Branching](https://git-scm.com/book/en/v2/Git-Branching-Branches-in-a-Nutshell)

#### Basic branching and merging

See [Basic Branching and Merging - Git Branching](https://git-scm.com/book/en/v2/Git-Branching-Basic-Branching-and-Merging)

#### Branch management

See [Branch Management - Git Branching](https://git-scm.com/book/en/v2/Git-Branching-Branch-Management)

#### Branching workflows

See [Branching Workflows - Git Branching](https://git-scm.com/book/en/v2/Git-Branching-Branching-Workflows)

#### Remote branches

See [Remote Branches - Git Branching](https://git-scm.com/book/en/v2/Git-Branching-Remote-Branches)

#### Rebasing

See [Rebasing - Git Branching](https://git-scm.com/book/en/v2/Git-Branching-Rebasing)

### Collaboration

#### Distributed workflows

See [Distributed Workflows - Distributed Git](https://git-scm.com/book/en/v2/Distributed-Git-Distributed-Workflows)

#### Contributing to a project

See [Contributing to a Project - Distributed Git](https://git-scm.com/book/en/v2/Distributed-Git-Contributing-to-a-Project)

#### Maintaining a project

See [Maintaining a Project - Distributed Git](https://git-scm.com/book/en/v2/Distributed-Git-Maintaining-a-Project)

### Git tools

#### Revision selection

See [Revision Selection - Git Tools](https://git-scm.com/book/en/v2/Git-Tools-Revision-Selection)

#### Interactive staging

See [Interactive Staging - Git Tools](https://git-scm.com/book/en/v2/Git-Tools-Interactive-Staging)

#### Stashing and cleaning

See [Stashing and Cleaning - Git Tools](https://git-scm.com/book/en/v2/Git-Tools-Stashing-and-Cleaning)

#### Signing your work

See [Signing Your Work - Git Tools](https://git-scm.com/book/en/v2/Git-Tools-Signing-Your-Work)

#### Searching

See [Searching - Git Tools](https://git-scm.com/book/en/v2/Git-Tools-Searching)

#### Rewriting history

See [Rewriting History - Git Tools](https://git-scm.com/book/en/v2/Git-Tools-Rewriting-History)

#### Reset demystified

See [Reset Demystified - Git Tools](https://git-scm.com/book/en/v2/Git-Tools-Reset-Demystified)

#### Advanced merging

See [Advanced Merging - Git Tools](https://git-scm.com/book/en/v2/Git-Tools-Advanced-Merging)

#### Rerere

See [Rerere - Git Tools](https://git-scm.com/book/en/v2/Git-Tools-Rerere)

#### Debugging with Git

See [Debugging with Git - Git Tools](https://git-scm.com/book/en/v2/Git-Tools-Debugging-with-Git)

#### Submodules

See [Submodules - Git Tools](https://git-scm.com/book/en/v2/Git-Tools-Submodules)

#### Bundling

See [Bundling - Git Tools](https://git-scm.com/book/en/v2/Git-Tools-Bundling)

#### Replace

See [Replace - Git Tools](https://git-scm.com/book/en/v2/Git-Tools-Replace)

#### Credential storage

See [Credential Storage - Git Tools](https://git-scm.com/book/en/v2/Git-Tools-Credential-Storage)

## Tips and tricks

### Using git-config

Git reads its configuration from four INI-type configuration files:

- `/etc/gitconfig` for system-wide defaults
- `~/.gitconfig` and `~/.config/git/config` (since 1.7.12) for user-specific configuration
- `.git/config` for repository-specific configuration

These files can be edited directly, but the usual method is to use *git config*, as shown in the examples below.

List the currently set variables:

```
$ git config list {--local,--global,--system}
```

Set the default editor from [vim](Vim.md) to [nano](Nano.md):

```
$ git config --global core.editor "nano -w"
```

Set the default push action:

```
$ git config --global push.default simple
```

Set a different tool for *git difftool* (*meld* by default):

```
$ git config --global diff.tool vimdiff
```

See [git-config(1)](https://man.archlinux.org/man/git-config.1) and [Git Configuration](https://git-scm.com/book/en/v2/Customizing-Git-Git-Configuration) for more information.

#### Inclusion of separate configuration files

Since [v1.7.10 in 2012](https://github.com/gitster/git/commit/9b25a0b52e09400719366f0a33d0d0da98bbf7b0), Git is able to build a configuration file that is split into multiple configuration files using the `include` keyword inside the `gitconfig` file.

> **Tip:** Loading included configuration files is disabled by default when using the `--local` or `--global` flags. To enable it, use the `--includes` flag with the `git config get` and `git config list` commands.

### Adopting a good etiquette

- When considering contributing to an existing project, read and understand its license, as it may excessively limit your ability to change the code. Some licenses can generate disputes over the ownership of the code.
- Think about the project's community and how well you can fit into it. To get a feeling of the direction of the project, read any documentation and even the [log](Git.md#viewing-change-history) of the repository.
- When requesting to pull a commit, or submit a patch, keep it small and well documented; this will help the maintainers understand your changes and decide whether to merge them or ask you to make some amendments.
- If a contribution is rejected, do not get discouraged, it is their project after all. If it is important, discuss the reasoning for the contribution as clearly and as patiently as possible: with such an approach a resolution may eventually be possible.

### Speeding up authentication

You may wish to avoid the hassle of authenticating interactively at every push to the Git server.

- If you are authenticating with SSH keys, use an [SSH agent](SSH_keys.md#ssh-agents). See also [OpenSSH#Speeding up SSH](OpenSSH/tips-and-tricks.md#speeding-up-ssh) and [OpenSSH#Keep alive](OpenSSH/tips-and-tricks.md#keep-alive).
- If you are authenticating with username and password, switch to [SSH keys](SSH_keys.md) if the server supports SSH, otherwise use git-credential-libsecret credential helper, or try [git-credential-cache](https://git-scm.com/docs/git-credential-cache) or [git-credential-store](https://git-scm.com/docs/git-credential-store).

### Using git-credential-libsecret as credential-helper

Git may fetch your credentials from an [org.freedesktop.secrets](https://archlinux.org/packages/?q=org.freedesktop.secrets) compatible keyring like [GNOME Keyring](GNOME/Keyring.md), [KeePassXC](KeePass.md#secret-service) or [KDE Wallet](KDE_Wallet.md). Therefore set up one compatible keyring and check if a keyring is registered to dbus using:

```
$ dbus-send --session --print-reply --dest=org.freedesktop.DBus / \
    org.freedesktop.DBus.GetConnectionUnixProcessID \
    string:org.freedesktop.secrets
```

then run

```
$ git config --global credential.helper /usr/lib/git-core/git-credential-libsecret
```

to set up git.

### Using git-credential-netrc as credential-helper

Git can read the [netrc](https://www.gnu.org/software/inetutils/manual/html_node/The-_002enetrc-file.html) file to access credentials. First, direct Git to the netrc helper script:

```
$ git config --global credential.helper /usr/share/git/credential/netrc/git-credential-netrc.perl
```

Then, [create](Help/Reading.md#append-add-create-edit) a `.netrc` file:

`~/.netrc`
```
machine git-host
login username
password password
```

The credential helper also supports [gpg](GnuPG.md)-encrypted files (`~/.netrc.gpg`) if you like to keep your secrets safe.

### Protocol defaults

If you are running a multiplexed SSH connection as shown above, Git over SSH might be faster than HTTPS. Also, some servers (like the AUR) only allow pushing via SSH. For example, the following configuration will set Git over SSH for any repository hosted on the AUR.

`~/.gitconfig`
```
[url "ssh://aur@aur.archlinux.org/"]
	insteadOf = https://aur.archlinux.org/
	insteadOf = http://aur.archlinux.org/
	insteadOf = git://aur.archlinux.org/
```

### Bash completion

In order to enable Bash completion, source `/usr/share/git/completion/git-completion.bash` in a [Bash startup file](Bash.md#configuration-files). Alternatively, install [bash-completion](https://archlinux.org/packages/?name=bash-completion).

### Git prompt

The Git package comes with a prompt script. To enable it, source the `/usr/share/git/completion/git-prompt.sh` and set a custom prompt with the `%s` parameter:

- For [Bash](Bash.md): `PS1='[\u@\h \W$(__git_ps1 " (%s)")]\$ '`
- For [Zsh](Zsh.md): `setopt PROMPT_SUBST ; PS1='[%n@%m %c$(__git_ps1 " (%s)")]\$ '`

  > **Tip:** Zsh provides a `vcs_info` function which can be used as an alternative. See [zshcontrib(1) § GATHERING INFORMATION FROM VERSION CONTROL SYSTEMS](https://man.archlinux.org/man/zshcontrib.1#GATHERING_INFORMATION_FROM_VERSION_CONTROL_SYSTEMS).

Note that the command substitution must be escaped, see [Bash/Prompt customization#Embedding commands](Bash/Prompt_customization.md#embedding-commands) for details. See [Command-line shell#Configuration files](Command-line_shell.md#configuration-files) for persistent configuration.

When changing to a directory of a Git repository, the prompt will change to show the branch name. Extra details can be set to be shown by the prompt by setting the corresponding environment variable:

****

| Shell variable | Information |
|---|---|
| GIT_PS1_SHOWDIRTYSTATE | `+` for staged, `*` if unstaged. |
| GIT_PS1_SHOWSTASHSTATE | `$` if something is stashed. |
| GIT_PS1_SHOWUNTRACKEDFILES | `%` if there are untracked files. |
| GIT_PS1_SHOWUPSTREAM | `<`, `>`, `<>` behind, ahead, or diverged from upstream. |
| GIT_PS1_STATESEPARATOR | separator between branch name and state symbols |
| GIT_PS1_DESCRIBE_STYLE | show commit relative to tag or branch, when detached HEAD |
| GIT_PS1_SHOWCOLORHINTS | display in color |

The full documentation for the environment variables is available in the comments of the script.

> **Note:**
> - If you experience that `$(__git_ps1)` returns `((unknown))`, then there is a `.git` folder in your current directory which does not contain any repository, and therefore Git does not recognize it. This can, for example, happen if you mistake Git's configuration file to be `~/.git/config` instead of `~/.gitconfig`.
> - If your prompt is experiencing delays with very large repositories, it is likely due to the `GIT_PS1_SHOWUNTRACKEDFILES` option, which triggers a full directory tree scan every time to detect new files, causing noticeable performance impact. To disable this option locally for those repositories, you can use the command `git config --local bash.showUntrackedFiles false`.

Alternatively, you can use one of git shell prompt customization packages from [AUR](https://wiki.archlinux.org/title/Arch_User_Repository) such as [bash-git-prompt](https://aur.archlinux.org/packages/bash-git-prompt/) (AUR) or [gittify](https://aur.archlinux.org/packages/gittify/) (AUR).

### Visual representation

To get an idea of the amount of work done:

```
$ git diff --stat
```

*git log* with forking representation:

```
$ git log --graph --oneline --decorate
```

*git log* graph alias (i.e. *git graph* will show a decorated version):

```
$ git config --global alias.graph 'log --graph --oneline --decorate'
```

### Commit tips

Reset to previous commit (very dangerous, erases all tracked files to the specified commit):

```
$ git reset --hard HEAD~
```

If a repository address gets changed, its remote location will need to be updated:

```
$ git remote set-url origin git@address:user/repo.git
```

Alternatively, edit `.git/config` with the new location.

Signed-off-by line append (a name-email signature is added to the commit which is required by some projects):

```
$ git commit -s
```

Signed-off-by automatically append to patches (when using `git format-patch commit`):

```
$ git config --local format.signoff true
```

Commit specific parts of files that have changed. This is useful if there are a large number of changes made that would be best split into several commits:

```
$ git add -p
```

### Signing commits

Git allows commits and tags to be signed using [GnuPG](GnuPG.md), see [Signing Your Work](https://git-scm.com/book/en/v2/Git-Tools-Signing-Your-Work).

> **Note:** To use [pinentry](GnuPG/gpg-agent.md#pinentry) curses for GPG signing make sure to `export GPG_TTY=$(tty)` (alternatively use pinentry-tty) otherwise the signing step will fail if GPG is currently in a locked state (since it cannot prompt for pin).

To configure Git to automatically sign commits:

```
$ git config --global commit.gpgSign true
```

### Working with a non-master branch

Occasionally a maintainer will ask that work be done on a branch. These branches are often called `devel` or `testing`. Begin by cloning the repository.

To enter another branch beside master (*git clone* only shows master branch but others still exist, `git branch -a` to show):

```
$ git checkout -b branch origin/branch
```

Now edit normally; however to keep the repository tree in sync be sure to use both:

```
$ git pull --all
$ git push --all
```

### Directly sending patches to a mailing list

If you want to send patches directly to a mailing list, you have to install the following packages: [perl-authen-sasl](https://archlinux.org/packages/?name=perl-authen-sasl) and [perl-io-socket-ssl](https://archlinux.org/packages/?name=perl-io-socket-ssl).

Make sure you have configured your username and e-mail address, see [#Configuration](Git.md#configuration).

Configure your e-mail settings:

```
$ git config --global sendemail.smtpserver smtp.example.com
$ git config --global sendemail.smtpserverport 465
$ git config --global sendemail.smtpencryption ssl
$ git config --global sendemail.smtpuser foobar@example.com
```

Now you should be able to send the patch to the mailing list (see also [OpenEmbedded: Sending the Patches via Email](https://docs.yoctoproject.org/dev/contributor-guide/submit-changes.html#sending-the-patches-via-email) and [git-send-email.io](https://git-send-email.io/)):

```
$ git add filename
$ git commit -s
$ git send-email --to=pacman-contrib@lists.archlinux.org --confirm=always -M -1
```

### Working with a large git repository

When working with a large remote repository, a significant amount of data has to be fetched. The following examples use the Linux kernel to illustrate how to work with such codebases.

#### Fetching the entire repository

The easiest solution is to get the entire repository:

```
$ git clone git://git.kernel.org/pub/scm/linux/kernel/git/stable/linux.git
```

> **Note:** `git clone` cannot be resumed if interrupted.

You can update your repository by `git pull`.

#### Partially fetching the repository

To limit your local repository to a smaller subset of the origin, say after v4.14 to bisect a bug, use a shallow clone:

```
$ git clone --shallow-exclude v4.13 git://git.kernel.org/pub/scm/linux/kernel/git/stable/linux-stable.git
```

You will get v4.14 and later, but not v4.13 and older.

If you only want the latest snapshot, ignoring all history (If a tarball is available and it suffices, choose that; downloading from a git repository needs more bandwidth.), you can get it with:

```
$ git clone --depth 1 git://git.kernel.org/pub/scm/linux/kernel/git/stable/linux-stable.git
```

You can later obtain older commits, as the two following examples show:

```
$ git fetch --tags --shallow-exclude v4.1
$ git fetch --tags --shallow-since 2016-01-01
```

> **Note:** Without `--tags`, tags will not be fetched.

#### Using Scalar

[Scalar](https://github.com/microsoft/scalar), formerly [Virtual File System for Git](https://en.wikipedia.org/wiki/Virtual_File_System_for_Git) (VFS for Git), allows to access git repositories without a local instance.

See [scalar(1)](https://man.archlinux.org/man/scalar.1).

#### Getting other branches

Your local repository tracks, in the above example, only the mainline kernel, i.e. in which the *latest development is done*. Suppose you want the latest *LTS*, for example the up-to-date 4.14 branch. You can get it by:

```
$ git remote set-branches --add origin linux-4.14.y
$ git fetch --shallow-exclude v4.14
$ git branch --track linux-4.14.y origin/linux-4.14.y
```

The last line is not mandatory, but probably wanted. (To know the name of the branch you want, there is no general rule. You can guess one by seeing the "ref" link in the gitweb interface.)

For the snapshot of linux-4.14.y, do

```
$ git checkout linux-4.14.y
```

Or to extract it in another directory,

```
$ mkdir /path/to/src-4.14; cd /path/to/src-4.14
$ git clone --no-local --depth 1 -b linux-4.14.y ../linux-stable
```

As usual, do `git pull` to update your snapshot.

### Filtering confidential information

Occasionally, software may keep plain-text passwords in configuration files, as opposed to hooking into a keyring. In these cases, git clean-filters may be handy to avoid accidentally committing confidential information. E. g., the following file assigns a filter to the file “some-dotfile”:

`.gitattributes`
```
some-dotfile filter=remove-pass
```

Whenever the file “some-dotfile” is checked into git, git will invoke the filter “remove-pass” on the file before checking it in. The filter must be defined in the git-configuration file, e. g.:

`.git/config`
```
[filter "remove-pass"]
clean = "sed -e 's/^password=.*/#password=TODO/'"
```

> **Note:** Escaping special characters for sed expressions can be a [tricky task](https://stackoverflow.com/questions/49652495/git-filter-and-sed-fight-over) in this context. Remember that git is turning two backslashes into one, while the shell that git invokes to run commands will again turn two backslashes into one. For more details, see [Git filter and sed fight over \`\\$\`](https://stackoverflow.com/a/49654653).

### HTML help files

The `git help` documentation is also available in HTML form by installing [git-htmldocs](https://aur.archlinux.org/packages/git-htmldocs/) (AUR). After installing, the HTML docs can be accessed by passing the `-w` flag. For example:

```
$ git help -w merge
```

The HTML documentation can be loaded by default by setting a `git config` option:

```
$ git config --global help.format html
```

## Extensions

### Helpers and utilities

- **git-extras** — Collection of utilities for Git (repo summary, repl, changelog, author commit, *etc.*)
  <https://github.com/tj/git-extras> || [git-extras](https://aur.archlinux.org/packages/git-extras/) (AUR) - If you're using [oh-my-zsh](https://ohmyz.sh), you may also enable [git-extras plugin](https://github.com/ohmyzsh/ohmyzsh/tree/master/plugins/git-extras)

- **gitflow-cjs** — Extend Git with [Vincent Driessen's branching model](https://nvie.com/posts/a-successful-git-branching-model/). The CJS Edition is an actively maintained fork.
  <https://github.com/CJ-Systems/gitflow-cjs> || [gitflow-cjs](https://aur.archlinux.org/packages/gitflow-cjs/) (AUR)

- **gitmoji-cli** — A [gitmoji](https://gitmoji.dev/) interactive NodeJS client for using gitmojis on commit messages.
  <https://github.com/carloscuesta/gitmoji-cli> || [nodejs-gitmoji-cli](https://aur.archlinux.org/packages/nodejs-gitmoji-cli/) (AUR)

### Support of large file synchronization

- **git-annex** — Distributed file synchronization system written in Haskell allowing managing large data using Git.
  <https://git-annex.branchable.com> || [git-annex](https://archlinux.org/packages/?name=git-annex)

### Manage multiple Git repositories

- **garden** — Command-line tool written in Rust.
  <https://github.com/garden-rs/garden> || [garden-tools](https://aur.archlinux.org/packages/garden-tools/) (AUR)

- **gita** — Command-line tool written in Python.
  <https://github.com/nosarthur/gita> || [gita](https://aur.archlinux.org/packages/gita/) (AUR)

- **git-bulk** — Command-line tool written in Bash.
  <https://github.com/tj/git-extras> || [git-extras](https://aur.archlinux.org/packages/git-extras/) (AUR)

- **mani** — Command-line tool and TUI written in Go.
  <https://github.com/alajmo/mani> || [mani](https://aur.archlinux.org/packages/mani/) (AUR)

- **mu-repo** — Command-line tool written in Python.
  <https://github.com/fabioz/mu-repo> || [mu-repo](https://aur.archlinux.org/packages/mu-repo/) (AUR)

- **myrepos (mr)** — Command-line tool written in Perl.
  <https://myrepos.branchable.com/> || [myrepos](https://archlinux.org/packages/?name=myrepos)

## See also

- Git man pages, see [git(1)](https://man.archlinux.org/man/git.1)
- [Pro Git book](https://git-scm.com/book/en/)
- [Git Reference](https://git.github.io/git-reference/) by GitHub
- [Git workflow: Forks, remotes, and pull requests](https://web.archive.org/web/20150316035247/https://nathanhoad.net/git-workflow-forks-remotes-and-pull-requests)
- [VideoLAN wiki article](https://wiki.videolan.org/Git)
- [Git Protocols - Git on the Server](https://git-scm.com/book/en/v2/Git-on-the-Server-The-Protocols)
- [How to GitHub](https://gun.io/blog/how-to-github-fork-branch-and-pull-request)
