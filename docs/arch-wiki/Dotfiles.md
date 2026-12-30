---
title: "dotfiles"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Dotfiles"
license: "GFDL-1.3-or-later"
aliases: ["Dotfile"]
categories: ["Configuration files", "Configuration management"]
revision: 883593
updated: "2026-08-20"
---

# dotfiles

**Related articles**

- [XDG Base Directory support](XDG_Base_Directory.md)
- [X resources](X_resources.md)

User-specific application configuration is traditionally stored in so called [dotfiles](https://en.wikipedia.org/wiki/Hidden_file_and_hidden_directory#Unix_and_Unix-like_environments) (files whose filename starts with a dot). It is common practice to track dotfiles with a [version control system](Category/Version_control_system.md) such as [Git](Git.md) to keep track of changes and synchronize dotfiles across various hosts. There are various approaches to managing dotfiles (e.g. directly tracking dotfiles in the home directory v.s. storing them in a subdirectory and symlinking/copying/generating files with a [shell](Command-line_shell.md) script or [a dedicated tool](Dotfiles.md#tools)). Apart from explaining how to manage dotfiles this article also contains [a list of dotfile repositories](Dotfiles.md#user-repositories) from Arch Linux users.

## Tracking dotfiles directly with Git

The benefit of tracking dotfiles directly with Git is that it only requires [Git](Git.md) and does not involve symlinks. The disadvantage is that [host-specific configuration](Dotfiles.md#host-specific-configuration) generally requires merging changes into multiple [branches](Git.md#branching).

The simplest way to achieve this approach is to initialize a [Git](Git.md) repository directly in your home directory and ignoring all files by default with a [gitignore(5)](https://man.archlinux.org/man/gitignore.5) pattern of `*`. This method however comes with two drawbacks: it can become confusing when you have other Git repositories in your home directory (e.g. if you forget to initialize a repository you suddenly operate on your dotfile repository) and you can no longer easily see which files in the current directory are untracked (because they are ignored).

An alternative method without these drawbacks is the "bare repository and alias method" popularized on [Ask Hacker News: What do you use to manage your dotfiles?](https://news.ycombinator.com/item?id=11071754), which just takes three commands to set up:

```
$ git init --bare ~/.dotfiles
$ alias dotfiles='/usr/bin/git --git-dir="$HOME/.dotfiles/" --work-tree="$HOME"'
$ dotfiles config status.showUntrackedFiles no
```

> **Note:** Usually one's dotfiles all have default permissions, but if specific file permissions for some files are a must, another approach should be used, as git does not store permissions ([Discussion](https://wiki.archlinux.org/title/Talk:Dotfiles#Git_approach_fails_on_permissions_and_ownership))

Your dotfiles can be replicated on a new system like:

```
$ git clone --bare <git-repo-url> $HOME/.dotfiles
$ alias dotfiles='/usr/bin/git --git-dir="$HOME/.dotfiles/" --work-tree="$HOME"'
$ dotfiles checkout
$ dotfiles config --local status.showUntrackedFiles no
```

- To do this without a remote repository, [git bundles](Git.md#bundling) can be used. To create a git bundle called `dotfiles.bundle` on your source computer run:
  ```
  $ dotfiles bundle create --progress dotfiles.bundle --all
  ```
  A bundle can be used similarly to a `<git-repo-url>`:
  ```
  $ git clone --bare dotfiles.bundle $HOME/.dotfiles
  ```

- In case of already having some stock dotfiles which might get overwritten, you'll encounter something similar to the following the error:
  ```
  $ dotfiles checkout
  error: The following untracked working tree files would be overwritten by checkout:
      .bashrc
      .gitignore
  Please move or remove them before you can switch branches.
  Aborting
  ```
  You could use `$ dotfiles checkout -f` which will rewrite the already existing files, or in a safer approach take a backup of all the files with the following script and then using `checkout`:
  ```
  mkdir -p .dotfiles-backup && \
  dotfiles checkout 2>&1 | egrep "\s+\." | awk {'print $1'} | \
  xargs -I{} mv {} .dotfiles-backup/{}
  ```

You can then manage your dotfiles with the created [alias](Bash.md#aliases). If you are using [Bash](Bash.md) and would like bash completion for this alias, simply install [bash-complete-alias](https://aur.archlinux.org/packages/bash-complete-alias/) (AUR), then add the alias and the following line to your `~/.bashrc`.

```
$ complete -F _complete_alias dotfiles
```

Another way to get completion in bash is adding the following to your `~/.bashrc` (taken from [\[1\]](https://askubuntu.com/a/642778)):

```
source /usr/share/bash-completion/completions/git
__git_complete dotfiles __git_main
```

> **Tip:** To avoid accidentally committing confidential information, see [Git#Filtering confidential information](Git.md#filtering-confidential-information).

## Host-specific configuration

A common problem with synchronizing dotfiles across various machines is host-specific configuration.

With [Git](Git.md) this can be solved by maintaining a master branch for all shared configuration, while each individual machine has a machine-specific branch checked out. Host-specific configuration can be committed to the machine-specific branch; when shared configuration is modified in the master branch, the per-machine branches need to be rebased on top of the updated master.

In configuration scripts like [shell configuration files](Command-line_shell.md#configuration-files) conditional logic can be used. For example, [Bash](Bash.md) scripts (i.e. `.bashrc`) can apply different configuration depending on the machine name (or type, custom variable, etc.):

```
if [[ "$(hostname)" == "archlaptop" ]]; then
    # laptop specific commands here
else
    # desktop or server machine commands
fi
```

Similar can also be achieved with [.Xresources](X_resources.md).[\[2\]](https://jnrowe.github.io/articles/tips/Sharing_Xresources_between_systems.html)

If you find rebasing Git branches too cumbersome, you may want to use a [tool](Dotfiles.md#tools) that supports *file grouping*, or if even greater flexibility is desired, a tool that does *processing*.

## Tools

- **File grouping**: How configuration files can be grouped to configuration groups (also called profiles or packages).
- **Processing**: Some tools process configuration files to allow them to be customized depending on the host.

| Name | Package | Written in | File grouping | Processing |
|---|---|---|---|---|
| **[dotbot](https://github.com/anishathalye/dotbot)** | [dotbot](https://aur.archlinux.org/packages/dotbot/) (AUR) | Python | configuration file | No |
| **[chezmoi](https://github.com/twpayne/chezmoi)** | [chezmoi](https://archlinux.org/packages/?name=chezmoi) | Go | directory-based | Go templates |
| **[dot-templater](https://github.com/kesslern/dot-templater)** | [dot-templater-git](https://aur.archlinux.org/packages/dot-templater-git/) (AUR) | Rust | directory-based | custom syntax |
| **[toml-bombadil](https://github.com/oknozor/toml-bombadil)** | [toml-bombadil](https://archlinux.org/packages/?name=toml-bombadil) | Rust | configuration file | tera |
| **[dotdrop](https://github.com/deadc0de6/dotdrop)** | [dotdrop](https://aur.archlinux.org/packages/dotdrop/) (AUR) | Python | configuration file | Jinja2 |
| **[dotfiles](https://github.com/jbernard/dotfiles)** | [dotfiles](https://aur.archlinux.org/packages/dotfiles/) (AUR) | Python | [No](https://github.com/jbernard/dotfiles/pull/24) | No |
| **[dotter](https://github.com/SuperCuber/dotter)** | [dotter-rs](https://aur.archlinux.org/packages/dotter-rs/) (AUR) | Rust | configuration file | Handlebars |
| **[dt-cli](https://dt.cli.rs)** | [dt-cli](https://aur.archlinux.org/packages/dt-cli/) (AUR) | Rust | configuration file | Handlebars |
| **[GNU Stow](https://www.gnu.org/software/stow/)** | [stow](https://archlinux.org/packages/?name=stow) | Perl | directory-based[\[3\]](https://brandon.invergo.net/news/2012-05-26-using-gnu-stow-to-manage-your-dotfiles.html) | No |
| **[Mackup](https://github.com/lra/mackup)** | [mackup](https://aur.archlinux.org/packages/mackup/) (AUR) | Python | automatic per application | No |
| **[mir.qualia](https://github.com/darkfeline/mir.qualia)** | [mir.qualia](https://aur.archlinux.org/packages/mir.qualia/) (AUR) | Python | No | custom blocks |
| **[rcm](https://github.com/thoughtbot/rcm)** | [rcm](https://aur.archlinux.org/packages/rcm/) (AUR) | Shell | directory-based (by host or tag) | No |
| **[yas-bdsm](https://github.com/sebastiancarlos/yas-bdsm)** | – | Shell | directory-based | No |
| **[dotbackup](https://github.com/jaxvanyang/dotbackup.rs)** | [dotbackup](https://aur.archlinux.org/packages/dotbackup/) (AUR) | Rust | configuration file | Shell script |
| **[Nix home-manager](https://github.com/nix-community/home-manager)** | – | Nix | flexible (configured in Nix language) | flexible (configured in Nix language) |

### Tools wrapping Git

If you are uncomfortable with [Git](Git.md), you may want to use one of these tools, which abstract the version control system away (more or less).

| Name | Package | Written in | File grouping | Processing |
|---|---|---|---|---|
| **[dotbare](https://github.com/kazhala/dotbare)** | [dotbare](https://aur.archlinux.org/packages/dotbare/) (AUR) | Shell ([fzf](https://archlinux.org/packages/?name=fzf)) | repository-wise | No |
| **[dotgit](https://github.com/kobus-v-schoor/dotgit)** | [dotgit](https://aur.archlinux.org/packages/dotgit/) (AUR) | Python | filename-based | No |
| **[homeshick](https://github.com/andsens/homeshick)** | [homeshick-git](https://aur.archlinux.org/packages/homeshick-git/) (AUR) | Bash | repository-wise | No |
| **[homesick](https://github.com/technicalpickles/homesick)** | – | Ruby | repository-wise | No |
| **[Pearl](https://github.com/pearl-core/pearl)** | [pearl-git](https://aur.archlinux.org/packages/pearl-git/) (AUR) | Python | repository-wise | No |
| **[vcsh](https://github.com/RichiH/vcsh)** | [vcsh](https://archlinux.org/packages/?name=vcsh) | Shell | repository-wise | No |
| **[yadm](https://yadm.io) (1)** | [yadm](https://archlinux.org/packages/?name=yadm) | Shell | filename-based<br>(by class/OS/distro/hostname/user)[\[4\]](https://yadm.io/docs/alternates) | Built-in templates/Jinja2/ESH[\[5\]](https://yadm.io/docs/templates)<br>(optional) |
| **[dfm](https://github.com/justone/dotfiles)** | [dfm](https://aur.archlinux.org/packages/dfm/) (AUR) | Perl | repository-wise | No |

1. Supports encryption of confidential files with [GPG](GnuPG.md) or OpenSSL. [\[6\]](https://yadm.io/docs/encryption)

## User repositories

> **Note:** This table is used as a reference/examples of dotfiles, if you are submitting your dotfiles to the table, please ensure they are kept clean, commented and up to date.

> **Warning:** These dotfiles have not been verified by any of the Arch Linux staff, use at your own risk.

| Author | Shell (Shell framework) | WM / DE | Editor | Terminal | Multiplexer | Audio | Monitor | Mail | IRC | File Manager | RSS reader |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **[adamperkowski](https://github.com/adamperkowski/dwm)** | [Zsh](Zsh.md) | [dwm](Dwm.md) | [Neovim](Neovim.md) | [st](St.md) | [tmux](Tmux.md) | [mpv](Mpv.md) | custom |  | [WeeChat](WeeChat.md) |  |  |
| **[ananthu](https://github.com/ananthu-sk/dotfiles_bspwm)** | [Zsh](Zsh.md) | [bspwm](Bspwm.md) | [Neovim](Neovim.md) | [Alacritty](Alacritty.md) |  | [mpv](Mpv.md) | htop, [Polybar](Polybar.md) | [neomutt](Mutt.md) | [WeeChat](WeeChat.md) | [ranger](Ranger.md) |  |
| **[ayekat](https://github.com/ayekat/localdir)** | [Zsh](Zsh.md) | karuiwm | [Vim](Vim.md) | [rxvt-unicode](Rxvt-unicode.md) | [tmux](Tmux.md) | [ncmpcpp](Ncmpcpp.md) / [mpd](Music_Player_Daemon.md) | karuibar | [mutt](Mutt.md) | [Irssi](Irssi.md) |  |  |
| **[bachoseven](https://github.com/BachoSeven/dotfiles)** | [Zsh](Zsh.md) | [dwm](https://github.com/BachoSeven/dwm) | [Neovim](Neovim.md) | [st](https://github.com/BachoSeven/st) | [tmux](Tmux.md) | [ncmpcpp](Ncmpcpp.md) | bottom | [neomutt](Mutt.md) | [WeeChat](WeeChat.md) | [Lf](Lf.md) | [Newsboat](Newsboat.md) |
| **[bamos](https://github.com/bamos/dotfiles)** | [Zsh](Zsh.md) | [i3](I3.md) / [xmonad](Xmonad.md) | [Vim](Vim.md) / [Emacs](Emacs.md) | [rxvt-unicode](Rxvt-unicode.md) | [tmux](Tmux.md) | [mpv](Mpv.md) / [cmus](Cmus.md) | [conky](Conky.md) / [xmobar](Xmobar.md) | [mutt](Mutt.md) | ERC |  |  |
| **[brisbin33](https://github.com/pbrisbin/dotfiles)** | [zsh](https://github.com/pbrisbin/oh-my-zsh) | [xmonad](https://github.com/pbrisbin/xmonad-config) | [vim](https://github.com/pbrisbin/vim-config) | [rxvt-unicode](Rxvt-unicode.md) | [GNU Screen](GNU_Screen.md) |  | dzen | [mutt](https://github.com/pbrisbin/mutt-config) | [irssi](https://github.com/pbrisbin/irssi-config) |  |  |
| **[christian-heusel](https://github.com/christian-heusel/dotfiles)** | [Zsh](Zsh.md) | [i3](I3.md) | [Neovim](Neovim.md) | [st](St.md) / [Terminator](Terminator.md) | byobu / [tmux](Tmux.md) |  | htop | [neomutt](Mutt.md) / [Thunderbird](Thunderbird.md) | [WeeChat](WeeChat.md) | [Nemo](Nemo.md) / [ranger](Ranger.md) |  |
| **[CuterThanYou](https://github.com/CuterThanYou/dotfiles)** | [Zsh](Zsh.md) | [i3](I3.md) / [Hyprland](Hyprland.md) | [Neovim](Neovim.md) | [Alacritty](Alacritty.md) / [Foot](Foot.md) |  | [mpv](Mpv.md) | [Polybar](Polybar.md) / Yambar |  |  | [Lf](Lf.md) / [Thunar](Thunar.md) | [Newsboat](Newsboat.md) |
| **[dikiaap](https://github.com/dikiaap/dotfiles)** | [Zsh](Zsh.md) | [i3](I3.md)-gaps | [Neovim](Neovim.md) | [Alacritty](Alacritty.md) | [tmux](Tmux.md) |  | i3blocks |  |  | [nnn](Nnn.md) |  |
| **[Earnestly](https://github.com/Earnestly/dotfiles)** | [Zsh](Zsh.md) | [i3](I3.md) / orbment | [Vim](Vim.md) / [Emacs](Emacs.md) | [termite](Termite.md) | [tmux](Tmux.md) | [mpd](Music_Player_Daemon.md) | [conky](Conky.md) | [mutt](Mutt.md) | [WeeChat](WeeChat.md) |  |  |
| **[egnrse](https://github.com/egnrse/configs)** | [Zsh](Zsh.md) / [Bash](Bash.md) | [Hyprland](Hyprland.md) | [Neovim](Neovim.md) | [Alacritty](Alacritty.md) |  | [VLC](VLC_media_player.md) | bottom / mission-center |  |  | [Dolphin](Dolphin.md) |  |
| **[ErikBjare](https://github.com/ErikBjare/dotfiles)** | [Zsh](Zsh.md) | [xmonad](Xmonad.md) / [Xfce4](Xfce.md) | [Vim](Vim.md) | [Terminator](Terminator.md) | [tmux](Tmux.md) |  | xfce4-panel |  | [WeeChat](WeeChat.md) |  |  |
| **[erikw](https://github.com/erikw/dotfiles)** | [Zsh](Zsh.md) / [Bash](Bash.md) | [dwm](Dwm.md) / [macOS](Mac.md) | [Neovim](Neovim.md) | urxvtc | [tmux](Tmux.md) | [mpd](Music_Player_Daemon.md) |  | [mutt](Mutt.md) | [Irssi](Irssi.md) |  |  |
| **[filiparag](https://github.com/filiparag/dotfiles)** | [fish](Fish.md) | [bspwm](Bspwm.md) | [Vim](Vim.md) | [Alacritty](Alacritty.md) | [tmux](Tmux.md) | [mpv](Mpv.md) / playerctl | htop, [Polybar](Polybar.md) | [mail-notification](https://www.nongnu.org/mailnotify/) |  | [PCManFM](PCManFM.md) |  |
| **[Freed-Wu](https://github.com/Freed-Wu/Freed-Wu)** | [Zsh](Zsh.md) | [openbox](Openbox.md) | [Neovim](Neovim.md) | [wezterm](List_of_applications/Utilities/terminal.md#terminal-emulators) | [tmux](Tmux.md) | [cmus](Cmus.md) | bottom | [neomutt](Mutt.md) | [WeeChat](WeeChat.md) | [Neovim](Neovim.md) | [Newsboat](Newsboat.md) |
| **[graysky](https://github.com/graysky2/configs/tree/master/dotfiles)** | [Zsh](Zsh.md) | [Xfce](Xfce.md) | [Vim](Vim.md) | terminal |  | [ncmpcpp](Ncmpcpp.md) | custom | [Thunderbird](Thunderbird.md) |  |  |  |
| **[insanum](https://github.com/insanum/dotfiles)** | [Bash](Bash.md) | [Herbstluftwm](Herbstluftwm.md) | [Vim](Vim.md) | evilvte | [tmux](Tmux.md) |  | dzen | mutt-kz |  |  |  |
| **[isti115](https://github.com/isti115/dotfiles)** | [pwsh](https://github.com/Isti115/dotfiles/blob/master/.config/powershell/Microsoft.PowerShell_profile.ps1) | [sway](https://github.com/Isti115/dotfiles/blob/master/.config/sway/config) | [neovim](https://github.com/Isti115/dotfiles/tree/master/.config/nvim) | [alacritty](https://github.com/Isti115/dotfiles/blob/master/.config/alacritty/alacritty.yml) | [tmux](Tmux.md) | [mpv](https://github.com/Isti115/dotfiles/tree/master/.config/mpv) / playerctl | [waybar](https://github.com/Isti115/dotfiles/tree/master/.config/waybar) / htop / ytop |  |  | [ranger](https://github.com/Isti115/dotfiles/tree/master/.config/ranger) |  |
| **[itsme](https://github.com/its-me/dotfiles)** | [Zsh](Zsh.md) | [Niri](Niri.md) | [Helix](Helix.md) | [kitty](Kitty.md) | [tmux](Tmux.md) | [mpv](Mpv.md) | [ironbar](https://github.com/JakeStanger/ironbar) |  |  | [yazi](https://github.com/sxyazi/yazi) |  |
| **[jasonwryan](https://hg.sr.ht/~jasonwryan/shiv)** | [Bash](Bash.md) / [Zsh](Zsh.md) | [dwm](Dwm.md) | [Vim](Vim.md) | [rxvt-unicode](Rxvt-unicode.md) | [tmux](Tmux.md) | [ncmpcpp](Ncmpcpp.md) | custom | [mutt](Mutt.md) | [Irssi](Irssi.md) |  |  |
| **[jdevlieghere](https://github.com/JDevlieghere/dotfiles/)** | [Zsh](Zsh.md) | [xmonad](Xmonad.md) | [Vim](Vim.md) | terminal | [tmux](Tmux.md) |  | htop | [mutt](Mutt.md) | [WeeChat](WeeChat.md) |  |  |
| **[jelly](https://github.com/jelly/Dotfiles)** | [Zsh](Zsh.md) | [i3](I3.md) | [Vim](Vim.md) | [termite](Termite.md) | [tmux](Tmux.md) | [ncmpcpp](Ncmpcpp.md) |  | mutt-kz-git | [WeeChat](WeeChat.md) |  |  |
| **[jl2](https://gitlab.com/jlo62/dotties)** | [Zsh](Zsh.md) | swayfx | geany | [foot](Foot.md) |  |  | mission-center / eww (bar) |  | srain | [Thunar](Thunar.md) |  |
| **[karras](https://github.com/karras/dotfiles)** | [Zsh](Zsh.md) | Wayfire | [Neovim](Neovim.md) | [Terminator](Terminator.md) |  |  | [Waybar](Waybar.md) |  |  |  |  |
| **[MarkusZoppelt](https://github.com/markuszoppelt/dotfiles)** | [Zsh](Zsh.md) | [GNOME](GNOME.md) | [Neovim](Neovim.md) | [Alacritty](Alacritty.md) | [tmux](Tmux.md) |  |  |  |  |  |  |
| **[maximbaz](https://github.com/maximbaz/dotfiles)** | [Zsh](Zsh.md) | [Sway](Sway.md) | [kakoune](Kakoune.md) | [kitty](Kitty.md) |  |  | [Waybar](Waybar.md) | [neomutt](Mutt.md) |  | [nnn](Nnn.md) |  |
| **[neersighted](https://github.com/neersighted/dotfiles)** | [fish](Fish.md) | [i3](I3.md) | [Neovim](Neovim.md) | [Alacritty](Alacritty.md) | [tmux](Tmux.md) | [ncmpcpp](Ncmpcpp.md) |  |  |  |  |  |
| **[nimaipatel](https://github.com/nimaipatel/dotfiles)** | [fish](Fish.md) | [awesome](Awesome.md) | [Neovim](Neovim.md) | [Alacritty](Alacritty.md) |  | [ncmpcpp](Ncmpcpp.md) |  |  |  |  |  |
| **[oibind](https://github.com/oibind/dotfiles)** | [fish](Fish.md) | [awesome](Awesome.md) | [Neovim](Neovim.md) | [st](St.md) | [tmux](Tmux.md) |  | htop-vim |  | [WeeChat](WeeChat.md) | [Lf](Lf.md) |  |
| **[orhun](https://github.com/orhun/dotfiles)** | [Bash](Bash.md) | [i3](I3.md)-gaps | [Neovim](Neovim.md) | [Alacritty](Alacritty.md) |  |  | i3status |  | [WeeChat](WeeChat.md) | tere |  |
| **[patri9ck](https://github.com/patri9ck/dotfiles)** | [Zsh](Zsh.md) | [bspwm](Bspwm.md) | [Vim](Vim.md) | [kitty](Kitty.md) |  |  |  |  |  | [Thunar](Thunar.md) |  |
| **[peterzuger](https://gitlab.com/peterzuger/dotfiles)** | [Zsh](Zsh.md) | [i3](I3.md)-gaps | [Emacs](Emacs.md) | [rxvt-unicode](Rxvt-unicode.md) | [GNU Screen](GNU_Screen.md) | [MOC](MOC.md) | htop |  |  |  |  |
| **[polyzen](https://gitlab.com/polyzen/dotfiles)** | [Zsh](Zsh.md) | [i3](I3.md) | [Neovim](Neovim.md) | [Alacritty](Alacritty.md) | [tmux](Tmux.md) | [mpv](Mpv.md) | i3status / htop | himalaya |  | [ranger](Ranger.md) | [Newsboat](Newsboat.md) |
| **[potamides](https://github.com/potamides/dotfiles)** | [Bash](Bash.md) | [awesome](Awesome.md) | [Neovim](Neovim.md) | [termite](Termite.md) | [tmux](Tmux.md) | [ncmpcpp](Ncmpcpp.md) | [conky](Conky.md) / htop | [mutt](Mutt.md) | [WeeChat](WeeChat.md) | [ranger](Ranger.md) |  |
| **[sistematico](https://github.com/sistematico/majestic)** | [Zsh](Zsh.md) / [fish](Fish.md) / [Bash](Bash.md) | [i3-gaps](https://github.com/Airblader/i3) | [Vim](Vim.md) / [nano](Nano.md) | [termite](Termite.md) | [tmux](Tmux.md) | [ncmpcpp](Ncmpcpp.md) | [Polybar](Polybar.md) | [mutt](Mutt.md) | [WeeChat](WeeChat.md) |  |  |
| **[thecashewtrader](https://git.sr.ht/~thecashewtrader/dotfiles)** | Eshell | [EXWM](EXWM.md) | [Emacs](Emacs.md) | Emacs (VTerm) | [Emacs](Emacs.md) | Bongo | htop | mu4e | ERC | Dired | Elfeed |
| **[thiagowfx](https://github.com/thiagowfx/.dotfiles)** | [Bash](Bash.md) / [Zsh](Zsh.md) | [i3](I3.md) | [Vim](Vim.md) | [Alacritty](Alacritty.md) | [tmux](Tmux.md) | playerctl | i3status |  |  | [ranger](Ranger.md) |  |
| **[tplasdio](https://codeberg.org/tplasdio/dotfiles)** | [bash (ble.sh)](https://codeberg.org/tplasdio/bash-config) | [awesome](https://codeberg.org/tplasdio/awesomewm-config) | [neovim](https://codeberg.org/tplasdio/neovim-config) | [alacritty](https://codeberg.org/tplasdio/dotfiles/src/branch/main/.config/alacritty/alacritty.yml) | [tmux](https://codeberg.org/tplasdio/dotfiles/src/branch/main/.config/byobu/.tmux.conf) | [mpv](https://codeberg.org/tplasdio/mpv-config), mpvs | htop | [neomutt](Mutt.md) | [WeeChat](WeeChat.md) | [lf](https://codeberg.org/tplasdio/lf-config) |  |
| **[tuurep](https://github.com/tuurep/dotfiles)** | [Zsh](Zsh.md) | [openbox](Openbox.md) | [Neovim](Neovim.md) | [Alacritty](Alacritty.md) |  |  | [Polybar](Polybar.md) |  |  |  |  |
| **[unrealapex](https://git.sr.ht/~unrealapex/dotfiles)** | [Zsh](Zsh.md) | [dwm](Dwm.md) | [Neovim](Neovim.md) | [st](St.md) |  | [ncmpcpp](Ncmpcpp.md) | htop | [neomutt](Mutt.md) | [Irssi](Irssi.md) | fff | [Newsboat](Newsboat.md) |
| **[w0ng](https://github.com/w0ng/dotfiles)** | [Zsh](Zsh.md) | [dwm](Dwm.md) | [Vim](Vim.md) | [rxvt-unicode](Rxvt-unicode.md) | [tmux](Tmux.md) | [ncmpcpp](Ncmpcpp.md) | custom | [mutt](Mutt.md) | [Irssi](Irssi.md) |  |  |
| **[whitelynx](https://github.com/whitelynx/dotfiles)** | [fish](Fish.md) | [i3](I3.md) | [Neovim](Neovim.md) | [kitty](Kitty.md) |  |  | i3pystatus |  |  |  |  |
| **[whynothugo](https://git.sr.ht/~whynothugo/dotfiles)** | [Zsh](Zsh.md) | [Sway](Sway.md) | [Neovim](Neovim.md) | [Alacritty](Alacritty.md) |  | [mpv](Mpv.md) | [Waybar](Waybar.md) / top | [neomutt](Mutt.md) |  | [Nemo](Nemo.md) |  |

## See also

- [dotfiles.github.io](https://dotfiles.github.io/)
- [gregswiki:DotFiles](https://mywiki.wooledge.org/DotFiles)
- [terminal.sexy](https://terminal.sexy/) — Terminal color scheme designer
- [XMonad Config Archive](https://wiki.haskell.org/Xmonad/Config_archive)
