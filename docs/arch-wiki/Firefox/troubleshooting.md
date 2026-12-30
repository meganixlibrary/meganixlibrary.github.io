---
title: "Firefox: Troubleshooting"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Firefox#Troubleshooting"
license: "GFDL-1.3-or-later"
categories: ["Web browser", "Mozilla"]
revision: 888111
updated: "2026-10-17"
part_of: "Firefox.md"
---

# Firefox: Troubleshooting

## Troubleshoot Mode

The command line switch `-safe-mode` starts Firefox in [Troubleshoot Mode](https://support.mozilla.org/en-US/kb/diagnose-firefox-issues-using-troubleshoot-mode), which disables extensions, themes, hardware acceleration, the JIT and some other features for this session.

This mode can also be enabled by pressing on the hamburger menu while Firefox is open, clicking *Help*, selecting *Troubleshoot Mode* and confirming this on the modal dialog that appears. Please note this will require a browser restart.

This mode was previously named Safe Mode until Firefox 88.

## Firefox refresh

Some issues experienced by users in Firefox may be caused by profile issues, such as corruption.

If you have ruled out other causes, it may be worth trying a new Firefox profile for testing purposes to see if this will resolve your issue. More information on how to create a new profile and switch between profiles can be found on the [Firefox support page](https://support.mozilla.org/en-US/kb/profile-manager-create-remove-switch-firefox-profiles).

If this resolves your issue, you should switch back to your original profile and consider refreshing your Firefox.

Refreshing your profile will retain all browsing and download history, bookmarks, web form auto-fill data, cookies, personal dictionary and passwords, and will transfer them to a brand new profile without extensions, themes, extension data and preferences, among other data. A backup of your old profile will also be retained.

To refresh your profile, navigate to `about:support`, press *Refresh Firefox* and confirm this on the modal dialog that appears. `about:support` can also be accessed by pressing the Hamburger menu, selecting *Help* and then clicking *More troubleshooting information*.

More information on refreshing your Firefox, including further details about what is transferred to the new profile, can be found on the [Firefox support page](https://support.mozilla.org/en-US/kb/refresh-firefox-reset-add-ons-and-settings).

## Hardware video acceleration issues

If you are having issues with hardware video acceleration in Firefox, e.g. in case of freezes or graphical corruption, start Firefox in [Troubleshoot Mode](troubleshooting.md#troubleshoot-mode) for testing purposes to confirm that this is the issue. If this step resolves the issue, merely set `media.hardware-video-decoding.enabled` to `false` in `about:config` to disable hardware video acceleration, and restart Firefox.

## Extension X does not work on some Mozilla owned domains

By default, extensions will not affect pages designated by `extensions.webextensions.restrictedDomains`. If this is not desired, this field can be cleared (special pages such as `about:*` will not be affected). Then create and set `privacy.resistFingerprinting.block_mozAddonManager` to true.

## Firefox startup takes very long

If Firefox takes much longer to start up than other browsers, it may be due to lacking configuration of the localhost in `/etc/hosts`. See [Network configuration#Local network hostname resolution](../Network_configuration.md#local-network-hostname-resolution) on how to set it up.

Misbehaving Firefox extensions, or too many extensions, may be another source of slow startup. This can be confirmed through the use of [Troubleshoot Mode](troubleshooting.md#troubleshoot-mode), which will disable extensions on restart.

A further cause of slow start-up may be a profile issue, such as corruption. For more troubleshooting steps around your Firefox profile, see [#Firefox refresh](troubleshooting.md#firefox-refresh).

## Font troubleshooting

See [Font configuration](../Font_configuration.md).

Firefox has a setting which determines how many replacements it will allow from Fontconfig. To allow it to use all your replacement rules, change `gfx.font_rendering.fontconfig.max_generic_substitutions` to `127` (the highest possible value).

Firefox ships with the *Twemoji Mozilla* font. To use the system emoji font, set `font.name-list.emoji` to `emoji` in `about:config`. Additionally, to prevent the Mozilla font interfering with your system emoji font, change `gfx.font_rendering.opentype_svg.enabled` to `false` or remove `/usr/lib/firefox/fonts/TwemojiMozilla.ttf` (see also [pacman#Skip files from being installed to system](https://wiki.archlinux.org/title/Pacman#Skip_files_from_being_installed_to_system)).

## Setting an email client

Inside the browser, `mailto` links by default are opened by a web application such as Gmail or Yahoo Mail. To set an external email program, go to *Settings > General > Applications* and modify the *action* corresponding to the `mailto` content type; the file path will need to be designated (e.g. `/usr/bin/kmail` for Kmail).

Outside the browser, `mailto` links are handled by the `x-scheme-handler/mailto` mime type, which can be easily configured with [xdg-mime](../XDG_MIME_Applications.md). See [Default applications](../Default_applications.md) for details and alternatives.

## File association

See [Default applications](../Default_applications.md).

## Firefox keeps creating ~/Desktop even when this is not desired

Firefox uses `~/Desktop` as the default place for download and upload files. To change it to another folder, set the `XDG_DESKTOP_DIR` option as explained in [XDG user directories](../XDG_user_directories.md).

## My downloads directory is full of files I do not remember saving

In Firefox version 98, the behavior of opening files in external programs was silently changed. Instead of downloading them into `/tmp` and giving that file location to the child process, Firefox now downloads the file as if you had chosen to *save it*, and then gives the child process the location of the file in your downloads directory. As a result, your downloads will be littered with files you only ever intended to open for viewing. This happens both when you select a program to use to open the file in a dialog and for file types you have configured to automatically open in a specific program. Notably this also happens for some file types that are opened internally in Firefox (such as PDF documents if the in-browser **PDF.js** viewer is enabled).

Due to an oversight, the dialog prompting you for what to do with the file still describes the old choices (either open *or* save) while it is in reality always going to save the file. Since this behavior could realistically pose a security and privacy risk to certain users who expect the files to not be saved to disk, you might want to disable the new behavior.

To do this, create and set `browser.download.start_downloads_in_tmp_dir` to `true` in `about:config`.

Alternatively, to prevent Firefox from automatically saving PDFs into the downloads directory while opening them in the in-browser viewer, set `browser.download.open_pdf_attachments_inline` to `true` in `about:config`.

> **Note:** While the name of the option sounds as though it would only cache files in `/tmp` while downloading them and then move them elsewhere, Mozilla has [confirmed](https://www.mozilla.org/en-US/firefox/102.0a1/releasenotes/) that this actually does restore the old behavior:
>
> There is now an enterprise policy (`StartDownloadsInTempDirectory`) and an `about:config` pref (`browser.download.start_downloads_in_tmp_dir`) that will once again cause Firefox to initially put downloads in (a subfolder of) the OS temp folder, instead of the download folder configured in Firefox. Files opened from the "what should Firefox do with this file" dialog, or set to open in helper applications automatically, will stay in this folder. Files saved (not opened as previously mentioned) will still end up in the Firefox download folder.

### Additional settings to consider

- `browser.download.forbid_open_with`: `true` (only ask whether to save or cancel in the file saving dialog, never ask to open with another program)
- `browser.download.always_ask_before_handling_new_types`: `true` (same as *Settings > General > Files and Applications > What should Firefox do with other files? > Ask whether to open or save files*).
- Set all known file types in *Settings > General > Files and Applications* to *Always ask*, with the possible exception of the ones set to be opened by Firefox itself.

### Locate and change Firefox Cache storage location

Create `browser.cache.disk.parent_directory` in `about:config` and set its *string* value to the desired location, for example to `/tmp/` or `/dev/shm/`

## Changes to userChrome.css and userContent.css are ignored

Set `toolkit.legacyUserProfileCustomizations.stylesheets` to `true` in `about:config`

## Middle-click behavior

To autoscroll on middle-click (default for Windows browsers), you have two ways to enable this feature:

- Go to *Settings > General*, look for the *Browsing* section and enable *Use autoscrolling* option.

- Alternatively, set `general.autoScroll` to `true` in `about:config`.

To disable pasting from the clipboard ([PRIMARY selection](../Clipboard.md#selections)) when the middle mouse button is clicked, set `middlemouse.paste` to `false` in `about:config`.

To load the contents of the clipboard as a URL when the middle mouse button is clicked, `middlemouse.contentLoadURL` to `true` in `about:config`. This was the default behaviour prior to Firefox 57.

## Backspace does not work as the 'Back' button

According to [MozillaZine](https://kb.mozillazine.org/Browser.backspace_action), the `Backspace` key was mapped based on which platform the browser was running on. As a compromise, this preference was created to allow the `Backspace` key to either go back/forward, scroll up/down a page, or do nothing.

To make `Backspace` go back one page in the tab's history and `Shift+Backspace` go forward, set `browser.backspace_action` to `0` in `about:config`.

To have the `Backspace` key scroll up one page and `Shift+Backspace` scroll down one page, set `browser.backspace_action` to `1`. Setting this property to any other value will leave the key unmapped (Arch Linux defaults to `2`; in other words, it is unmapped by default).

## Firefox does not remember login information

It may be due to a corrupted `cookies.sqlite` file in [Firefox's profile](https://support.mozilla.org/en-US/kb/profiles-where-firefox-stores-user-data) folder. In order to fix this, just rename or remove `cookie.sqlite` while Firefox is not running.

Open a terminal of choice and type the following:

```
$ rm -f ~/.mozilla/firefox/<profile id>.default/cookies.sqlite
```

The profile id is a random 8 character string.

Restart Firefox and see if it solved the problem.

If it did not work, check if there exists a `cookies.sqlite.bak` file that you could use to manually restore the cookies.

## Cannot enter/leave fullscreen

If Firefox detects an [EWMH/ICCCM](https://specifications.freedesktop.org/wm-spec/latest/) compliant window manager, it will try to send a WM_STATE message to the root window to request Firefox be made to enter (or leave) full-screen mode (as defined by the window manager). Window managers are allowed to ignore it, but if they do, Firefox will assume the request got denied and propagate it to the end user which results in nothing happening. This may result in not being able to full screen a video. A general workaround is to set the `full-screen-api.ignore-widgets` to `true` in `about:config`.

Related bug reports: [Bugzilla 1189622](https://bugzilla.mozilla.org/show_bug.cgi?id=1189622).

## Scrollbar is not hidden/disabled when YouTube is fullscreen

> **The factual accuracy of this article or section is disputed.** **Reason:** This is not supposed to happen. Adding a uBlock Origin filter is a hacky workaround something that sounds like a bug (or perhaps another extension meddling with things). (Discuss in [Talk:Firefox](https://wiki.archlinux.org/title/Talk:Firefox))

This can be fixed using a [uBlock Origin](https://ublockorigin.com/) filter. To add a filter, click the *uBlock Origin extension icon > Three cogwheels (Open the dashboard) > My Filters*. Then, add the following to the text field:

```
www.youtube.com##ytd-app:style(overflow: hidden !important;)
```

After applying the changes and reloading the YouTube window, the filter will take effect. Note that you have to have cosmetic filtering enabled for this to work (the middle icon with the eye).

## JavaScript context menu does not appear on some sites

You can try setting `dom.w3c_touch_events.enabled` to `0` in `about:config`.

## Firefox does not remember default spell check language

The default spell checking language can be set as follows:

1. Type `about:config` in the address bar.
2. Set `spellchecker.dictionary` to your language of choice, for instance `en_GB`.
3. Notice that the for dictionaries installed as a Firefox plugin the notation is `en-GB`, and for [hunspell](https://archlinux.org/packages/?name=hunspell) dictionaries the notation is `en_GB`.

When you only have system wide dictionaries installed with [hunspell](https://archlinux.org/packages/?name=hunspell), Firefox might not remember your default dictionary language settings. This can be fixed by having at least one [dictionary](https://addons.mozilla.org/firefox/language-tools/) installed as a Firefox plugin. Notice that now you will also have a tab *Dictionaries* in *Add-ons*. You may have to change the order of *preferred language for displaying pages* in `about:preferences#general` to make the spell check default to the language of the addon dictionary.

Related questions on the **StackExchange** platform: [\[16\]](https://stackoverflow.com/questions/26936792/change-firefox-spell-check-default-language/29446115), [\[17\]](https://stackoverflow.com/questions/21542515/change-default-language-on-firefox/29446353), [\[18\]](https://askubuntu.com/questions/184300/how-can-i-change-firefoxs-default-dictionary/576877)

Related bug reports: [Bugzilla 776028](https://bugzilla.mozilla.org/show_bug.cgi?id=776028), [Ubuntu bug 1026869](https://bugs.launchpad.net/ubuntu/+source/firefox/+bug/1026869)

## Firefox does not find system-wide Hunspell spell checking dictionaries

Ensure that the setting `spellchecker.dictionary_path` exists and is set to the path of the system's Hunspell dictionaries: `/usr/share/hunspell`.

## Some MathML symbols are missing

You need some Math fonts, namely Latin Modern Math and STIX (see this MDN page: [\[19\]](https://developer.mozilla.org/en-US/docs/Mozilla/MathML_Project/Fonts#Linux)), to display MathML correctly.

In Arch Linux, these fonts are provided by [texlive-fontsextra](https://archlinux.org/packages/?name=texlive-fontsextra), but they are not available to fontconfig by default. See [TeX Live#Making fonts available to Fontconfig](../TeX_Live.md#making-fonts-available-to-fontconfig) for details. You can also try other [Math fonts](../Fonts.md#math). In case you encounter this bug [\[20\]](https://bugzilla.mozilla.org/show_bug.cgi?id=1208776), installing [otf-latinmodern-math](https://archlinux.org/packages/?name=otf-latinmodern-math) can help.

## Videos load but do not play

This may be a PulseAudio issue. See the suggested fix in [PulseAudio/Troubleshooting#Browsers (firefox) load videos but do no play](../PulseAudio/Troubleshooting.md#browsers-firefox-load-videos-but-do-no-play).

## Tearing when scrolling

Try disabling smooth scrolling in *Settings > General > Browsing*. Note that the pages will scroll jerkily. Furthermore, in `about:config` setting `layout.frame_rate` to different values (i.e. 0 or 1) can also improve scrolling smoothness.

## Firefox WebRTC module cannot detect a microphone

WebRTC applications for instance [Firefox WebRTC getUserMedia test page](https://mozilla.github.io/webrtc-landing/gum_test.html) say that microphone cannot be found. Issue is reproducible for both ALSA or PulseAudio setup. Firefox debug logs show the following error:

`$ NSPR_LOG_MODULES=MediaManager:5,GetUserMedia:5 firefox`
```
...
[Unnamed thread 0x7fd7c0654340]: D/GetUserMedia  VoEHardware:GetRecordingDeviceName: Failed 1
```

You can try setting `media.navigator.audio.full_duplex` property to `false` at `about:config` Firefox page and restart Firefox.

This can also help if you are using the PulseAudio [module-echo-cancel](../PulseAudio/audio-post-processing.md#microphone-echonoise-cancellation) and Firefox does not recognise the virtual echo canceling source.

## WebRTC sharing indicator displays an XML parsing error

After agreeing to share a microphone or web camera, you may then see a window with a tan background and a red border in the top left corner on your primary window, displaying the following error message:

```
XML Parsing Error: no root element found
Location: chrome://browser/content/webrtcLegacyIndicator.xhtml
Line Number: 1, Column 1:
^
```

If this is the case for you, performing the following steps should resolve the issue:

1. Navigate to `about:support`.
2. Click on the *Clear Startup Cache* button and agree to restart the browser.

See [Mozilla's bug report](https://bugzilla.mozilla.org/show_bug.cgi?id=1639821) for more information.

## Google meet

When using screen sharing in Google Meet, you might notice choppy visuals and overall laggy video. A possible fix is to change your browser’s user agent to Google Chrome. You can do this with the [User agent switcher](https://addons.mozilla.org/firefox/addon/uaswitcher/) extension.

## Cannot login with my Chinese account

Firefox provides a local service for Chinese users, with a local account totally different from the international one. Firefox installed with the [firefox](https://archlinux.org/packages/?name=firefox) package uses the international account system by default, to change into the Chinese local service, you should install the add-on manager on [this page](http://mozilla.com.cn/thread-343905-1-1.html) \[[dead link](https://en.wikipedia.org/wiki/Wikipedia:Link_rot) 2025-11-16—domain name not resolved\], then you can login with your Chinese account now.

## No audio on certain videos when using JACK and PulseAudio

If you are using JACK in combination with PulseAudio and cannot hear any sound on some videos, it could be because those videos have mono audio. This happens if your JACK setup uses more than just stereo, but you use normal headphones. To fix this, you simply have to connect the `front-center` port from the PulseAudio JACK Sink to both `playback_1` and `playback_2` ports of the system output.

You can also do this automatically using a script:

`jack-mono.sh`
```
#!/bin/sh
jack_connect "PulseAudio JACK Sink:front-center" "system:playback_1"
jack_connect "PulseAudio JACK Sink:front-center" "system:playback_2"
```

Keep in mind that the names for the sink and the ports might be different for you. You can check what your JACK setup looks like with a Patchbay like Catia from [cadence](https://aur.archlinux.org/packages/cadence/) (AUR).

## Geolocation does not work

Google limits the use of its location service, which causes the following error when geolocation is enabled on a website: `Geolocation error: Unknown error acquiring position`. Region-locked services such as [Hulu](https://www.hulu.com/) may display a similar error indicating that your location could not be determined even though you have allowed location services for the site.

See [FS#65241](https://bugs.archlinux.org/task/65241) for more details.

One work around is to navigate to `about:config` and change the `geo.provider.network.url` setting to a static data value such as:

```
data:application/json,{"location": {"lat": 41.8818, "lng": -87.6232}, "accuracy": 27000.0}
```

Doing so will provide static coordinates for the geolocation service (in this example `41.8818`, `-87.6232`). The coordinates should be modified to reflect the desired location. This will allow services such as Hulu to function properly, but will not automatically update location information when it changes.

## Right mouse button instantly clicks the first option in window managers

This problem has been observed in [i3](../I3.md), [bspwm](../Bspwm.md) and [xmonad](../Xmonad.md).

To fix it, navigate to `about:config` and change `ui.context_menus.after_mouseup` to `true`.

See [\[21\]](https://www.reddit.com/r/i3wm/comments/88k0yt/right_mouse_btn_instantly_clicks_first_option_in/)

## Firefox window does not repaint after disabling or enabling compositing

Unset the environment variable `MOZ_X11_EGL`.

Related bug report: [Bugzilla 1711039](https://bugzilla.mozilla.org/show_bug.cgi?id=1711039).

## Firefox continuously asks to be set as default browser upon launch

There are a couple things you can try: if you are using a [desktop environment](../Desktop_environment.md), check if Firefox is set as the default browser in your system settings. If it is not, then set it, otherwise you can run the following [xdg-settings(1)](https://man.archlinux.org/man/xdg-settings.1) command, provided by the [xdg-utils](../Xdg-utils.md) package, to query which browser is set as default on your system:

```
$ xdg-settings get default-web-browser
```

If no value is returned or it is not Firefox, then run this command to set it:

```
$ xdg-settings set default-web-browser firefox.desktop
```

If Firefox still asks to be set as the default browser, then it may be quieted if it is set to handle *http* and *https* URL schemes. To do so, run these [xdg-mime(1)](https://man.archlinux.org/man/xdg-mime.1) commands:

```
$ xdg-mime default firefox.desktop x-scheme-handler/http
$ xdg-mime default firefox.desktop x-scheme-handler/https
```

If those do not work either, check if you have set the environment variable `GTK_USE_PORTAL` (all values trigger the bug), in which case, unset it. Related bug report: [Bugzilla 1516290](https://bugzilla.mozilla.org/show_bug.cgi?id=1516290). If that does not work or you did not set it, navigate Firefox to `about:config`, check if the variable `widget.use-xdg-desktop-portal` is set to `true` and, if so, set it to `false`.

If you wish to disable default browser check entirely, navigate Firefox to `about:config` and set `browser.shell.checkDefaultBrowser` to `false`.

## Video stuttering

If you experience video stuttering and you notice that Firefox is only hitting one core at 100% when watching videos (especially higher resolution videos), this might help you.

Go into `about:config` and search for `dom.ipc.processCount` and change `dom.ipc.processCount.file` from 1 to a higher number. An ad hoc method to find a good number is to increase it one at a time until you get good results, but 4 seems to be a good value.

## Bengali font broken in some pages

In most cases, installing the [noto-fonts](https://archlinux.org/packages/?name=noto-fonts) and making **Noto Sans Bengali** as defaults in **Fonts and Colors** settings solves it. However, in some social media sites, Bengali fonts may still be broken. In those cases, Mozilla provides a detailed guide on how to see all the fonts gets loaded in a page. By using [Page Inspector](https://developer.mozilla.org/en-US/docs/Tools/Page_Inspector/How_to/Open_the_Inspector), find out [all the fonts](https://developer.mozilla.org/en-US/docs/Tools/Page_Inspector/How_to/Edit_fonts#all_fonts_on_page) that are being loaded on that particular page. Removing fonts other than **Noto Sans** from the system will resolve the issue permanently.

There will be some fonts that have been installed as dependency of other package. For example, [chromium](https://archlinux.org/packages/?name=chromium) installs [ttf-liberation](https://archlinux.org/packages/?name=ttf-liberation) as dependency, which loads itself in some Firefox pages automatically and breaks Bengali fonts on those pages. To solve this issue, use the following rule in your [font configuration](../Font_configuration.md):

`$XDG_CONFIG_HOME/fontconfig/fonts.conf`
```
<match target="pattern">
 <test qual="any" name="family"><string>Liberation</string></test>
 <edit mode="assign" name="family" binding="same"><string>Noto Sans Bengali</string></edit>
</match>
```

## Web Speech API has no voices

Firefox uses for text to speech (tts) speechd. You can use the command `spd-say "some test sentence"` to test if it reads the text or `spd-say -L` to get a list of the voices. If there are no voices, too, you can install some with the package [espeak-ng](https://archlinux.org/packages/?name=espeak-ng). If they do not work out of the box, you maybe have to configure them. You can use the `spd-conf` command or edit the config file `.config/speech-dispatcher/speechd.conf`. There should be the following lines active (without # in front of it):

```
AddModule "espeak-ng"                "sd_espeak-ng" "espeak-ng.conf"
DefaultModule espeak-ng
```

## Narrate/Listen icon missing in Reader Mode

### Enable Speech Synthesis

Per <https://developer.mozilla.org/en-US/docs/Web/API/Web_Speech_API/Using_the_Web_Speech_API>, speech synthesis must be enabled (it is enabled by default). To enable, set `media.webspeech.synth.enabled` to `true` in `about:config`.

### Disable Fingerprinting Protection

Per <https://support.mozilla.org/en-US/kb/firefox-protection-against-fingerprinting>, Fingerprinting Protection disables the WebSpeech API. If you enabled this option, you will need to disable it for the narrator to work. To disable fingerprinting protection, set `privacy.resistFingerprinting` to `false` in `about:config`.

### Disable filter voices

If you do not see the narrator icon, try setting `narrate.filter-voices` to `false` in `about:config`.

This can be used to check whether `speech-dispatcher` works at all. If it helps, you may miss voices for the language of the article opened in reader mode (check `spd-say -L`). If you have voices for the reader article language installed, there may be some incorrect settings or defaults related to `speech-dispatcher` configuration.

## File dialogs do not open when downloading files

If no file chooser is shown when downloading files, even with the option "Always ask where to save files" enabled in Firefox's settings, then you might not have both [xdg-desktop-portal](https://archlinux.org/packages/?name=xdg-desktop-portal) and a suitable implementation. Desktop environments usually provide an implementation, but if you are using a standalone window manager such as [i3](../I3.md), then you may need to manually install one. [Install](../Help/Reading.md#installation-of-packages) [xdg-desktop-portal](https://archlinux.org/packages/?name=xdg-desktop-portal) and for example [xdg-desktop-portal-gtk](https://archlinux.org/packages/?name=xdg-desktop-portal-gtk).

## Notifications are not floating in tiling window managers or Wayland compositors

If you are using a [tiling window manager](../Window_manager.md#tiling-window-managers) or a [Wayland compositor](https://wiki.archlinux.org/title/Wayland_compositor), and the HTML notifications appear as normal Firefox windows instead of floating pop-ups, you need to [install](../Help/Reading.md#installation-of-packages) [libnotify](https://archlinux.org/packages/?name=libnotify) and make sure you have a working [Desktop notifications](../Desktop_notifications.md) server, such as [mako](https://archlinux.org/packages/?name=mako).

## DNIe certificate is not picked up after renewal from the card reader

After renewing the certificate in the card (Spanish DNIe) Firefox continues to use the previous certificate, allows to login but will not authenticate the users on any service. You need to clear the card cache

```
$ pkcs15-tool --clear-cache
```
