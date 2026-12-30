---
title: "fish"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Fish"
license: "MIT"
updated: "2026-10-26"
revision: 35261
categories: ["Shell"]
---

# fish

fish, the [Friendly Interactive Shell](https://fishshell.com/), is a [command shell](Command_Shell.md) designed around user-friendliness.

## Installation

### NixOS System Installation

To install fish for a user on a regular nixos system:

`/etc/nixos/configuration.nix`
```nix
  programs.fish.enable = true;
  users.extraUsers.myuser = {
    ...
    shell = pkgs.fish;
  };
```

Replace `myuser` with the appropriate username.

> **Warning:** [As noted in the fish documentation](https://fishshell.com/docs/current/index.html#default-shell), using fish as your \*login\* shell (via `/etc/passwd`) may cause issues, particularly for the `root` user, because fish is not POSIX compliant. While using fish as the default shell for regular users is generaly safe, caution is still advised. See [#Setting fish as the default shell](Fish.md#setting-fish-as-the-default-shell) for recommendations and mitigations.

### Home Manager

For a user-specific installation managed by [Home Manager](Home_Manager.md), use the following configuration:

`home.nix`
```nix
home-manager.users.myuser = {
  programs.fish.enable = true;
};
```

Replace `myuser` with the appropriate username.

You can enable the fish shell and manage fish configuration and plugins with Home Manager, but to enable vendor fish completions provided by Nixpkgs you will also want to enable the fish shell:

`/etc/nixos/configuration.nix`
```nix
  programs.fish.enable = true;
```

## Configuration

Available fish plugins packaged in Nixpkgs can be found via the [fishPlugins package set](https://search.nixos.org/packages?query=fishPlugins).

### NixOS System Configuration

To enable fish plugins system-wide, add your preferred plugins to \`environment.systemPackages\`:

`/etc/nixos/configuration.nix`
```nix
  programs.fish = {
    enable = true;
    interactiveShellInit = ''
      set fish_greeting # Disable greeting
    '';
  };

  environment.systemPackages = with pkgs; [
    ...
    fishPlugins.done
    fishPlugins.fzf-fish
    fishPlugins.forgit
    fishPlugins.hydro
    fzf
    fishPlugins.grc
    grc
    # Use 3rd-party fish plugins manually packaged.
    (pkgs.callPackage ../fish-colored-man.nix { inherit (pkgs.fishPlugins) buildFishPlugin; } )
  ];
```

Example of a file containing the definition of a fish plugin.

`/etc/nixos/fish-colored-man.nix`
```nix
{
  lib,
  buildFishPlugin,
  fetchFromGitHub,
}:
buildFishPlugin {
  pname = "fish-colored-man";
  version = "0-unstable-20240416";
  src = fetchFromGitHub {
    owner = "decors";
    repo = "fish-colored-man";
    rev = "1ad8fff696d48c8bf173aa98f9dff39d7916de0e";
    hash = "sha256-uoZ4eSFbZlsRfISIkJQp24qPUNqxeD0JbRb/gVdRYlA=";
  };
}
```

For a full list of fish module options, refer to [programs.fish](https://search.nixos.org/options?query=programs.fish).

### Home Manager

An example configuration in Home Manager for adding plugins and changing options could look like this:

`home.nix`
```nix
home-manager.users.myuser = {
  programs.fish = {
    enable = true;
    interactiveShellInit = ''
      set fish_greeting # Disable greeting
    '';
    plugins = [
      # Enable a plugin (here grc for colorized command output) from nixpkgs
      { name = "grc"; src = pkgs.fishPlugins.grc.src; }
      # Manually packaging and enable a plugin
      {
        name = "z";
        src = pkgs.fetchFromGitHub {
          owner = "jethrokuan";
          repo = "z";
          rev = "e0e1b9dfdba362f8ab1ae8c1afc7ccf62b89f7eb";
          sha256 = "0dbnir6jbwjpjalz14snzd3cgdysgcs3raznsijd6savad3qhijc";
        };
      }
    ];
  };
};
```

For the full list of available home-manager options for fish, refer to the [module source](https://github.com/nix-community/home-manager/blob/master/modules/programs/fish.nix).

## Tips and tricks

### Setting fish as the default shell

It is possible to set fish as the interactive non-login shell for your terminal emulator without setting it as the login shell (the one in `/etc/passwd`).

As this is usually a user-wise setting, to configure the terminal emulator you will need to either modify its config file, or use [Home Manager](Home_Manager.md).

#### Setting fish as default for Kitty

Using [Home Manager](Home_Manager.md):

`home.nix`
```nix
programs.kitty = {
    enable = true;
    shellIntegration.enableFishIntegration = true;
    settings = {
      shell = "fish";
    };
  };
```

Note: the `shellIntegration.enableFishIntegration = true;` is not required for setting fish as default, but provides other useful quality-of-life features, see <https://sw.kovidgoyal.net/kitty/shell-integration/>.

For use without home-manager, refer to <https://sw.kovidgoyal.net/kitty/conf/#opt-kitty.shell> and <https://sw.kovidgoyal.net/kitty/conf/#opt-kitty.shell_integration>.

**Setting fish as default for Gnome Console**

Using [Home Manager](Home_Manager.md):

`home.nix`
```nix
home-manager.users.myuser = {
    dconf = {
        enable = true;
        settings."org/gnome/Console" = {
            shell = [ "fish" ];
        };
    };
};
```

### Setting fish as the login shell

Using fish as the the login shell can cause compatibility issues. For example, certain recovery environments such as systemd's emergency mode to be completely broken when fish was set as the login shell. ArchWiki presents an [alternative solution](https://wiki.archlinux.org/title/Fish#Modify_.bashrc_to_drop_into_fish), keeping bash as the system shell but having it exec fish when run interactively.

Do note that even the following code is not full-proof, and should only be used with a thorough understanding. Prefer Setting fish as the default shell.

Here is one solution, which launches fish unless the parent process is already fish:

`/etc/nixos/configuration.nix`
```nix
programs.bash = {
  interactiveShellInit = ''
    # "check if parent process is not fish" && "make nested shells work properly" && "no `bash -c`
    if grep -qv fish /proc/$PPID/comm && [[ $SHLVL == [12] ]] && [[ -z ''${BASH_EXECUTION_STRING} ]]; then
        # set $SHELL for better integration with programs like nix shell, tmux, etc.
        SHELL=${pkgs.fish}/bin/fish exec fish
    fi
  '';
};
```

For a more detailed explanation, please see the [aforementioned ArchWiki page](https://wiki.archlinux.org/title/Fish#Modify_.bashrc_to_drop_into_fish).

If you are using Lix, you can change the grep condition to `"fish\|nix-shell"` so the `nix-shell` command still works, this is necessary since Lix forks before spawning the shell process so the parent process ends up being nix-shell and not fish.[^1]

↵If you still want to set fish as the login shell, see [Command Shell#Changing the default shell](Command_Shell.md#changing-the-default-shell).

#### Running fish interactively with zsh as system shell on darwin

> **This article or section is outdated as of May 14, 2026.** I've updated the interactiveShellInit snippet that this section refers to. Either the following paragraph should be reworded or the provided zsh config be modified. For more context, please see my corresponding [edit](https://wiki.nixos.org/w/index.php?title=Fish&oldid=31760) and the linked talk page.

Zsh users on darwin will need to use a modified version of the above snippet. As written, it presents two incompatibilities. First, being BSD-derived, MacOS's `ps` command accepts different options. Second, this is a script intended for bash, not zsh. MacOS uses zsh as its default shell.

```nix
programs.zsh = {
  initExtra = ''
    if [[ $(ps -o command= -p "$PPID" | awk '{print $1}') != 'fish' ]]
    then
        exec fish -l
    fi
  ''
};
```

### Disable man page generation

Some users suffer from slow build due to fish enabling \`documentation.man.generateCaches\`. You may force false.

```
documentation.man.generateCaches = false;
```

For home-manager users, man cache needs to be disabled in programs

```
programs.man.generateCaches = false;
```

### Show that you are in a nix-shell

Add this to the `fish_prompt` function (usually placed in `~/.config/fish/functions/fish_prompt.fish`):

```fish
set -l nix_shell_info (
  if test -n "$IN_NIX_SHELL"
    echo -n "<nix-shell> "
  end
)
```

> **Note:** This won't work with the new `nix shell` command, as it doesn't set `IN_NIX_SHELL` variable. You can instead check if `$SHLVL` is `> 1`, or check if `$PATH` contains paths from `/nix/store` (which get added at the beginning of the `$PATH` when you enter nix shell). See <https://github.com/NixOS/nix/issues/6677> for more context and workarounds.

and `$nix_shell_info` to the echo in that function, e.g.:

```fish
echo -n -s "$nix_shell_info ~>"
```

Now your prompt looks like this:

- outside: `~>`
- inside: `<nix-shell> ~>`

You can directly start nix-shell in fish with `nix-shell --run fish`.

### Environments

Here are some examples of helper functions that put you in a nix-shell with the given packages installed.

You can either put these in `programs.fish.functions` with home-manager or in `~/.config/fish/functions/fish_prompt.fish` without.

#### haskellEnv

```fish
function haskellEnv
  nix-shell -p "haskellPackages.ghcWithPackages (pkgs: with pkgs; [ $argv ])"
end
```

```
# Invocation: haskellEnv package1 packages2 .. packageN
```

#### pythonEnv

```fish
function pythonEnv --description 'start a nix-shell with the given python packages' --argument pythonVersion
  if set -q argv[2]
    set argv $argv[2..-1]
  end

  for el in $argv
    set ppkgs $ppkgs "python"$pythonVersion"Packages.$el"
  end

  nix-shell -p $ppkgs
end

# Invocation: pythonEnv 3 package1 package2 .. packageN
# or:         pythonEnv 2 ..
```

## See also

- [Command Shell](Command_Shell.md)

[^1]: <https://git.lix.systems/lix-project/lix/issues/1131#issuecomment-18341>
