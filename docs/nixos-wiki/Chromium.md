---
title: "Chromium"
source: "nixos-wiki"
url: "https://wiki.nixos.org/wiki/Chromium"
license: "MIT"
updated: "2026-11-19"
revision: 35459
categories: ["Applications", "Web Browser"]
---

# Chromium

## Installation

### NixOS

Add [`chromium`](https://search.nixos.org/packages?show=chromium) to [systemPackages](https://nixos.org/manual/nixos/stable/#sec-package-management).

## Updating browser policies

In Chromium, policy settings are accessible via `chrome://policy`. They allow the user to change enterprise policies affecting things like

- Creating webapps when the browser is installed
- Finding and downloading browser extensions automatically
- Enabling or disabling the dinosaur game when the device is offline
- Disable screenshots to be taken with browser extensions
- Block all downloads from the browser (if you want to do that for some reason)
- and more!

A full list of policies can be found at [Chrome Enterprise Policy List & Management](https://chromeenterprise.google/policies/).

### Natively Supported Policies

By default NixOS provides a few policies that can be enabled directly, a simple example is given below to understand how these are implemented

```nixos
  programs.chromium = {
    enable = true;
    homepageLocation = "https://www.startpage.com/";
    extensions = [
      "eimadpbcbfnmbkopoojfekhnkhdbieeh;https://clients2.google.com/service/update2/crx" # dark reader
      "aapbdbdomjkkjkaonfhkkikfgjllcleb;https://clients2.google.com/service/update2/crx" # google translate
    ];
    extraOpts = {
      "WebAppInstallForceList" = [
        {
          "custom_name" = "Youtube";
          "create_desktop_shortcut" = false;
          "default_launch_container" = "window";
          "url" = "https://youtube.com";
        }
      ];
    };
  };
```

- `homepageLocation` option allows you to set the site that the homepage will open on
- `extensions` allows for the download of extensions directly in the browser through a simple list of the extension ID's that can be obtained from the [Chrome Web Store](https://chromewebstore.google.com/) by opening an extension page and copying the last part of the URL
  - In the example however there is another component, the download source from which the extensions will be downloaded
  - The URL provided in the list is the link that is used by google for managing, checking and updating extensions
  - So the method of just placing the extension ID can work like this: `"fnpbehpgglbfnpimkachnpnecjncndgm"`
  - But just in case that method does not automatically function the second method is shown above, where you place `;` and then the URL `https //clients2.google.com/service/update2/crx` to explicitly tell NixOS where to install the extension from
- There are many more options that are natively supported and you can learn about them through `man configuration.nix`
- But as shown above there is also an `extraOpts` option and that is used for policies that are not supported for direct setup, such as the policy to install web-apps

### Non-natively Supported Policies

There are hundreds of policies in Chromium based browsers, and not all have direct methods to set them. The `extraOpts` option allows for the declaration of all the other policies.

There is no single place to find all Chromium policies, but these are some places to look;

- Commonly used policies are present and documented within `man configuration.nix` under `programs.chromium`.
- You can navigate to `chrome://policy` and enable "Show policies with no value set" to see all available keys. Clicking a policy name opens its specific definition and usage details.
- The most up to date policies for Chromium are available in the [source code.](https://source.chromium.org/chromium/chromium/src/+/main:chrome/common/pref_names.h)

## Accelerated video playback

Make sure [Accelerated Video Playback](Accelerated_Video_Playback.md) is setup on the system properly. Check `chrome://gpu` to see if Chromium has enabled hardware acceleration.

If accelerated video playback is not working, check relevant flags at `chrome://flags`, or enable them using the CLI:

`/etc/nixos/configuration.nix`
```nix
{
  environment.systemPackages = with pkgs; [
    (chromium.override {
      commandLineArgs = [
        "--enable-features=AcceleratedVideoEncoder"
        "--ignore-gpu-blocklist"
        "--enable-zero-copy"
      ];
    })
  ];
}
```

In some cases, `chrome://gpu` will show Video Decode as enabled, but Video Acceleration Information as blank, with `chrome://media-internals` using the FFmpeg Video Decoder (software decoding). If this happens, try to enable the following features:

`/etc/nixos/configuration.nix`
```nix
{
  environment.systemPackages = with pkgs; [
    (chromium.override {
      commandLineArgs = [
        "--enable-features=AcceleratedVideoEncoder,VaapiOnNvidiaGPUs,VaapiIgnoreDriverChecks,Vulkan,DefaultANGLEVulkan,VulkanFromANGLE,VaapiIgnoreDriverChecks,VaapiVideoDecoder,PlatformHEVCDecoderSupport,UseMultiPlaneFormatForHardwareVideo"
        "--ignore-gpu-blocklist"
        "--enable-zero-copy"
      ];
    })
  ];
}
```

## Enabling native Wayland support

You can enable native Wayland support in all Chromium based and most Electron apps by setting the `NIXOS_OZONE_WL` environment variable to 1.

## Enabling DRM (Widevine support)

By default, [`chromium`](https://search.nixos.org/packages?show=chromium) does not support playing DRM protected media. However, there is a build time flag to include the proprietary Widevine blob from Nixpkgs:

`/etc/nixos/configuration.nix`
```nix
{
  environment.systemPackages = with pkgs; [
    (chromium.override { enableWideVine = true; })
  ];
}
```

## KeePassXC support in Flatpak

To enable browser integration between KeePassXC and Chromium-based browsers when running in Flatpak, configure the following filesystem access:

```toml
# NativeMessagingHost directory (browser-specific)
# Brave Browser
xdg-config/BraveSoftware/Brave-Browser/NativeMessagingHosts:ro
# Chromium
xdg-config/chromium/NativeMessagingHosts:ro
# Google Chrome
xdg-config/google-chrome/NativeMessagingHosts:ro

# KeePassXC server socket and Nix store
xdg-run/app/org.keepassxc.KeePassXC/org.keepassxc.KeePassXC.BrowserServer
/nix/store:ro
```

## Using libc memory allocator

Chromium may not work when an alternative system-wide memory allocator like scudo is used. To use libc on Chromium, the following firejail wrap is required:

```nix
programs.firejail = {
  enable = true;
  wrappedBinaries = {
    chromium = {
      executable = "${pkgs.chromium}/bin/chromium-browser";
      profile = "${pkgs.firejail}/etc/firejail/chromium-browser.profile";
      extraArgs = [
        "--blacklist=/etc/ld-nix.so.preload"
      ];
    };
  };
};
```

## Add support for Brave Browser in Profile Sync daemon

Adding Brave Browser support to Profile Sync daemon can be automated with an overlay.

```nix
# /etc/nixos/configuration.nix
{
  nixpkgs = {
    overlays = [
      (final: prev: {
        profile-sync-daemon = prev.profile-sync-daemon.overrideAttrs (oldAttrs: {
          installPhase =
            oldAttrs.installPhase
            + ''
              cp $out/share/psd/{contrib,browsers}/brave
            '';
        });
      })
    ];
  };

  # Enable the Profile Sync daemon service.
  services.psd.enable = true;
}
```

## Getting fonts to work in containers

When building a container using [dockerTools.streamLayeredImage](https://nixos.org/manual/nixpkgs/stable/#ssec-pkgs-dockerTools-streamLayeredImage) or [dockerTools.buildLayeredImage](https://nixos.org/manual/nixpkgs/stable/#ssec-pkgs-dockerTools-buildLayeredImage), the image won't include any fonts, and so Chrome won't be able to render any text. To handle this, you must add [`fontconfig`](https://search.nixos.org/packages?show=fontconfig) to the image, along with the fonts you want included.

Adding fonts to your image will only add them at `/share/fonts`, but fontconfig expects them at `/usr/share/fonts`, so you just link the fonts to that directory:

```nix
{
  dockerTools,
  chromium,
  fontconfig,
  maple-mono,
  bashNonInteractive,
  ...
}:

dockerTools.streamLayeredImage {
  name = "chromium";
  tag = "latest";
  contents = [
    chromium
    fontconfig.out # The default .bin output only contains binaries

    # Fontconfig already contains a minimal set of DejaVu fonts, adding extra
    # fonts is optional
    maple-mono.NF
  ];
  # This part is only necessary if you're adding extra fonts
  fakeRootCommands = ''
    #!${bashNonInteractive}
    mkdir -p usr/share
    ln -s /share/fonts usr/share/fonts
  '';
}
```

Chrome will then be able to discover the DejaVu and Maple Mono NF fonts through fontconfig.

If you instead want to use fonts from the [`texlivePackages`](https://search.nixos.org/packages?show=texlivePackages) package set, you'll need to symlink the `/fonts` directory instead of `/share/fonts` as the texlive packages have a different structure:

```nix
{
  dockerTools,
  chromium,
  fontconfig,
  texlivePackages,
  bashNonInteractive,
  ...
}:

dockerTools.streamLayeredImage {
  name = "chromium";
  tag = "latest";
  contents = [
    chromium
    fontconfig.out

    texlivePackages.opensans
  ];
  fakeRootCommands = ''
    #!${bashNonInteractive}
    mkdir -p usr/share
    ln -s /fonts usr/share/fonts
  '';
}
```
