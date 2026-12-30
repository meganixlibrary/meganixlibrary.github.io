---
title: "Firefox: Configuration"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Firefox#Configuration"
license: "GFDL-1.3-or-later"
categories: ["Web browser", "Mozilla"]
revision: 888111
updated: "2026-10-17"
part_of: "Firefox.md"
---

# Firefox: Configuration

Firefox exposes a number of configuration options. To examine them, enter in the Firefox address bar:

```
about:config
```

Once set, these affect the user's current profile, and may be synchronized across all devices via [Firefox Sync](https://www.mozilla.org/firefox/sync/). Please note that only a subset of the `about:config` entries are synchronized by this method, and the exact subset may be found by searching for `services.sync.prefs` in `about:config`. Additional preferences and third party preferences may be synchronized by creating new boolean entries prepending the value with [services.sync.prefs.sync](https://support.mozilla.org/en-US/kb/sync-custom-preferences). To synchronize the whitelist for the extension [NoScript](https://addons.mozilla.org/firefox/addon/noscript/):

```
services.sync.prefs.sync.capability.policy.maonoscript.sites
```

The boolean `noscript.sync.enabled` must be set to `true` to synchronize the remainder of NoScript's preferences via Firefox Sync.

> **Tip:** For a complete guide over how to properly set options within `about:config`, see the [Configuration Editor for Firefox](https://support.mozilla.org/en-US/kb/about-config-editor-firefox).

## Settings storage

Firefox stores the configuration for a profile via a `prefs.js` in the profile folder, usually `~/.mozilla/firefox/xxxxxxxx.default/`.

Firefox also allows configuration for a profile via a `user.js` file: [user.js](https://kb.mozillazine.org/User.js_file) kept also in the profile folder. A `user.js` configuration supersedes a `prefs.js`. The `user.js` configuration is only parsed at start-up of a profile. Hence, you can test changes via `about:config` and modify `user.js` at runtime accordingly. For a useful starting point, see e.g [custom user.js](https://github.com/pyllyukko/user.js) which is targeted at privacy/security conscious users.

One drawback of the above approach is that it is not applied system-wide. Furthermore, this is not useful as a "pre-configuration", since the profile directory is created after first launch of the browser. You can, however, let *firefox* create a new profile and, after closing it again, [copy the contents](https://support.mozilla.org/en-US/kb/back-and-restore-information-firefox-profiles#w_restoring-a-profile-backup) of an already created profile folder into it.

Sometimes, it may be desired to lock certain settings, a feature useful in widespread deployments of customized Firefox. In order to create a system-wide configuration, follow the steps outlined in [Customizing Firefox Using AutoConfig](https://support.mozilla.org/en-US/kb/customizing-firefox-using-autoconfig):

1\. Create `/usr/lib/firefox/defaults/pref/autoconfig.js`:

```
pref("general.config.filename", "firefox.cfg");
pref("general.config.obscure_value", 0);
```

2\. Create `/usr/lib/firefox/firefox.cfg` (this stores the actual configuration):

```
//
//...your settings...
// e.g to disable Pocket, uncomment the following lines
// lockPref("extensions.pocket.enabled", false);
// lockPref("browser.newtabpage.activity-stream.feeds.section.topstories", false);
```

Please note that the first line must contain exactly `//`. The syntax of the file is similar to that of `user.js`.

## Multimedia playback

Firefox uses [FFmpeg](../FFmpeg.md) for playing multimedia inside HTML5 `<audio>` and `<video>` elements. Use <https://cconcolato.github.io/media-mime-support/> to test video or <https://hpr.dogphilosophy.net/test/> to test audio, to determine which formats are actually supported.

Firefox uses [PulseAudio](../PulseAudio.md) for audio playback and capture. If PulseAudio is not installed, Firefox uses [ALSA](../Advanced_Linux_Sound_Architecture.md) instead. Note that by default, Firefox blocks all media with sound from playing automatically [\[2\]](https://support.mozilla.org/en-US/kb/block-autoplay).

> **Tip:** Firefox might not play video if audio is not configured. If you are intending to use [PipeWire](../PipeWire.md) and [WirePlumber](../WirePlumber.md), make sure they are working properly and have the necessary [pipewire-pulse](https://archlinux.org/packages/?name=pipewire-pulse) compatibility layer.

### HTML5 DRM/Widevine

Widevine is a digital rights management tool that Netflix, Amazon Prime Video, and others use to protect their video content. It can be enabled in *Settings > General > Digital Rights Management (DRM) Content*. If you visit a Widevine-enabled page when this setting is disabled, Firefox will display a prompt below the address bar asking for permission to install DRM. Approve this and then wait for the "Downloading" bar to disappear; now, you are able to watch videos from Widevine protected sites.

Firefox can only play 720p video (or lower) with Widevine, due to not using [hardware DRM playback](https://bugzilla.mozilla.org/show_bug.cgi?id=1700815). It is also required that the private mode browsing is disabled, for the window and in the Settings.

### "Open With" extension

1. Install [Open With](https://addons.mozilla.org/firefox/addon/open-with/) add-on.
2. Go to *Add-ons > Open With > Preferences*.
3. Proceed with instructions to install a file in your system and test the installation.
4. Click *Add browser*.
5. In the dialog, write a name for this menu entry and command to start a video streaming capable player (e.g. `/usr/bin/mpv`).
   1. Optionally, add needed arguments to the player (e.g. you may want `--force-window --ytdl` for [mpv](../Mpv.md)).
6. Right click on links or visit pages containing videos. Select newly created entry from Open With's menu and if the site is supported, the player will open as expected.

The same procedure can be used to associate video downloaders such as *youtube-dl*.

### Hardware video acceleration

> **Tip:** To allow hardware decoding in YouTube, the video codec used must be supported by the hardware. The profiles supported by your GPU can be checked with [Hardware video acceleration#Verifying VA-API](../Hardware_video_acceleration.md#verifying-va-api) and the YouTube codecs used can *sometimes* (if offered by YouTube!) be controlled with the [h264ify](https://addons.mozilla.org/firefox/addon/h264ify/), [enhanced-h264ify](https://addons.mozilla.org/firefox/addon/enhanced-h264ify/), or [refined-h264ify](https://addons.mozilla.org/firefox/addon/refined-h264ify/) extensions.

#### VA-API

[Hardware video acceleration](../Hardware_video_acceleration.md) via VA-API is available under [Wayland](../Wayland.md) [\[3\]](https://mastransky.wordpress.com/2020/06/03/firefox-on-fedora-finally-gets-va-api-on-wayland/) and [Xorg](../Xorg.md) [\[4\]](https://bugzilla.mozilla.org/show_bug.cgi?id=1619523) [\[5\]](https://www.phoronix.com/scan.php?page=news_item&px=Firefox-80-VA-API-X11).

To enable VA-API in Firefox:

1. Ensure that your video card is correctly configured for VA-API as described in [Hardware video acceleration](../Hardware_video_acceleration.md).
2. Ensure WebRender is enabled by navigating to `about:support` and verifying the *Compositing* value is "WebRender". It is enabled by default in GNOME and other desktop environments [\[6\]](https://mastransky.wordpress.com/2021/01/10/firefox-were-finally-getting-hw-acceleration-on-linux/).
   - Ensure you are not running "Software WebRender" as that will not work as of August 2021 [\[7\]](https://bugzilla.mozilla.org/show_bug.cgi?id=1723540#c1).
   - If necessary, Hardware WebRender can be force enabled by setting `gfx.webrender.all` to `true` in `about:config`.
3. VA-API is enabled by default for [Intel](../Intel_graphics.md) GPUs [\[8\]](https://bugzilla.mozilla.org/show_bug.cgi?id=1777430) since Firefox 115, and for [AMD](../AMDGPU.md) GPUs [\[9\]](https://bugzilla.mozilla.org/show_bug.cgi?id=1837140) since Firefox 136. For other GPUs, set `media.hardware-video-decoding.force-enabled` to `true` in `about:config`.
4. Optionally, to save power on multi-GPU systems (e.g. Ryzen 7000 series with IGP and GPU) and/or take advantage of more video codecs supported by a IGP/GPU: run Firefox with `MOZ_DRM_DEVICE` environment variable set to the preferred rendering device. (Available devices can be listed with `stat /dev/dri/*`).

VA-API usage can be verified by checking Firefox's VA-API logs. Run Firefox with the `MOZ_LOG="FFmpegVideo:5"` environment variable and check in the log output that VA-API is enabled and used (search for the "VA-API" string) when playing a video for example. Pay attention to these logs as they might indicate that only one of the two possible compositors described before (WebRender or OpenGL) works with VA-API on your particular setup.

> **Note:**
> - If hardware video acceleration is blocked with error code `FEATURE_HARDWARE_VIDEO_DECODING_DISABLE` or `FEATURE_FAILURE_VIDEO_DECODING_TEST_FAILED` in `about:support`, you can override it with `media.hardware-video-decoding.force-enabled=true`. See [\[10\]](https://bbs.archlinux.org/viewtopic.php?id=281398) for more information. Alternatively, you can install [firefox-vaapi](https://aur.archlinux.org/packages/firefox-vaapi/) (AUR).
> - While NVIDIA's proprietary driver does not support VA-API, newer versions support DMA-BUF. Using [libva-nvidia-driver](https://archlinux.org/packages/?name=libva-nvidia-driver) will allow for hardware video decoding on NVIDIA using [CUDA](../General-purpose_computing_on_graphics_processing_units.md#cuda). See the [GitHub project](https://github.com/elFarto/nvidia-vaapi-driver/#firefox) for documentation on necessary environment variables and about:config changes.
> - Multi-GPU systems should automatically choose a suitable GPU for VA-API according to this [solved issue](https://bugzilla.mozilla.org/show_bug.cgi?id=1588904#c36).
> - [AMDGPU](../AMDGPU.md) users under [linux-hardened](https://archlinux.org/packages/?name=linux-hardened) may need to rebuild *linux-hardened* with `CONFIG_CHECKPOINT_RESTORE=y` due to [mesa](https://archlinux.org/packages/?name=mesa) [requiring the kcmp syscall](https://gitweb.gentoo.org/repo/gentoo.git/tree/media-libs/mesa/mesa-9999.ebuild). This may no longer be necessary due to this [bug being solved](https://bugzilla.mozilla.org/show_bug.cgi?id=1624743).
> - Wayland sometimes interferes with hardware video decoding. If video briefly flickers when you go fullscreen, you may need to set `widget.wayland.opaque-region.enabled=false` in `about:config`.
> - If you are using [nvidia-open](https://archlinux.org/packages/?name=nvidia-open) or [nvidia-open-dkms](https://archlinux.org/packages/?name=nvidia-open-dkms), `nvidia-smi` may show the VRAM usage by firefox is 0MB. This is normal and can be ignored.

#### Vulkan

Firefox 153 introduced support for Vulkan hardware video decoding.

> **Note:** Vulkan hardware video decoding is still highly experimental and has issues.

To enable Vulkan hardware video decoding:

1. Set `media.hardware-video-decoding-vulkan.enabled` to `true` in `about:config` to enable the copy path.
2. Optionally, set `media.hardware-video-decoding-vulkan.direct-export.enabled` to `true` in `about:config` to enable direct export.

In recent Firefox versions some GPUs were blocklisted from Vulkan decoding. Check the `about:support` page to see if it is actually enabled. If not, set `media.hardware-video-decoding-vulkan.force-enabled` to `true` to force enable it.

**Vulkan Video support (Firefox 156.0 / [FFmpeg](../FFmpeg.md) 9.0.2)**

| Vendor | Status | Notes |
|---|---|---|
| [NVIDIA](../NVIDIA.md) | Partial | - Copy path: Maxwell and newer.<br>- Direct export: Works on Turing and newer.<br>- Direct export is broken on the 580.xx driver series due to driver bugs.<br>- Compared to [libva-nvidia-driver](https://archlinux.org/packages/?name=libva-nvidia-driver), Vulkan Video does not require disabling the RDD sandbox and requires less additional configuration. |
| [AMD](../AMDGPU.md) | Reported working | - Copy path: should work on all supported GPUs.<br>- Direct export: may not work on some GPUs. |
| [Intel](../Intel_graphics.md) | Unknown | No user reports observed |

See [Hardware video acceleration#Configuring Vulkan Video](../Hardware_video_acceleration.md#configuring-vulkan-video) for more info on hardware support.

## Spell checking

Firefox can use system-wide installed [Hunspell](../Language_checking.md#spell-checkers) dictionaries as well as dictionaries installed through its own extension system.

To enable spell checking for a specific language, right click on any text field and check the *Check Spelling* box. To select a language for spell checking, you have to right click again and select your language from the *Languages* sub-menu.

If your default language choice does not stick, see [#Firefox does not remember default spell check language](troubleshooting.md#firefox-does-not-remember-default-spell-check-language).

### System-wide Hunspell dictionaries

Install [Hunspell](../Language_checking.md#spell-checkers) and its dictionaries for the languages you require.

### Dictionaries as extensions

To get more languages, right click on any text field, click *Add Dictionaries...* and select the dictionary you want to install from the [Dictionaries and Language Packs list](https://addons.mozilla.org/firefox/language-tools/).

> **Tip:** For Russian, the extension is packaged as [firefox-spell-ru](https://archlinux.org/packages/?name=firefox-spell-ru).

## XDG Desktop Portal integration

Starting with version 64, Firefox can optionally use [XDG Desktop Portals](../XDG_Desktop_Portal.md) to handle various desktop features, such as opening a file picker, or handling [MIME types](../Default_applications.md). Using Desktop Portals allows you to, for example, customize which program is invoked to display a dialog when you select files to upload on a webpage or when picking a download location using *Save as...*. See [XDG Desktop Portal#List of backends and interfaces](../XDG_Desktop_Portal.md#list-of-backends-and-interfaces) for a list of available backend options.

Firefox has a number of independent settings for specifying whether each feature should be handled with a Desktop Portal request or whether to use the default GTK feature.

Each setting can have the following values:

- `0` – Never
- `1` – Always
- `2` – Auto (typically depends on whether Firefox is run from within [Flatpak](../Flatpak.md) or whether the `GDK_DEBUG=portals` environment is set)

The settings are:

- `widget.use-xdg-desktop-portal.file-picker` – Whether to use XDG portal for the file picker
- `widget.use-xdg-desktop-portal.mime-handler` – Whether to use XDG portal for the mime handler
- `widget.use-xdg-desktop-portal.settings` – Whether to try to use XDG portal for settings/look-and-feel information
- `widget.use-xdg-desktop-portal.location` – Whether to use XDG portal for geolocation
- `widget.use-xdg-desktop-portal.open-uri` – Whether to use XDG portal for opening to a file

## KDE integration

- To apply KDE styles to GTK applications, including Firefox, see [KDE#GTK application appearance](../KDE/configuration.md#gtk-application-appearance). This also restores the minimize and maximize buttons.
- To use the KDE file picker in Firefox 64 or newer, install [xdg-desktop-portal](https://archlinux.org/packages/?name=xdg-desktop-portal) and [xdg-desktop-portal-kde](https://archlinux.org/packages/?name=xdg-desktop-portal-kde), then set `widget.use-xdg-desktop-portal.file-picker` to `1` in `about:config`.
- Extensions/add-ons may provide additional integration, such as:
  - Browser integration in [Plasma](../KDE/installation.md#plasma): requires [plasma-browser-integration](https://archlinux.org/packages/?name=plasma-browser-integration) and the [Plasma Integration add-on](https://addons.mozilla.org/firefox/addon/plasma-integration/).
  > **Tip:** To prevent duplicate entries in the Media Player widget or tray icon, set `media.hardwaremediakeys.enabled` to `false` in `about:config`. This disables the media entry from Firefox and only uses the one from the Plasma integration add-on.

## GNOME integration

In order to use the GNOME file picker, you will need to install [xdg-desktop-portal-gnome](https://archlinux.org/packages/?name=xdg-desktop-portal-gnome) and change `widget.use-xdg-desktop-portal.file-picker` from `2` to `1` in `about:config`.

## Listen (text to speech)

Firefox can perform Text to Speech synthesis for web pages.

### Setup

TTS must be setup for the *Listen* icon to appear in the Reader view. Firefox uses [Speech dispatcher](../Speech_dispatcher.md) which requires a speech synthesis engine. The currently recommended speech synthesis engine is [Festival](../Festival.md).

### Usage

See the [illustrated steps](https://support.mozilla.org/en-US/kb/firefox-reader-view-clutter-free-web-pages) on Mozilla's website.

The *Listen* icon (a headphones icon) will only appear if you have performed all the configuration above, Speech Dispatcher is working, and you have started Firefox after you started the Festival server (you cannot start Firefox then Festival).

Furthermore, sometimes a Festival server process may linger after you have tried to kill it, but will terminate after you shut down Firefox.

For common issues, see [#Web Speech API has no voices](troubleshooting.md#web-speech-api-has-no-voices) and [#Narrate/Listen icon missing in Reader Mode](troubleshooting.md#narratelisten-icon-missing-in-reader-mode).

### Using the festival-us voices

The voices in the package [festival-us](https://archlinux.org/packages/?name=festival-us) provide better quality audio than those in [festival-english](https://archlinux.org/packages/?name=festival-english) but they do not work in Firefox. They do not appear in the list of available voices in Firefox and when you open Reader view you will see error messages like this in the terminal output from the Festival server:

```
 SIOD: unknown voice cmu_us_awb_cg 
```

To fix this you need to [edit](../Help/Reading.md#append-add-create-edit) the following files:

- `/usr/share/festival/voices/us/cmu_us_awb_cg/festvox/cmu_us_awb_cg.scm`
- `/usr/share/festival/voices/us/cmu_us_rms_cg/festvox/cmu_us_rms_cg.scm`
- `/usr/share/festival/voices/us/cmu_us_slt_cg/festvox/cmu_us_slt_cg.scm`

For each of these files you need to add some code to the second last line of code of each file, eg for `cmu_us_awb_cg.scm` add code before this line:

```
(provide 'cmu_us_awb_cg)
```

The code you need to add to `cmu_us_awb_cg.scm` is below. You will need to change the voice name, gender, dialect and description as appropriate for the other two files.

```
(proclaim_voice
 'cmu_us_awb_cg
 '((language english)
   (gender male)
   (dialect scottish)
   (description "This voice is Scottish")))
```

> **Note:** To avoid re-doing those changes every time [festival-us](https://archlinux.org/packages/?name=festival-us) is upgraded, see [pacman#Skip file from being upgraded](https://wiki.archlinux.org/title/Pacman#Skip_file_from_being_upgraded).
