---
title: "Screen capture"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Screen_capture"
license: "GFDL-1.3-or-later"
aliases: ["Screenshot", "Taking a screenshot"]
categories: ["Lists of software", "Multimedia", "System administration"]
revision: 883163
updated: "2026-08-12"
---

# Screen capture

**Related articles**

- [Desktop environment](Desktop_environment.md)
- [Key binding](Keyboard_shortcuts.md#customization)
- [List of applications](List_of_applications.md)

This article lists and describes [screenshot](https://en.wikipedia.org/wiki/Screenshot) and [screencast](https://en.wikipedia.org/wiki/Screencast) software.

## Screenshot software

### Dedicated software

#### Application list

- **CoreShot** — [C-Suite](https://cubocore.gitlab.io/coreapps.html) screen capture utility for [Xorg](Xorg.md).
  <https://cubocore.gitlab.io/> || [coreshot](https://aur.archlinux.org/packages/coreshot/) (AUR)

- **Cutefish Screenshot** — Screenshot tool for CutefishOS.
  <https://github.com/cutefishos/screenshot> || [cutefish-screenshot](https://aur.archlinux.org/packages/cutefish-screenshot/) (AUR)

- **Escrotum** — Screen capture tool using [PyGTK](https://en.wikipedia.org/wiki/PyGTK), inspired by [scrot](https://en.wikipedia.org/wiki/Scrot), and can be used as its replacement.
  <https://github.com/Roger/escrotum> || [escrotum-git](https://aur.archlinux.org/packages/escrotum-git/) (AUR)

- **[Flameshot](Flameshot.md)** — [Qt](Qt.md)-based software for interactive screenshot taking.
  <https://github.com/lupoDharkael/flameshot> || [flameshot](https://archlinux.org/packages/?name=flameshot)

- **[GNOME Screenshot](https://en.wikipedia.org/wiki/GNOME_Screenshot)** — Screenshot tool for the [GNOME](GNOME.md) desktop environment. Need running GDBus/GNOME under Wayland
  <https://gitlab.gnome.org/GNOME/gnome-screenshot/> || [gnome-screenshot](https://archlinux.org/packages/?name=gnome-screenshot)

- **grim** — Grab images from a [Wayland compositor](https://wiki.archlinux.org/title/Wayland_compositor).
  <https://gitlab.freedesktop.org/emersion/grim> || [grim](https://archlinux.org/packages/?name=grim)

- **gscreenshot** — [GTK](GTK.md) frontend for multiple screenshot backends including *scrot*, [ImageMagick](ImageMagick.md), [PIL](https://en.wikipedia.org/wiki/Python_Imaging_Library), [imlib2](Screen_capture.md#imlib2), and *grim*; with delays, selection, and copy-to-clipboard functionality.
  <https://github.com/thenaterhood/gscreenshot> || [gscreenshot](https://aur.archlinux.org/packages/gscreenshot/) (AUR)

- **HotShots** — Application for capturing screens and saving them in a variety of image formats as well as adding annotations and graphical data (arrows, lines, texts, ...).
  <https://github.com/obiwankennedy/HotShots> || [hotshots-git](https://aur.archlinux.org/packages/hotshots-git/) (AUR)

- **imgur-screenshot** — Take screenshot selection, upload to [imgur](https://imgur.com) + more cool things.
  <https://github.com/jomo/imgur-screenshot> || [imgur-screenshot](https://aur.archlinux.org/packages/imgur-screenshot/) (AUR)

- **ksnip** — Qt-based cross-platform screenshot tool that provides many annotation features, basic image manipulation and remote destination (ftp, imgur, script).
  <https://github.com/ksnip/ksnip> || [ksnip](https://archlinux.org/packages/?name=ksnip)

- **Lightscreen** — Simple tool to automate the tedious process of saving and cataloging screenshots, it operates as a hidden background process that is invoked with one (or multiple) hotkeys and then saves a screenshot file to disk according to the user's preferences.
  <https://lightscreen.com.ar> || [lightscreen](https://aur.archlinux.org/packages/lightscreen/) (AUR)

- **LXImage-Qt** — Qt port of *LXImage* image viewer and screenshot tool (run with `lximage-qt --screenshot`).
  <https://github.com/lxde/lximage-qt> || [lximage-qt](https://archlinux.org/packages/?name=lximage-qt)

- **maim** — Simple command line utility that takes screenshots meant to replace *scrot* and performs better than *scrot* in many ways.
  <https://github.com/naelstrof/maim> || [maim](https://archlinux.org/packages/?name=maim)

- **MATE Screenshot** — Screenshot tool for the [MATE](MATE.md) desktop.
  <https://mate-desktop.org> || [mate-utils](https://archlinux.org/packages/?name=mate-utils)

- **menyoki** — Command line screenshot and screencast tool with support for image manipulation operations.
  <https://github.com/orhun/menyoki> || [menyoki](https://archlinux.org/packages/?name=menyoki)

- **mss** — An [xrandr](Xrandr.md)-aware screenshots Python module with a minimal CLI.
  <https://pypi.org/project/mss/> || [python-mss](https://archlinux.org/packages/?name=python-mss)

- **Pantheon Screenshot** — Screenshot tool designed for [elementary OS](https://en.wikipedia.org/wiki/elementary_OS).
  <https://github.com/elementary/screenshot> || [pantheon-screenshot](https://archlinux.org/packages/?name=pantheon-screenshot)

- **ScreenCloud** — Take a screenshot of the entire screen or to select an area and then uploading the screenshot to [imgur](https://imgur.com)+auth with plugins and system tray.
  <https://screencloud.net/> || [screencloud](https://aur.archlinux.org/packages/screencloud/) (AUR)

- **ScreenGrab** — Desktop-environment-independent screenshot tool for X11 and Wayland, now maintained by the [LXQt](LXQt.md) project.
  <https://github.com/lxqt/screengrab> || [screengrab](https://archlinux.org/packages/?name=screengrab)

- **[scrot](https://en.wikipedia.org/wiki/Scrot)** — Simple command-line screenshot utility for X.
  <https://github.com/resurrecting-open-source-projects/scrot> || [scrot](https://archlinux.org/packages/?name=scrot)

- **Shotgun** — Minimal X screenshot utility written in [Rust](Rust.md) (according to the author, it is twice as fast as *maim*).
  <https://github.com/neXromancers/shotgun> || [shotgun](https://archlinux.org/packages/?name=shotgun)

- **Shutter** — Rich screenshot and editing program (supports [delay](https://hyp.is/AVQUNTRUH9ZO4OKSlue9/askubuntu.com/questions/252281/how-do-i-take-screenshots-with-a-delay/260178)).
  <https://shutter-project.org/> || [shutter](https://archlinux.org/packages/?name=shutter)

- **Spectacle** — [KDE](KDE.md) application for screen capture, capable of capturing images of the whole desktop, a single window, a section of a window, a selected rectangular region or a freehand region; part of [plasma](https://archlinux.org/groups/x86_64/plasma/). Needs running plasma under Wayland
  <https://invent.kde.org/plasma/spectacle> || [spectacle](https://archlinux.org/packages/?name=spectacle)

- **Xfce4-screenshooter** — Application and [Xfce](Xfce.md) panel plugin to take screenshots about the entire screen, the active window or a selected region; part of [xfce4-goodies](https://archlinux.org/groups/x86_64/xfce4-goodies/). Only allows entire screen and selection capture with Wayland
  <https://docs.xfce.org/apps/screenshooter/start> || [xfce4-screenshooter](https://archlinux.org/packages/?name=xfce4-screenshooter)

- **[xwd](https://en.wikipedia.org/wiki/Xwd)** — [X Window](Xorg.md) dump utility.
  <https://www.x.org/> || [xorg-xwd](https://archlinux.org/packages/?name=xorg-xwd)

#### Usage

##### maim

[maim](https://archlinux.org/packages/?name=maim) is aimed to be an improved scrot.

Save the full screen to file:

```
$ maim filename
```

Prompt for selection and save to file:

```
$ maim --select filename
```

Save the active window to file, assuming [xdotool](https://archlinux.org/packages/?name=xdotool) is installed:

```
$ maim --window $(xdotool getactivewindow) filename
```

Prompt for selection, save without cursor, and store it to clipboard, assuming [xclip](https://archlinux.org/packages/?name=xclip) is installed:

```
$ maim -s | xclip -selection clipboard -t image/png -i
```

##### scrot

[scrot](https://archlinux.org/packages/?name=scrot) enables taking screenshots from the CLI and offers features such as a user-definable time delay. Unless instructed otherwise, it saves the file in the current working directory.

```
$ scrot -t 20 -d 5
```

The above command saves a dated *.png* file, along with a thumbnail (20% of original), for Web posting. It provides a 5 second delay before capturing in this instance.

You can also use standard date and time formatting when saving to a file. e.g.,

```
$ scrot ~/screenshots/%Y-%m-%d-%T-screenshot.png
```

saves the screenshot in a filename with the current year, month, date, hours, minutes, and seconds to a folder in your home directory called "screenshots"

See [scrot(1)](https://man.archlinux.org/man/scrot.1) for more information.

> **Note:** In some window managers ([dwm](https://aur.archlinux.org/packages/dwm/) (AUR), [xmonad](https://archlinux.org/packages/?name=xmonad) and possibly others) `scrot -s` does not work properly when running via window manager's keyboard shortcut, this can be worked around by prepending scrot invocation with a short pause `sleep 0.2; scrot -s`.

### Desktop environment specific

#### Budgie

[Budgie](Budgie.md) ships with its own screenshot utility called BudgieScreenshot.

It allows capturing the whole screen using `PrintScreen`, the active window or a selected area. See [Keyboard Shortcuts](https://docs.buddiesofbudgie.org/user/keyboard-shortcuts/#budgie) for the shortcut to a specific action.

#### Cinnamon

The default installation of [Cinnamon](Cinnamon.md) does not provide a screenshot utility. Installing [gnome-screenshot](https://archlinux.org/packages/?name=gnome-screenshot) will enable screenshots through the *Menu > Accessories > Screenshot* or by pressing `PrintScreen`.

#### GNOME

[GNOME](GNOME.md) users can press `PrintScreen` or click the camera icon in the system menu. You can also optionally install [gnome-screenshot](https://archlinux.org/packages/?name=gnome-screenshot) and open it via *Apps > Accessories > Take Screenshot*.

GNOME features built-in screen recording with the `Ctrl+Shift+Alt+r` key combination. A red circle is displayed in the bottom right corner of the screen when the recording is in progress. After the recording is finished, a file named `Screencast from %d%u-%c.webm` is saved in the `Videos` directory. In order to use the screencast feature the [gst-plugin-pipewire](https://archlinux.org/packages/?name=gst-plugin-pipewire) and [gst-plugins-good](https://archlinux.org/packages/?name=gst-plugins-good) packages need to be installed.

#### KDE

If you use [KDE](KDE.md), you might want to use *Spectacle*.

Spectacle is provided by the [spectacle](https://archlinux.org/packages/?name=spectacle) package.

#### Xfce

If you use [Xfce](Xfce.md) you can install [xfce4-screenshooter](https://archlinux.org/packages/?name=xfce4-screenshooter) and then add a keyboard binding:

*Xfce Menu > Settings > Keyboard > Application Shortcuts*

If you want to skip the Screenshot prompt, type `$ xfce4-screenshooter -h` in terminal for the options.

#### Other desktop environments or window managers

> **This article or section is a candidate for merging with [ImageMagick#Screenshot taking](ImageMagick.md#screenshot-taking).** **Notes:** This subsection is not about "other DE/WM" in general, but about usage of *import*. (Discuss in [Talk:Screen capture](https://wiki.archlinux.org/title/Talk:Screen_capture))

For other desktop environments such as [LXDE](LXDE.md) or window managers such as [Openbox](Openbox.md) and [Compiz](Compiz.md), one can add the above commands to the hotkey to take the screenshot. For example:

```
$ import -window root ~/Pictures/$(date '+%Y%m%d-%H%M%S').png
```

Note that *import* is part of the [imagemagick](https://archlinux.org/packages/?name=imagemagick) package. Adding the above command to the `PrintScreen` key to Compiz allows to take the screenshot to the Pictures folder according to date and time.

Note that `<command>` in Openbox does not pass the string to a shell, so in order to run the subcommand, you need to run `sh` manually. For example, add the following to the keyboard section of your `rc.xml` file:

`rc.xml`
```
<!-- Screenshot -->
<keybind key="Print">
  <action name="Execute">
    <command>sh -c "import -window root ~/Pictures/$(date '+%Y%m%d-%H%M%S').png"</command>
  </action>
</keybind>
```

If the `PrintScreen` above does not work, see [Keyboard input](Keyboard_input.md) and use different *keysym* or *keycode*.

### Packages including a screenshot utility

#### ImageMagick/GraphicsMagick

See [ImageMagick#Screenshot taking](ImageMagick.md#screenshot-taking).

#### GIMP

You also can take screenshots with [GIMP](GIMP.md) (*File > Create > Screenshot*...).

#### imlib2

[imlib2](https://archlinux.org/packages/?name=imlib2) provides a binary `imlib2_grab` to take screenshots. To take a screenshot of the full screen, type:

```
$ imlib2_grab screenshot.png
```

#### FFmpeg

See [FFmpeg#Screen capture](FFmpeg.md#screen-capture).

## Screencast software

See also [FFmpeg#Screen capture](FFmpeg.md#screen-capture) and [Wikipedia:Comparison of screencasting software](https://en.wikipedia.org/wiki/Comparison_of_screencasting_software).

Screencast utilities allow you to create a video of your desktop or individual windows.

- **Blue Recorder** — Simple screen recorder built using GTK4 and FFmpeg.
  <https://github.com/xlmnxp/blue-recorder> || [blue-recorder-git](https://aur.archlinux.org/packages/blue-recorder-git/) (AUR)

- **Deepin Screen Recorder** — Screen recorder application for Deepin desktop.
  <https://www.deepin.org/en/original/deepin-screen-recorder/> || [deepin-screen-recorder](https://archlinux.org/packages/?name=deepin-screen-recorder)

- **FFcast** — FFmpeg-based screencast tool written in Bash.
  <https://github.com/ropery/FFcast> || [ffcast](https://aur.archlinux.org/packages/ffcast/) (AUR)

- **GPU Screen Recorder** — Screen recorder that captures your screen on the GPU only to vastly improve performance, comparable to NVIDIA ShadowPlay and it supports X11 and Wayland. Webcam, live streaming and replay buffer are supported as well.
  <https://git.dec05eba.com/gpu-screen-recorder-ui/about/> || [gpu-screen-recorder-ui](https://archlinux.org/packages/?name=gpu-screen-recorder-ui)

- **Green Recorder** — Simple yet functional desktop recorder for Linux systems.
  <https://github.com/dvershinin/green-recorder> || [green-recorder](https://aur.archlinux.org/packages/green-recorder/) (AUR)

- **Kazam** — Screencasting program with design in mind that handles multiscreen setups.
  <https://launchpad.net/kazam> || [kazam](https://aur.archlinux.org/packages/kazam/) (AUR)

- **Kooha** — Simple screen recorder with a minimal GTK interface.
  <https://github.com/SeaDve/Kooha> || [kooha](https://archlinux.org/packages/?name=kooha)

- **menyoki** — Screen capture and perform ImageOps on the command line (X11 only, Wayland planned).
  <https://github.com/orhun/menyoki> || [menyoki](https://archlinux.org/packages/?name=menyoki)

- **[Open Broadcaster Software](Open_Broadcaster_Software.md)** — Video recording and live streaming application.
  <https://obsproject.com/> || [obs-studio](https://archlinux.org/packages/?name=obs-studio)
  - [obs-gnome-screencast](https://aur.archlinux.org/packages/obs-gnome-screencast/) (AUR) – plugin for GNOME screencast feature, supports Wayland

- **[Peek](https://en.wikipedia.org/wiki/Peek_%28software%29)** — Simple screencast tool that produces GIF, APNG, WebM or MP4 animations (no longer under development as of 2023-01).
  <https://github.com/phw/peek> || [peek](https://archlinux.org/packages/?name=peek)

- **RecApp** — User friendly screencaster written in GTK using free GStreamer modules and not dependent on FFmpeg (no longer under development).
  <https://github.com/amikha1lov/RecApp> || [recapp](https://aur.archlinux.org/packages/recapp/) (AUR)

- **[RecordMyDesktop](RecordMyDesktop.md)** — Easy to use utility with a CLI interface that records your desktop into the [Ogg](https://en.wikipedia.org/wiki/Ogg) format (inactive development).
  <https://recordmydesktop.sourceforge.net/> || [recordmydesktop](https://archlinux.org/packages/?name=recordmydesktop)

- **screencast** — Command line interface to record an X11 desktop using FFmpeg, having support for offline recording and live streaming.
  <https://github.com/dbermond/screencast/> || [screencast](https://aur.archlinux.org/packages/screencast/) (AUR)

- **Screencast** — Simple screencast recorder designed for *elementary OS*.
  <https://github.com/artemanufrij/screencast> || [pantheon-screencast](https://aur.archlinux.org/packages/pantheon-screencast/) (AUR)

- **[SimpleScreenRecorder](https://en.wikipedia.org/wiki/SimpleScreenRecorder)** — Feature-rich screen recorder written in C++/Qt5 that supports X11 and OpenGL.
  <https://www.maartenbaert.be/simplescreenrecorder/> || [simplescreenrecorder](https://aur.archlinux.org/packages/simplescreenrecorder/) (AUR)

- **Spectacle** — [KDE](KDE.md) application for screen capture, capable of capturing video (without sound) of the whole desktop, a single screen or a single window on Wayland; part of [kde-graphics](https://archlinux.org/groups/x86_64/kde-graphics/) (works only with kwin activated, so cannot be used with other window managers).
  <https://invent.kde.org/plasma/spectacle> || [spectacle](https://archlinux.org/packages/?name=spectacle)

- **VokoScreen** — Powerful screencast GUI tool using GStreamer, supporting numerous codec, capture video and sound, from internal or external (micro, webcam) and screen/window/view sources, zoom and highlight of mouse region+buttons but with limited Wayland support.
  <https://linuxecke.volkoh.de/vokoscreen/vokoscreen.html> || [vokoscreen](https://archlinux.org/packages/?name=vokoscreen)

- **Wayfarer** — GTK4 screen recorder for Wayland with Pipewire as well as Xorg.
  <https://github.com/stronnag/wayfarer> || [wayfarer](https://aur.archlinux.org/packages/wayfarer/) (AUR)

## Annotation and visualization tools

Some tools that can be used to annotate things during screencasts or show elements like pressed keys, or mouse activity. See [List of applications/Other#On-screen annotation](List_of_applications/Other/accessibility.md#on-screen-annotation).

## Wayland

Capturing the screen on Wlroots-based compositor can be done using:

- [grim](https://archlinux.org/packages/?name=grim) or *grimshot* (from [sway-contrib](https://archlinux.org/packages/?name=sway-contrib)) for screenshots
- [gscreenshot](https://aur.archlinux.org/packages/gscreenshot/) (AUR) (whole screen only)
- [wf-recorder](https://archlinux.org/packages/?name=wf-recorder) or [obs-studio](https://archlinux.org/packages/?name=obs-studio) for video
- [xfce4-screenshooter](https://archlinux.org/packages/?name=xfce4-screenshooter)
- [screengrab](https://archlinux.org/packages/?name=screengrab) (full/rectangular part of screen)
- [flameshot](https://archlinux.org/packages/?name=flameshot) works, need to select grim for capture in configuration GUI
- [mark-shot](https://aur.archlinux.org/packages/mark-shot/) (AUR) works, depends on grim to make selections, editions and save to file or clipboard.

Optionally, [slurp](https://archlinux.org/packages/?name=slurp) can be used to select the part of the screen to capture. If your GPU supports [vaapi](Hardware_video_acceleration.md) encoding, [wl-screenrec](https://aur.archlinux.org/packages/wl-screenrec/) (AUR) can be a more efficient alternative to [wf-recorder](https://archlinux.org/packages/?name=wf-recorder).

### Screenshot

Take a screenshot of the whole screen:

```
$ grim screenshot.png
```

Take a screenshot of current window in [Sway](Sway.md):

```
$ swaymsg -t get_tree | jq -r '.. | select(.focused?) | .rect | "\(.x),\(.y) \(.width)x\(.height)"' | grim -g - screenshot.png
```

Take a screenshot of current window in [Hyprland](Hyprland.md):

```
$ hyprctl -j activewindow | jq -r '"\(.at[0]),\(.at[1]) \(.size[0])x\(.size[1])"' | grim -g - screenshot.png
```

Take a screenshot of a part of the screen:

```
$ slurp | grim -g - screenshot.png
```

Take a screenshot of a part of the screen and put the output into the clipboard using [wl-clipboard](https://archlinux.org/packages/?name=wl-clipboard):

```
$ slurp | grim -g - - | wl-copy
```

Take a screenshot of a part of the screen, save to a file, and put the output into the clipboard using [wl-clipboard](https://archlinux.org/packages/?name=wl-clipboard):

```
$ slurp | grim -g - - | tee ~/Pictures/$(date +%s).png | wl-copy
```

> **Tip:**
> - [hyprcap](https://aur.archlinux.org/packages/hyprcap/) (AUR) is a script utility to capture screenshots and screen recordings on Hyprland making use of several of the programs mentioned above.
> - [slurpshot](https://github.com/de-arl/slurpshot) is an interactive screenshot taking script using [bemenu](https://archlinux.org/packages/?name=bemenu).
> - To use a post-capture screenshot editing and drawing tool such as [swappy](https://archlinux.org/packages/?name=swappy): `grim -g "$(slurp)" - | swappy -f -`
> - [screenshot.sh](https://gist.github.com/mrhdias/b97bf99c92cb9fc9bac49590d4603ec5) GUI Screenshot Tool for Wayland Using [zenity](https://archlinux.org/packages/?name=zenity), [grim](https://archlinux.org/packages/?name=grim) and [slurp](https://archlinux.org/packages/?name=slurp)

### Screencasting

> **This article or section is a candidate for merging with [#Screencast software](Screen_capture.md#screencast-software).** **Notes:** vokoscreen is already in the list above (Discuss in [Talk:Screen capture](https://wiki.archlinux.org/title/Talk:Screen_capture))

- [vokoscreen](https://archlinux.org/packages/?name=vokoscreen) now supports both Qt (it's base environment) and GNOME Desktop Environments (DE) for screencast screen, window or screen area. The DE will open a window asking to accept access (fullscreen for fullscreen or cropped part, window, for window) at each new record on GNOME.

#### Via GNOME screencast

[green-recorder](https://aur.archlinux.org/packages/green-recorder/) (AUR), [obs-gnome-screencast](https://aur.archlinux.org/packages/obs-gnome-screencast/) (AUR) and [obs-studio](https://archlinux.org/packages/?name=obs-studio) support screen recording on Wayland using GNOME screencast feature.

#### Via the WebRTC protocol

See [PipeWire#WebRTC screen sharing](PipeWire.md#webrtc-screen-sharing).

Chromium and Firefox should now be able to access the screenshare. You can verify this through [Mozilla's getUserMedia / getDisplayMedia Test Page](https://mozilla.github.io/webrtc-landing/gum_test.html).

##### Hyprland

The [Hyprland](Hyprland.md) window manager allows screen casting and recording with [OBS](Open_Broadcaster_Software.md) (including selection of individual windows and workspaces) when used with [xdg-desktop-portal-hyprland](https://archlinux.org/packages/?name=xdg-desktop-portal-hyprland) [\[1\]](https://wiki.hyprland.org/Useful-Utilities/Screen-Sharing/).

##### Sway

Configuration for screen sharing with selection on [Sway](Sway.md) is covered by default in `/usr/share/xdg-desktop-portal/sway-portals.conf`.

##### Other wlroots based compositors

Capture a video of the whole screen with filename `recording.mp4` (the default is `recording.mkv`):

```
$ wf-recorder -f recording.mp4
```

Capture a video of a part of the screen:

```
$ wf-recorder -g "$(slurp)"
```

> **The factual accuracy of this article or section is disputed.** **Reason:** According to [XDG Desktop Portal#List of backends and interfaces](XDG_Desktop_Portal.md#list-of-backends-and-interfaces), the GTK portal ([xdg-desktop-portal-gtk](https://archlinux.org/packages/?name=xdg-desktop-portal-gtk)) is irrelevant to screen sharing. Explain why it is needed and potentially update the linked table. (Discuss in [Talk:Screen capture](https://wiki.archlinux.org/title/Talk:Screen_capture))

for those on a different wlroots based compositors, such as [dwl](Dwl.md): you will need to do the following,

install [xdg-desktop-portal-wlr](https://archlinux.org/packages/?name=xdg-desktop-portal-wlr) with the gtk version then follow [XDG Desktop Portal#Configuration](XDG_Desktop_Portal.md#configuration) with [PipeWire](PipeWire.md) installed then restart

See [PipeWire#WebRTC screen sharing](PipeWire.md#webrtc-screen-sharing).

#### Via a virtual webcam video feed

See [v4l2loopback#Casting Wayland using wf-recorder](V4l2loopback.md#casting-wayland-using-wf-recorder).

> **Tip:**
> - This method has been tested with [zoom](https://aur.archlinux.org/packages/zoom/) (AUR) (desktop client running under [xorg-xwayland](https://archlinux.org/packages/?name=xorg-xwayland)) and [BigBlueButton](https://bigbluebutton.org/) under [chromium](https://archlinux.org/packages/?name=chromium) (under [firefox](https://archlinux.org/packages/?name=firefox) the resolution is really low).
> - The example uses `wf-recorder` but you can use whatever software, just feed the output to the virtual device.

Install [wf-recorder](https://archlinux.org/packages/?name=wf-recorder) (or [wf-recorder-git](https://aur.archlinux.org/packages/wf-recorder-git/) (AUR)) and [v4l2loopback-dkms](https://archlinux.org/packages/?name=v4l2loopback-dkms). Load the `v4l2loopback` kernel module with the following parameters:

```
# modprobe v4l2loopback exclusive_caps=1 card_label=VirtualVideoDevice
```

Verify that a new virtual video device `VirtualVideoDevice` has been created:

`$ v4l2-ctl --list-devices`
```
...
VirtualVideoDevice (platform:v4l2loopback-000):
	/dev/video2
...    
```

Start recording the screen with `wf-recorder` and feed the output to the new virtual video device `VirtualVideoDevice` created by `v4l2loopback`:

```
$ wf-recorder --muxer=v4l2 --codec=rawvideo --file=/dev/video2 -x yuv420p
```

The `yuv420p` colour space is required for the video output to be compatible with Zoom [\[2\]](https://github.com/ammen99/wf-recorder/pull/43).

> **Tip:** If you encounter `Unknown V4L2 pixel format equivalent for rgb0` run `wf-recorder` with `--force-yuv` or `-t` to force conversion of the data to yuv format, before sending it to the GPU. [\[3\]](https://github.com/ammen99/wf-recorder/issues/164)

You can now select the above virtual video device as your "webcam" in video calling/video conferencing applications (the device is called `VirtualVideoDevice`). You can use `ffplay` (part of [ffmpeg](https://archlinux.org/packages/?name=ffmpeg)), [mpv](https://archlinux.org/packages/?name=mpv), or `gst-launch` (part of [gstreamer](https://archlinux.org/packages/?name=gstreamer)) to verify that the virtual video device indeed outputs your screenshare:

```
$ ffplay /dev/video2
```

```
$ mpv av://v4l2:/dev/video2
```

```
$ gst-launch-1.0 -v v4l2src device=/dev/video2 ! glimagesink
```

If Firefox is unable to read the video stream and prints a message like "AbortError: Starting video failed", try preloading `v4l2compat.so`:

```
$ LD_PRELOAD=/usr/lib/v4l1compat.so firefox
```

##### Sharing individual applications

> **Warning:** This method does not involve a proper implementation of individual application sharing as the region being shared will not change after resizing any windows.

As explained above, `wf-recorder` is able to record only a portion of the screen by first selecting a region with [slurp](https://archlinux.org/packages/?name=slurp). To use this functionality for sharing a specific region/application window through a virtual video device, start recording the screen with the following modified command:

```
$ wf-recorder -g "$(slurp)" --muxer=v4l2 --codec=rawvideo --file=/dev/video2 -x yuv420p
```

After selecting a region of the screen, you will be able to access the video feed through the virtual video device `/dev/video2` as above.

### Screencast Wayland windows with X11 applications

You can share native Wayland windows (or the whole screen/workspace) to the X11 application. For this you need to use [xwaylandvideobridge](https://aur.archlinux.org/packages/xwaylandvideobridge/) (AUR). See [Fixing Wayland: Xwayland screen casting](http://blog.davidedmundson.co.uk/blog/xwaylandvideobridge/) for details.

## Terminal

### Capture with ANSI codes

You can use the [script(1)](https://man.archlinux.org/man/script.1) command, part of the [util-linux](https://archlinux.org/packages/?name=util-linux) package. Just run `script` and from that moment, all the output is going to be saved to the `typescript` file, including the ANSI codes.

Once you are done, just run `exit` and the `typescript` would ready. The resulting file can be converted to HTML using the [ansi2html](https://aur.archlinux.org/packages/ansi2html/) (AUR) package (not to be confused with ansi2html from [python-ansi2html](https://archlinux.org/packages/?name=python-ansi2html)).

To convert the `typescript` file to `typescript.html`, do the following:

```
$ ansi2html --bg=dark < typescript > typescript.html
```

Actually, **some** commands can be piped directly to ansi2html:

```
$ ls --color|ansi2html --bg=dark >output.html
```

That does not work on every single case, so in those cases, using `script` is mandatory.

### Framebuffer

Use [fbgrab](https://archlinux.org/packages/?name=fbgrab) or [fbdump](https://aur.archlinux.org/packages/fbdump/) (AUR) to take a screenshot.

### Virtual console

#### Screenshot

If you merely want to capture the text in the console and not an actual image, you can use `setterm`, which is part of the [util-linux](https://archlinux.org/packages/?name=util-linux) package. The following command will dump the textual contents of virtual console 1 to a file `screen.dump` in the current directory:

```
# setterm -dump 1 -file screen.dump
```

Root permission is needed because the contents of `/dev/vcs1` need to be read.

#### Screencast of console

[asciinema](https://archlinux.org/packages/?name=asciinema) allows to record a whole terminal session activity, which is saved in a file in its own (open) format. This file can be played with the same tool or an HTML5 version of the tool, and can be shared on the asciinema.org official web site of the application, or on any own hosted HTML version.

Usage: [asciinema(1)](https://man.archlinux.org/man/asciinema.1) or `asciinema --help`.

- `asciinema rec output.cast` records the session, `Ctrl+\` can pause/resume it, `Ctrl-d`/exit of the session will stop it. Name of output file is optional.

Interesting arguments for recording:

- `-c command` if you just want to record a specific command action/output
- `-i 1.2` record for 1.2 seconds only
- `-t "beautiful title"` add a title to the terminalcast

Other functions than recording:

- `asciinema play file.cast` play an asciinema record file
- `asciinema upload file.cast` upload the file on asciinema.org for sharing
- `asciinema auth` manage recordings on asciinema.org account

## Troubleshooting

### Screenshot uses old screen state

See [KDE#Spectacle screenshot uses old screen state](KDE/troubleshooting.md#spectacle-screenshot-uses-old-screen-state).

### NVIDIA clipping background

If the [NVIDIA](NVIDIA.md) driver is in use and the screen recording is experiencing background clipping, enable the `ForceCompositionPipeline` setting. See [NVIDIA/Troubleshooting#Avoid screen tearing](NVIDIA/Troubleshooting.md) for details.
