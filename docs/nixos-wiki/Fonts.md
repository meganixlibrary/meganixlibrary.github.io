---
title: "Fonts"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Fonts"
license: "MIT"
updated: "2026-11-11"
revision: 35402
categories: ["Configuration", "Desktop", "Fonts"]
---

# Fonts

NixOS handles fonts like it handles many different parts of the system: they are not in an environment unless explicitly marked to be part of it. This guide covers the installation, configuration and troubleshooting of fonts.

## Installing fonts on NixOS

NixOS has many font packages available, and you can easily search for your favorites on the [NixOS packages site](https://search.nixos.org/packages).

Despite looking like normal packages, simply adding these font packages to your `environment.systemPackages` won't make the fonts accessible to applications. To achieve that, put these packages in the [`fonts.packages`](https://search.nixos.org/options?channel=unstable&show=fonts.packages&from=0&size=50&sort=relevance&type=packages&query=fonts.packages) NixOS options list instead.

*For example:*

`/etc/nixos/configuration.nix`
```nix
fonts.packages = with pkgs; [
  noto-fonts
  noto-fonts-cjk-sans
  noto-fonts-color-emoji
  liberation_ttf
  fira-code
  fira-code-symbols
  mplus-outline-fonts.githubRelease
  dina-font
  proggyfonts
];
```

> **Note:** Be aware that sometimes font names and packages name differ and there is no universal convention in NixOS. See: [Guidelines for font packaging](https://discourse.nixos.org/t/guidelines-on-packaging-fonts/7683/2)

### Shorthands for fonts

- `fonts.enableDefaultPackages`: when set to `true`, causes some "basic" fonts to be installed for reasonable Unicode coverage. Set to `true` if you are unsure about what languages you might end up reading.
- `fonts.enableGhostscriptFonts`: affects the `ghostscript` package. Ghostscript packages some URW fonts for the standard PostScript typefaces. If `true`, these fonts will be visible to GUI applications. You could set it to `true` if you want these fonts, but `gyre-fonts` (part of `fonts.enableDefaultPackages`) might be higher-quality depending on your judgement.

### Using fonts from TexLive

You can make use of all TeX/LaTeX fonts from CTAN and [TexLive](TexLive.md) by passing the `fonts` attribute of your TexLive package to `fonts.package`:

`/etc/nixos/configuration.nix`
```nix
{ pkgs, ... }:
let
  mytex =
    pkgs.texliveConTeXt.withPackages
      (ps: with ps; [
        fandol
        libertinus-fonts
      ]);
in {
  fonts.packages = builtins.attrValues {
    inherit (pkgs)
      dejavu_fonts
      noto-fonts-cjk-serif
      noto-fonts-cjk-sans
      julia-mono;
  } ++ [ mytex.fonts ];
}
```

### Installing `nerdfonts`

Individual Nerd Fonts can be installed like so:

`/etc/nixos/configuration.nix`
```nix
fonts.packages = with pkgs; [
  nerd-fonts.fira-code
  nerd-fonts.droid-sans-mono
];
```

The available Nerd Font subpackages can be listed by searching for [`nerd-fonts.*`](https://search.nixos.org/packages?show=nerd-fonts.*) on the [NixOS Package Search](Searching_packages.md) or by running the following command:

```console
$ nix-instantiate --eval --expr "with (import <nixpkgs> {}); lib.attrNames (lib.filterAttrs (_: lib.isDerivation) nerd-fonts)"
```

#### Installing all `nerdfonts`

Installing all fonts from the [Nerd Fonts repository](https://www.nerdfonts.com/) is as simple as adding all of the individual packages to the NixOS configuration. The following line will do exactly that, by searching for all derivations under the `nerd-font` attribute:

`/etc/nixos/configuration.nix`
```nix
{
  fonts.packages = builtins.filter lib.attrsets.isDerivation (builtins.attrValues pkgs.nerd-fonts);
}

# or if you already have fonts.packages set

{
  fonts.packages = [
     # ... some fonts
  ]
  ++ builtins.filter lib.attrsets.isDerivation (builtins.attrValues pkgs.nerd-fonts);
}
```

### Patching nerdfonts into fonts

Not all fonts have Nerd Fonts variants, thankfully you can easily patch them in yourself.

`/etc/nixos/configuration.nix`
```nix
(pkgs.scientifica.overrideAttrs (o: {
  nativeBuildInputs = [ pkgs.nerd-font-patcher ];
  postInstall = ''
    mkdir -p $out/share/fonts/truetype/{scientifica,scientifica-nerd}
    mv $out/share/fonts/truetype/*.ttf $out/share/fonts/truetype/scientifica/
    for f in $out/share/fonts/truetype/scientifica/*.ttf; do
      nerd-font-patcher --complete --outputdir $out/share/fonts/truetype/scientifica-nerd/ $f
    done
  '';
}))
```

### Let Fontconfig know the fonts within your Nix profile

Nix inserts its user profile path into `$XDG_DATA_DIRS`, which Fontconfig by default doesn't look in. This cause graphical applications like KDE Plasma not able to recognize the fonts installed via `nix-env` or `nix profile`.

To solve this, add the file `100-nix.conf` to your Fontconfig user configuration directory (usually `$XDG_CONFIG_HOME/fontconfig/conf.d`):

```xml
<?xml version="1.0"?>
<!DOCTYPE fontconfig SYSTEM "urn:fontconfig:fonts.dtd">
<fontconfig>
  <!-- NIX_PROFILE is the path to your Nix profile. See Nix Reference Manual for details. -->
  <dir>NIX_PROFILE/lib/X11/fonts</dir>
  <dir>NIX_PROFILE/share/fonts</dir>
</fontconfig>
```

and run `fc-cache`.

Alternatively, [enable Fontconfig configuration](https://nix-community.github.io/home-manager/options.xhtml#opt-fonts.fontconfig.enable) in your Home Manager configuration.

### Imperative installation of user fonts

This is useful for quick font experiments.

*Example*: Install `SourceCodePro-Regular`.

```console
$ font=$(nix-build --no-out-link '<nixpkgs>' -A source-code-pro)/share/fonts/opentype/SourceCodePro-Regular.otf
$ cp $font ~/.local/share/fonts
$ fc-cache
$ # Verify that the font has been installed
$ fc-list -v | grep -i source
```

### Install fonts in nix-shells

`fonts` is not available as set-valued option in `mkshell` (gives you an error because it tries to coerce an attribute set into a string). Instead, insert the following:[^1]

```nix
{ pkgs ? import <nixpkgs> {} }:
  pkgs.mkShell {
    env.FONTCONFIG_FILE = pkgs.makeFontsConf {
      fontDirectories = [
        # your needed fonts here, e.g.:
        pkgs.font-awesome
        pkgs.atkinson-hyperlegible-next
      ];
      includes = [ ]; # Comment if you want to include fonts installed in NixOS
    };
    packages = with pkgs; [
      # your font-dependent packages, e.g.:
      typst
    ];
  }
```

Then `typst fonts` finds the installed fonts in the nix-shell.

## Configuring fonts

The nixos key [`fonts.fontconfig`](https://search.nixos.org/options?channel=unstable&from=0&size=50&sort=relevance&type=packages&query=fonts.fontconfig) (click to see the full list!) handles the fontconfig options. Some options are nicely wrapped in nix; there's always `localConf` to go straight to the XML.

### Set multiple fonts for different languages

If you want to use other languages alongside English, you may want to set appropriate fonts for each language in your whole OS. For example, a Persian speaker might want to use the [Vazirmatn](https://rastikerdar.github.io/vazirmatn/) font for Persian texts, but [Ubuntu](https://design.ubuntu.com/font/) and Liberation Serif fonts for English texts. Just put these lines into your `configuration.nix`:

`/etc/nixos/configuration.nix`
```nix
#----=[ Fonts ]=----#
fonts = {
  enableDefaultPackages = true;
  packages = with pkgs; [
    ubuntu-classic
    liberation_ttf
    # Persian Font
    vazir-fonts
  ];

  fontconfig = {
    defaultFonts = {
      serif = [  "Liberation Serif" "Vazirmatn" ];
      sansSerif = [ "Ubuntu" "Vazirmatn" ];
      monospace = [ "Ubuntu Mono" ];
    };
  };
};
```

NB:

- This actually just sets the font fallback order so that fontconfig tries using the English font first, then falls back to another font if the character set is not covered. You *usually* want to write the English font *before* the other-language font, because the other-language font might cover Latin characters too, preventing the English font from showing up.
- `defaultFonts` translates to `<prefer>` in the actual fontconfig file. See <https://github.com/NixOS/nixpkgs/blob/nixos-23.11/nixos/modules/config/fonts/fontconfig.nix> for how NixOS does it, and the links below for how fontconfig interpret it.
- Vazirmatn is actually a "sans-serif" font; using it for `serif` is not a good visual match. You might need not one, but two (or if you count monospace, three!) font packages for a language.

### Use custom font substitutions

Sometimes, documents may appear to have bad kerning or hard-to-read letter spacing, due to a bad substitution. For example, Okular may show in the *Document Properties* dialog that it has substituted DejaVu Sans Mono (a sans-serif font) in place of "NewCenturySchlbk". `fc-match NewCenturySchlbk` would display similiar info.

Adding this to your `/etc/nixos/configuration.nix` should prompt it to use the more similar (and nicer) serif *Schola* font instead:

`/etc/nixos/configuration.nix`
```nix
fonts = {
  packages = with pkgs; [ gyre-fonts ];
  fontconfig = {
    localConf = ''
      <match target="pattern">
        <test qual="any" name="family"><string>NewCenturySchlbk</string></test>
        <edit name="family" mode="assign" binding="same"><string>TeX Gyre Schola</string></edit>
      </match>
    '';
  };
};
```

For more information and examples on the xml configuration language:

- <https://www.mankier.com/5/fonts-conf>
- <https://wiki.archlinux.org/index.php/Font_configuration>
- <https://wiki.archlinux.org/index.php/Font_configuration/Examples>

For a list of suitable replacement fonts:

- <https://wiki.archlinux.org/title/Metric-compatible_fonts>

## Troubleshooting

### Indic fonts like Bengali have rendering issues

As of NixOS 26.05, Indic fonts, particularly Bengali, have severe rendering issue due to the fonts NixOS ships by default, coupled with the default fallback fonts upstream \`fontconfig\` defines. This issue has been covered in the following Github issue: [nixos/modules/config/fonts: Bengali fonts have rendering issues with default font packages](https://github.com/NixOS/nixpkgs/issues/578274)

As a workaround, you can add the following to your \`configuration.nix\`:

```nixos
fonts = {
    enableDefaultPackages = false; # Pulls in GNU Freefonts which overrides Noto Sans
    packages = [
      # Install Noto fonts, covers Indic scripts like Bengali
      pkgs.noto-fonts

      # Add any additional fonts you might want
      # pkgs.noto-fonts-cjk-sans
      # pkgs.noto-fonts-cjk-serif
      # pkgs.noto-fonts-color-emoji
      # pkgs.noto-fonts-monochrome-emoji
    ];

    fontconfig = {
        # Overrides to set Noto fonts as the default unless overriden per-appllication
        # also makes fontconfig choose them as default fallbacks

        defaultFonts = {
        serif = [
          "Noto Serif"
          "Noto Serif Bengali" # Or any language(s) you prefer
          # Any additional fonts you might want as fallback/defaults
          # "Noto Serif CJK SC" "Noto Color Emoji"
        ];
        sansSerif = [
          "Noto Sans"
          "Noto Sans Bengali" # Or any language(s) you prefer
          # Any additional fonts you might want as fallback/defaults
          # "Noto Sans CJK SC" "Noto Color Emoji"
        ];
        monospace = [
          "Noto Sans Mono"
          # Any additional fonts you might want as fallback/defaults
          # "Noto Sans Mono CJK SC" "Noto Color Emoji"
        ];
        emoji = [
          # Any additional fonts you might want as fallback/defaults
          # "Noto Color Emoji" "Noto Emoji"
        ];
      };
    };
};
```

### What font names can be used in `fonts.fontconfig.defaultFonts.monospace`?

Those that fontconfig will understand. This can be queried from a font file using `fc-query`.

```console
$ cd /nix/var/nix/profiles/system/sw/share/X11/fonts
$ fc-query DejaVuSans.ttf | grep '^\s\+family:' | cut -d'"' -f2
```

Note that you may need to set `fonts.fontDir.enable = true;` for that X11/fonts directory to exist.

### Adding personal fonts to `~/.fonts` doesn't work

The `~/.fonts` directory is being deprecated upstream[^2]. It already doesn't work in NixOS.

The new preferred location is in `$XDG_DATA_HOME/fonts`, which for most users will resolve to `~/.local/share/fonts`[^3]

### Flatpak applications can't find system fonts

See: [Fixes for non-Nix applications#Flatpak, Distrobox, Appimage and other non-Nix applications can't find system fonts/icons/themes](Fixes_for_non-Nix_applications.md#flatpak-distrobox-appimage-and-other-non-nix-applications-cant-find-system-fontsiconsthemes)

#### Alternative fixes for Flatpak apps

This section documents alternative fixes for Flatpak apps. Note that font cache inside flatpak container may not be recreated after changes to fonts in `/usr/share/fonts`, because font cache seem to be relying on file timestamps that are missing in `/nix/store`.

You can make sure that font directory is bind-mounted properly inside flatpak container by running`flatpak enter <instance> findmnt  | grep /run/host/fonts` or by running `flatpak enter <instance> ls -alh /run/host/fonts` and compare it to `ls -alh /usr/share/fonts`. If everything is mounted properly, but you still do not see fonts in flatpak app - force font cache recreation inside flatpak container: `flatpak run --command=fc-cache <application id> -f -v`

===== Solution 1: Copy fonts to `$HOME/.local/share/fonts` =====Create fonts directory `$HOME/.local/share/fonts` and copy system fonts with option `-L, --dereference`. You will need to repeat this step whenever the fonts change.

```console
$ mkdir $HOME/.local/share/fonts && cp -L /run/current-system/sw/share/X11/fonts/* $HOME/.local/share/fonts/
```

Note: There is no need to grant flatpak applications access to `$HOME/.local/share/fonts`.

Instead, if you do that, some applications (for example, steam) won't work.

> Internals: How it works?
>
> Flatpak applications run in sandboxes. When you start a flatpak application, flatpak builds a rootfs for it with bubblewrap.
>
> With `findmnt --task {PID of flatpak app}` , you can explore the details of its rootfs.
>
> By default, flatpak mounts `$HOME/.local/share/fonts` to `/run/host/user-fonts` in rootfs of an flatpak application.
>
> ```json
> {
>   "target": "/run/host/user-fonts",
>   "source": "/dev/disk/by-uuid/b2e1e6b5-738b-410b-b736-6d5c3dbbe31f[/home/username/.local/share/fonts]",
>   "fstype": "ext4",
>   "options": "ro,nosuid,nodev,relatime"
> }
> ```
>
> Then flatpak application can read fonts from that to display contents correctly.

===== Solution 2: Symlink to system fonts at  `$HOME/.local/share/fonts` =====

> **Note:** this method doesn't work for some flatpak applications (for example, steam)!
>
> Error:
>
> ```console
> $ flatpak run com.valvesoftware.Steam
> bwrap: Can't make symlink at /home/username/.local/share/fonts: File exists
> ```

Create a symlink in `XDG_DATA_HOME/fonts` pointing to `/run/current-system/sw/share/X11/fonts`, e. g.

```console
$ mkdir $HOME/.local/share/fonts && ln -s /run/current-system/sw/share/X11/fonts ~/.local/share/fonts/
```

Now you have two options.

====== Option 1: Allow access to the fonts folder and `/nix/store` ======By using the Flatpak CLI or the Flatseal Flatpak make the following directory available to all Flatpaks `$HOME/.local/share/fonts` and `$HOME/.icons` the appropriate commands for this are:

```console
$ flatpak --user override --filesystem=$HOME/.local/share/fonts:ro
$ flatpak --user override --filesystem=$HOME/.icons:ro
```

And, because `~/.local/share/fonts` is linked to `/run/current-system/sw/share/X11/fonts`, which in turn is linked to content in `/nix/store`. You need to grant flatpak applications access to the `/nix/store` directory, so that they can load fonts correctly. You may need to reboot for this to fully take effect.

```console
$ flatpak --user override --filesystem=/nix/store:ro
$ flatpak --user override --filesystem=/run/current-system/sw/share/X11/fonts:ro
```

====== Option 2: Allow access to the WHOLE filesystem ======Allow them access the WHOLE filesystem of yours: `All system files` in Flatseal or equivalently `filesystem=host` available to your application, the command for this is:

```console
$ flatpak --user override --filesystem=host
```

It is important to keep in mind that some flatpak apps may refuse to launch if given certain permissions, such as the Steam flatpak.

### Noto Color Emoji doesn't render on Firefox

Enable `useEmbeddedBitmaps` in your NixOS configuration.

```nix
fonts.fontconfig.useEmbeddedBitmaps = true;
```

---

[^1]: <https://programming.dev/post/32484220>
[^2]: <https://lists.freedesktop.org/archives/fontconfig/2014-July/005269.html>
[^3]: <https://lists.freedesktop.org/archives/fontconfig/2014-July/005270.html>
