---
title: "Firefox: Tips and tricks"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Firefox#Tips_and_tricks"
license: "GFDL-1.3-or-later"
categories: ["Web browser", "Mozilla"]
revision: 888111
updated: "2026-10-17"
part_of: "Firefox.md"
---

# Firefox: Tips and tricks

For general enhancements, see [Firefox/Tweaks](Tweaks.md), and for privacy related enhancements, see [Firefox/Privacy](Privacy.md).

## Dark themes

Firefox should respect your GTK theme settings and your OS-wide dark appearance settings (as in the Appearance section of GNOME's settings or KDE system settings). If the latter does not work, make sure to have a suitable [xdg-desktop-portal](https://archlinux.org/packages/?name=xdg-desktop-portal) package installed.

Starting with Firefox 68, you can make all the Firefox interfaces and even other websites respect dark themes, irrespective of the system GTK theme and Firefox theme. To do this, set `ui.systemUsesDarkTheme` to `1` in `about:config` [\[11\]](https://bugzilla.mozilla.org/show_bug.cgi?id=1488384#c23).

As of Firefox 100, further control of the dark theme of web pages that opt-in (using the CSS media query [prefers-color-scheme](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-color-scheme)) and Firefox's own in-content pages is possible with `layout.css.prefers-color-scheme.content-override`. Setting this to `3` will follow the browser theme, setting this to `2` will follow the system wide dark-mode preference (`ui.systemUsesDarkTheme` as above, which defaults to `0` if the user has not changed the dark-mode preference or if a system does not support a system-wide dark-mode preference), while `1` and `0` will always force light-mode and dark-mode respectively. This setting can also be accessed through the user settings of Firefox under *General > Language and Appearance > Website appearance*.

## Frame rate

If Firefox is unable to automatically detect the right value, it will default to 60 fps. To manually correct this, set `layout.frame_rate` to the refresh rate of your monitor (e.g. 144 for 144 Hz).

## Memory limit

To prevent pages from abusing memory (and possible [OOM](https://en.wikipedia.org/wiki/Out_of_memory)), we can use [Firejail](../Firejail.md) with the `rlimit-as` option.

## New tabs position

To control where new tabs appears (relative or absolute), use `browser.tabs.insertAfterCurrent` and `browser.tabs.insertRelatedAfterCurrent`. See [\[12\]](https://support.mozilla.org/en/questions/1229062) for more information.

## Screenshot of webpage

You can *Take a Screenshot* by either using the screenshots button that can be added to the toolbar from the customize screen in the Hamburger menu at *More tools > Customize toolbar*, by pressing `Ctrl+Shift+s` or by right-clicking on the webpage. See [Firefox screenshots](https://support.mozilla.org/en-US/kb/firefox-screenshots) for more information, including on the telemetry data collection.

You can also use the screenshot button in the developer tools, which can be added through the developer tools *Settings* menu, under the *Available Toolbox Buttons* section. The settings for the developer tools are accessible through the three horizontal dots located at the top right of the developer tools pane.

## Xwayland

Starting with version 121, Firefox defaults to [Wayland](../Wayland.md) instead of XWayland and does not require any configuration.

You can force [Xwayland](../Wayland.md#xwayland) mode via an [environment variable](../Environment_variables.md).

```
$ MOZ_ENABLE_WAYLAND=0 firefox
```

To make this permanent, see [Environment variables#Graphical environment](../Environment_variables.md#graphical-environment) and start Firefox via the desktop launcher like you normally would.

To verify that it worked, look for *Window Protocol* in `about:support`. The presence of `x11` means you are running Firefox under [Xorg](../Xorg.md) display server, while `xwayland` means your system is running Wayland but executing Firefox as legacy X11 application.

## Window manager rules

You can change how your window manager groups Firefox windows using CLI options.

### Xorg

Under [Xorg](../Xorg.md), windows are grouped by their `WM_CLASS` string. Set a custom value using Firefox's `--class` option, then update the `StartupWMClass` field in the [desktop entry](../Desktop_entries.md) to the same value.

`~/.local/share/applications/firefox.desktop`
```
[Desktop Entry]
Exec=/usr/lib/firefox/firefox --class=class-name %u
StartupWMClass=class-name
# other fields omitted"
```

### Wayland

Under [Wayland](../Wayland.md), windows are grouped by their `resourceClass` attribute. To set a custom value, use Firefox's `--name` option instead; `WM_CLASS` appears to have no effect.

On some [desktop environments](../Desktop_environment.md) (e.g. [KDE](../KDE.md); others untested), you also have to make sure that the [desktop entry](../Desktop_entries.md) has the same file stem as your custom `resourceClass` value if you are pinning Firefox to the task manager. This way the launched instance of Firefox will be grouped with the pinned entry.

`~/.local/share/applications/class-name.desktop`
```
[Desktop Entry]
Exec=/usr/lib/firefox/firefox --name=class-name %u
# other fields omitted"
```

## Profiles

To start new Firefox instances, multiple profiles are required. To create a new profile:

```
$ firefox [--new-instance] -P
```

You can use profiles together with [#Window manager rules](tips-and-tricks.md#window-manager-rules) to group windows of each profile separately.

[Firefox Profilemaker](https://ffprofile.com/) can be used to create a Firefox profile with the defaults you like.

## Touchscreen gestures and pixel-perfect trackpad scrolling

See [Firefox/Tweaks#Pixel-perfect trackpad scrolling](Tweaks.md#pixel-perfect-trackpad-scrolling), [Firefox/Tweaks#Enable touchscreen gestures](Tweaks.md#enable-touchscreen-gestures) and [Firefox/Tweaks#Smooth scrolling](Tweaks.md#smooth-scrolling).

## Multiple home pages

To have multiple tabs opened when starting Firefox, open a new window and then open the sites you want to have as "home tabs".

Now go to *Settings > Home* and under *Homepage and new windows* click the *Use Current Pages* button.

Alternatively, go directly to *Settings > Home* and now under *Homepage and new windows* set the first field to *Custom URLs..* and enter the pages you want as new home pages in the following format:

```
https://url1.com|https://url2.com|https://url3.com
```

## View two pages side by side in the PDF viewer

To display two pages at once with the integrated PDF viewer, set `pdfjs.spreadModeOnLoad` to `1` in `about:config`.

## Kiosk mode

Firefox supports kiosk mode that shows pages in full screen without browser chrome, context menus, and other features useful for typical desktop browsing. These can be seen on ATMs or information panels where users are not expected to interact with the rest of the system.

To use kiosk mode, start Firefox with:

```
$ firefox --kiosk url
```

The startup page can be configured in the settings or supplied as a command-line parameter.

If you need printing, you can prevent Firefox from showing paper size configuration dialogs with:

```
$ firefox --kiosk --kiosk-printing url
```

## Compact mode

Starting with Firefox version 89, the compact mode density option was removed from the Customize panel [\[13\]](https://support.mozilla.org/en-US/kb/compact-mode-workaround-firefox), but you can still use compact density. To do this, set `browser.uidensity` to `1` in `about:config`.

The UI can be scaled down even further, see [Firefox/Tweaks#Configure the DPI value](Tweaks.md#configure-the-dpi-value) but use values between 0 and 1 instead.

## GNOME search provider

Firefox includes a search provider for GNOME Shell which exposes Firefox bookmarks and history to GNOME Shell search while Firefox is running. However, this provider is disabled by default; to enable it go to `about:config` and set `browser.gnome-search-provider.enabled` to `true`.

## Custom date and time format in Library window

The date and time format used in the *Library* window (the window showing bookmarks, history and downloads, accessible via `Ctrl+Shift+o` and `Ctrl+Shift+h`) can be customized by setting `intl.date_time.pattern_override.date_short`, `intl.date_time.pattern_override.time_short`, and `intl.date_time.pattern_override.connector_short` in `user.js` or `about:config`. For example, to get a format similar to [RFC:3339](https://tools.ietf.org/html/rfc3339) ("2022-12-31 22:49"), set the three preferences to `yyyy-MM-dd`, `HH:mm`, and `{1} {0}` , respectively.

Setting the `LC_TIME` environment variable to `en_DK.UTF-8` only worked in old Firefox versions (perhaps 57 and earlier). Mozilla's [bug report 1426907](https://bugzilla.mozilla.org/show_bug.cgi?id=1426907) contains further information.

## Disable the Ctrl+q keybinding for shutting down Firefox

Create and set the option `browser.quitShortcut.disabled` to `true` in `about:config`.

## Enable hybrid post-quantum key exchange

Firefox supports [X25519Kyber768](https://www.ietf.org/archive/id/draft-tls-westerbaan-xyber768d00-02.html), a hybrid post-quantum key exchange for TLS 1.3. Since Firefox 132.0, it is enabled by default. To test that it is working you can visit [this Cloudflare Research test page](https://pq.cloudflareresearch.com), which will tell you whether you are using a PQ-safe key exchange.

## Disable cursor blinking

By default, Firefox enables cursor blinking. To stop the cursor from blinking, set `ui.caretBlinkTime` to `0` in `about:config` [\[14\]](https://support.mozilla.org/en-US/questions/943469).

## Share NSS DB with Chromium

By default, Chromium reads the NSS Shared DB at `~/.pki/nssdb`. Firefox puts the NSS DB in the profile directory, `cert9.db` and `key4.db`.

To make Firefox use the NSS Shared DB, add `libnsssysinit.so`, `moduleDBOnly,`, and change `configdir=` [\[15\]](https://blog.xelnor.net/firefox-systemcerts/). For example, **bold** below indicates the changes. You should leave the surrounding options intact if they differ from the below example.

`~/.mozilla/YOUR_PROFILE_DIRECTORY/pkcs11.txt`
```
library=libnsssysinit.so
name=NSS Internal PKCS #11 Module
parameters=configdir='sql:/home/YOUR_USER/.pki/nssdb' certPrefix='' keyPrefix='' secmod='secmod.db' flags= updatedir='' updateCertPrefix='' updateKeyPrefix='' updateid='' updateTokenDescription=''
NSS=Flags=moduleDBOnly,internal,critical trustOrder=75 cipherOrder=100 slotParams=(1={slotFlags=[ECC,RSA,DSA,DH,RC2,RC4,DES,RANDOM,SHA1,MD5,MD2,SSL,TLS,AES,Camellia,SEED,SHA256,SHA512] askpw=any timeout=30})
```

You may wish to copy the database files from your Firefox profile directory to `~/.pki/nssdb`, if you have custom certificates in them.
