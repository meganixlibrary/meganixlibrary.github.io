---
title: "DaVinci Resolve"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/DaVinci_Resolve"
license: "GFDL-1.3-or-later"
categories: ["Audio", "Video"]
revision: 885999
updated: "2026-09-21"
---

# DaVinci Resolve

**Related articles**

- [OpenCL](General-purpose_computing_on_graphics_processing_units.md#opencl)

[Davinci Resolve](https://www.blackmagicdesign.com/products/davinciresolve/) is a proprietary video editing, color grading, color correction, visual effects, motion graphics and audio post-production application.

> **Note:** DaVinci Resolve is not officially supported by [Blackmagic Design](https://www.blackmagicdesign.com/) on most Linux distributions, including Arch Linux, except [Rocky Linux](https://rockylinux.org/). On Arch Linux, it is packaged and maintained strictly by the community via the [AUR](https://wiki.archlinux.org/title/Arch_User_Repository), and system library updates on a rolling release may cause stability issues.

## Installation

Both a limited free version and a paid (Studio) version are offered.

For the free version, [install](Help/Reading.md#installation-of-packages) [davinci-resolve](https://aur.archlinux.org/packages/davinci-resolve/) (AUR), for the Studio version, install [davinci-resolve-studio](https://aur.archlinux.org/packages/davinci-resolve-studio/) (AUR).

> **Note:** Since version 19.1.3-2, you must manually download the installer from [Blackmagic Design's official website](https://www.blackmagicdesign.com/support/family/davinci-resolve-and-fusion) and place it in the same directory as the PKGBUILD before building the package.[\[1\]](https://aur.archlinux.org/packages/davinci-resolve#comment-1008736)

To run DaVinci Resolve, it is required to use suitable OpenGL and OpenCL drivers. Open-source OpenCL drivers are supported via Mesa ([Rusticl](https://docs.mesa3d.org/rusticl.html)) for AMD cards and Intel cards. The [NixOS wiki has a compatibility matrix of supported AMD GPUs for Davinci Resolve](https://wiki.nixos.org/wiki/DaVinci%20Resolve).

**Table of OpenGL drivers**

| GPU vendor | OpenGL driver | Open Source | Documentation | Tested driver version | Works with DaVinci Resolve | Tested DR version | Notes |
|---|---|---|---|---|---|---|---|
| **AMD** | [mesa](https://archlinux.org/packages/?name=mesa) | Yes | [AMDGPU](AMDGPU.md) | 23.0.2-2 | Yes | 18.1.4-1 | On pre-Vega GPUs, if using opencl-amd and mesa, DR crashes, see [this](https://gitlab.freedesktop.org/mesa/mesa/-/issues/6256) bug report. You can instead use rocm with `ROC_ENABLE_PRE_VEGA=1` or use opencl-amd with progl.<br>Tested with Radeon RX 580.<br>Tested with Radeon PRO W6600. |
| **Intel** | [mesa](https://archlinux.org/packages/?name=mesa) | Yes | [Intel graphics](Intel_graphics.md) | 23.1.6 | Yes | 19.1.3 | Works without issues.<br>Tested with Intel Iris Xe Graphics (Alder Lake Mobile). |
| **NVIDIA** | [mesa](https://archlinux.org/packages/?name=mesa) | Yes | [Nouveau](Nouveau.md) |  | No |  |  |
| **NVIDIA** | [nvidia-utils](https://archlinux.org/packages/?name=nvidia-utils) | No | [NVIDIA](NVIDIA.md) | 575.64.05-2 | Yes | 19.1.3 | Previously tested on Optimus laptop using nvidia-xrun.<br>Tested with RTX 3060, works without issues or workarounds. |

**Table of tested [OpenCL](General-purpose_computing_on_graphics_processing_units.md#opencl) drivers**

| GPU Vendor | OpenCL driver | Open Source | Tested driver version | Works with DR | Tested DR version | Comment |
|---|---|---|---|---|---|---|
| **Neutral** | [opencl-mesa](https://archlinux.org/packages/?name=opencl-mesa) | Yes | 1:23.3.2-2 | Yes | 18.6.4-1 | Some kernel versions have [an issue with ROCm](https://github.com/ROCm/ROCm/issues/2596), but 6.1 LTS and 6.10.2 work.<br>Tested with RX 6800M. |
| **Neutral** | mesa-tkg-git | Yes | 24.0.0_devel.180705.fdbb5d58983-1 | Yes | 18.6 | DR works with rusticl now that [MR 21305](https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/21305) has been merged (commit [0a072bb3](https://gitlab.freedesktop.org/mesa/mesa/-/commit/0a072bb31c0aa99ba6f8348e0e601053b643a584)).<br>Tested with RX 7600 using `RUSTICL_ENABLE=radeonsi`. |
| **AMD** | [opencl-amd](https://aur.archlinux.org/packages/opencl-amd/) (AUR) | Mixed pro and open components | 1:5.6.0-2 | Yes | 18.5b | There is no currently AUR package with only repackaged rocm drivers from Ubuntu (this opencl-amd packages both rocm and orca). On GFX8 (RX 580 and others), the ORCA legacy driver is used by default, which itself currently requires the AMDGPU-PRO OpenGL drivers to work (see above).<br>Tested with Radeon Pro W6600 (works, even with mesa)<br>Tested with Radeon RX 580 (works, currently only with progl).<br>Tested with Radeon RX 5700 XT, 6700 XT (with mesa)<br>Addresses crashing (encounted with rocm-opencl-runtime package) when attempting to perform color correction on the color page. Tested with Radeon 7900XT. |
| **AMD** | [rocm-opencl-runtime](https://archlinux.org/packages/?name=rocm-opencl-runtime) | Yes | 5.4.3-1 | Yes | 18.1.4-1 | For GPUs older than GFX9/Vega use variable `ROC_ENABLE_PRE_VEGA=1`; works with Mesa OpenGL<br>Tested with Radeon Pro W6600<br>Tested with AMD RX580. Color correction may result in crashing (did for Radeon )7900XT), consider using opencl-amd 5.6.0-2. |
| **AMD** | [opencl-legacy-amdgpu-pro](https://aur.archlinux.org/packages/opencl-legacy-amdgpu-pro/) (AUR) | No | 22.10.1_1401426-1 | Yes, for GPUs older than Vega | 17.4.6-2 | Note that this is simply the [opencl-amd](https://aur.archlinux.org/packages/opencl-amd/) (AUR) package without the ROCm drivers.<br>Requires the AMDGPU-PRO OpenGL drivers to work.<br>Tested with Radeon RX580. |
| **Intel** | [intel-compute-runtime](https://archlinux.org/packages/?name=intel-compute-runtime) | Yes | 25.27.34303.5-1 | Yes | 19.1.3 | Works without issues.<br>Tested with Intel Iris Xe Graphics (Alder Lake Mobile). |
| **Intel** | mesa [with the cl-gl sharing MR applied](https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/21305) | Yes | 23.3.0 with MR applied | Yes | 18.6 | Works with `RUSTICL_ENABLE=iris` exported as an environment variable |
| **Intel** | [beignet](https://aur.archlinux.org/packages/beignet/) (AUR) | Yes | 1.3.2+12+gfc5f430c-2 | No |  | Core dumped |
| **Intel** | [intel-opencl](https://aur.archlinux.org/packages/intel-opencl/) (AUR) | No | 5.0.r63503-2 | No |  | Core dumped |
| **Intel** | [intel-opencl-runtime](https://aur.archlinux.org/packages/intel-opencl-runtime/) (AUR) | No | 1:18.1.0.013-2 | No |  | Core dumped |
| **Nvidia** | [opencl-nvidia](https://archlinux.org/packages/?name=opencl-nvidia) | No | 460.32.03-1 | Yes |  | Suitable, but working on cuda instead? |

> **Note:** While AMD GPU support has improved in recent versions, NVIDIA GPUs generally offer more mature hardware encoding and decoding support via NVENC in DaVinci Resolve. Performance can vary noticeably between equivalent AMD and NVIDIA hardware due to the optimization of the respective compute (CUDA vs. ROCm/OpenCL) and media stacks.

### DaVinci Resolve Checker

You can run [davinci-resolve-checker](https://github.com/Ashark/davinci-resolve-checker) script, which will tell you if your configuration is suitable for running DR (doesn't work for Intel iGPUs - says OpenCL driver is unsupported, though it does now work). In good configurations it should output:

```
All seems good. You should be able to run DaVinci Resolve successfully. 
```

### BlackMagic Design Cards

If using DeckLink, UltraStudio or Intensity cards for video capture and playback, install Desktop Video Software with the [decklink](https://aur.archlinux.org/packages/decklink/) (AUR) package.

### Manual Install

Since version 19.1.3-2 installing the AUR package out of the box no longer works. Instead clone the package (change davinci-resolve to the version you want, e.g. davinci-resolve-studio)

```
git clone https://aur.archlinux.org/davinci-resolve.git
```

and download the latest Linux version of your preferred installation from [BlackMagic's support website](https://www.blackmagicdesign.com/support/). Place the zip file in the cloned repo, beside the other files like PKGBUILD and note down the version (such as 20.0.1) at the end of the file. Also note down the output of running `sha256sum` on the downloaded zip. Now edit the PKGBUILD: Change the pkgver to your version and change the first sha256sum, leaving the other unchanged, to yours. Execute `makepkg -i` and you're ready to go.

## Tips and tricks

### Using ffmpeg encoder plug in

Install the [davinci-ffmpeg-encoder-plugin](https://aur.archlinux.org/packages/davinci-ffmpeg-encoder-plugin/) (AUR) package. New ffmpeg encoders for AV1, HEVC and AVC (that use SVT-AV1, x265, x264 software, and NVAPI for hardware) will be available through the options in the Deliver tab. Note that encoder plug ins are available in the studio version only.

### Using AAC-FDK Encoder plug in

[AAC-FDK plugin](https://github.com/hexitnz/Resolve-Linux-Studio-AAC-FDK-Encoder-plugin) provides AAC Encoding for .MOV and .MP4 containers in DaVinci Resolve Studio thus not needing to transcode the file after export. The plugin depends on the [libfdk-aac](https://archlinux.org/packages/?name=libfdk-aac) package.

### Decrease installation time

Compression of the Davinci Resolve package takes a significant amount of time because the binary is quite large. You can instruct makepkg to use a [different compression algorithm](https://wiki.archlinux.org/title/Makepkg#Use_other_compression_algorithms), which in this case disables compression altogether, speeding up the process tremendously.

```
PKGEXT='.pkg.tar'
```

### Using application in portable way

There may be reasons you may want to not install the davinci resolve package to the system. For example, you may not want such a big package to take up space in the system partition. Or you want to quickly switch between different versions of the application: free and studio, current and previous versions. To do this, just unpack the contents of the downloaded installer to a newly created directory (under your $HOME) , and directly run the opt/resolve/bin/resolve from that directory.

### Automating with scripts

DaVinci Resolve supports scripting. The free version supports launching the scripts only from within DaVinci Resolve itself, while with the Studio version you can also invoke scripts externally. To allow it, go to Preferences -> System -> General -> External scripting using. You can choose: None (similarly to Free version, only from within dr), Local (allow invokes from local host), and Network (allow invokes from remote host).

The documentation can be found in Help -> Documentation -> Developer.

### Remap keyboard modifiers used with mouse wheel for scroll and zoom

The application uses very strange bindings of keyboard modifiers for zooming and scrolling timeline. Original behavior is the following:

- shift + vertical wheel = height of tracks
- ctrl + wheel or horizontal wheel = scroll timeline
- alt + vertical wheel = zoom timeline
- no modifiers + vertical wheel = vertical scroll

By disabling “2D scroll” (in Settings → User → UI), it is possible to remap vertical wheel onto timeline scroll, with horizontal wheel losing its function (and therefore no keybindings for vertical scroll). It is impossible to customize this any more from the application, see [\[2\]](https://forum.blackmagicdesign.com/viewtopic.php?f=21&t=74515).

A workaround (working in X11 and Wayland) is to use [evsieve](Input_remap_utilities.md#evsieve). Replace `/dev/input/event3` and `/dev/input/event5` with your keyboard and mouse events in the following command:

```
# evsieve --input /dev/input/event3 grab --input /dev/input/event5 grab \
    --hook   key:leftalt:1 toggle=alt:2 \
    --hook   key:leftalt:0 toggle=alt:1 \
    --hook   key:leftctrl:1 toggle=ctrl:2 \
    --hook   key:leftctrl:0 toggle=ctrl:1 \
    --toggle rel:wheel @alt-up @alt-down id=alt \
    --map    yield rel:wheel@alt-down key:leftalt:0 key:leftctrl:1 key:leftctrl:2 rel:wheel key:leftctrl:0 key:leftalt:1 \
    --toggle rel:wheel @ctrl-up @ctrl-down id=ctrl \
    --map    yield rel:wheel@ctrl-down key:leftctrl:0 key:leftalt:1 key:leftalt:2 rel:wheel key:leftalt:0 key:leftctrl:1 \
    --block  rel:wheel_hi_res \
    --print  @alt-down @alt-up @ctrl-down @ctrl-up \
    --output create-link=/dev/input/by-id/merged-virtual-KM name="merged virtual KM"
```

Another workaround (working in X11 (and Xwayland), is worse and sometimes skips events) of this problem, you can use [IMWheel](IMWheel.md) utility. It can remap modifiers only for the application described by regular expression.

Use the following config:

`~/.imwheelrc`
```
"^resolve"

    # just wheel for scroll
    None, Up, Control_L|Button4
    None, Down, Control_L|Button5

    # crtl wheel for zoom
    Control_L, Up,   Alt_L|Button4
    Control_L, Down, Alt_L|Button5

    # alt wheel for track height
    Alt_L, Up,   Shift_L|Button4
    Alt_L, Down, Shift_L|Button5
```

Alternatively, use the following blocks:

`~/.imwheelrc`
```
"^resolve"

     # just wheel for zoom
     None, Up,   Alt_L|Button4
     None, Down, Alt_L|Button5

     # shift wheel for scroll
     Shift_L, Up, Control_L|Button4
     Shift_L, Down, Control_L|Button5
```

### Prevent prompt returning before full exit

When you exit application, the terminal prompt is returned to you, but suddenly the terminal is polluted with "Socket disconnected" message. To prevent this, pipe output of main process via `cat`. See [here](https://unix.stackexchange.com/a/698155) for explanation.

### Improving playback performance

To improve playback performance on high-resolution, graded, or heavily edited clips, enable the automatic background rendering cache by selecting **Playback > Render Cache > Smart** from the top menu.

## Troubleshooting

### Logs

DaVinci Resolve creates the log file `~/.local/share/DaVinciResolve/logs/ResolveDebug.txt` at every launch. Inspecting it can help diagnose problems.

### Application window misses title bar

There is a workaround for KDE - a window rule to force enable title bar. See [\[3\]](https://forum.blackmagicdesign.com/viewtopic.php?=21&t=56878&p=456990#p456990)

You can manually create a file describing needed window rule:

`DaVinci_Resolve_main_window_always_with_titlebar_and_frame.kwinrule`
```
[DaVinci Resolve main window always with titlebar and frame]
Description=DaVinci Resolve main window always with titlebar and frame
clientmachinematch=0
noborder=false
noborderrule=2
titlematch=0
types=1
wmclass=resolve
wmclasscomplete=false
wmclassmatch=1
```

Then go to *System Settings > Window Management > Window Rules* and import this file.

### MP4, H.264, H.265 and AAC Support

It's a misconception that DaVinci Resolve free does not support the MP4 container type. It is more accurate to say DaVinci Resolve free does not support decoding or encoding H.264 and H.265 video, regardless of the container type.

For example, an MP4 containing an AV1 video stream and MP3 or PCM audio stream, can be decoded by DaVinci Resolve free.

Neither DaVinci Resolve free or Studio versions support decoding or encoding of AAC audio streams.

For more information, see the [official Blackmagic codec documentation](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_20_Supported_Codec_List.pdf) (for DR 20, similarly: [for DR 19](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_19_Supported_Codec_List.pdf) and [18](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_18_Supported_Codec_List.pdf)).

**Table of MP4, H.264, H.265 and AAC Support**

| Release | MP4 | H.264 | H.265 | AAC | Tested Version | Notes |
|---|---|---|---|---|---|---|
| **Free** | Yes | No | No | No | 18.6.6-2 | MP4 supported provided supported codecs are being used (eg: AV1 and PCM). |
| **Studio** | Yes | Yes | Yes | No | 18.6.6-2 |  |

#### Workaround for DaVinci Resolve Free

If your MP4's video is H.264 or H.265, but audio is MP3 or PCM, you need only transcode your video to a supported codec, as the audio is already supported.

```
$ ffmpeg -i input.mp4 -c:v dnxhd -profile:v dnxhr_hq -pix_fmt yuv422p -c:a copy output.mov
```

If your MP4's video is H.264 or H.265, and the audio is AAC, you need to transcode both your video and audio to a supported codec.

```
$ ffmpeg -i input.mp4 -c:v dnxhd -profile:v dnxhr_hq -pix_fmt yuv422p -c:a alac output.mov
```

If your MP4's video is AV1, but the audio is AAC, transcode just the audio to a supported codec:

```
$ ffmpeg -i input.mp4 -c:v copy -c:a pcm_s32le output.mp4
```

If your space is limited, you could use this option (still x4..5 increase in file size) - but bear in mind, this is a lossy format so you could possibly get compression artefacts at later stages - for example, due to color correction - and **lose your work** :

```
$ ffmpeg -i input.mp4 -c:v mpeg4 -q:v 2 -c:a alac output.mp4
```

You could also use alac codec for initial recording in OBS, and then copy audio with "-c:a copy" as ffmpeg parameter, to avoid encoding.

#### Workaround for DaVinci Resolve Studio

Both H.264 and H.265 video is supported by Studio, but AAC audio is not. You can transcode the audio from the unsupported AAC format, into a supported lossless format without destructively re-compressing the video, or separating the audio from the video.

In [#See also](DaVinci_Resolve.md#see-also) section, note a link to a PDF containing an official list of supported codecs.

To transcode audio into **Apple Lossless Audio Codec** (`-c:a alac`). This is a good option if you prefer using MOV containers.

```
$ ffmpeg -i input.mp4 -c:v copy -c:a alac output.mov
```

FLAC offers just a minor compression advantage over ALAC. To transcode into FLAC, you will need to use the MKV container.

```
$ ffmpeg -i input.mp4 -c:v copy -c:a flac -compression_level 12 output.mkv
```

There's probably no real advantage to using PCM, except that MP4, MOV and MKV containers all support it, if that's important to you.

```
$ ffmpeg -i input.mp4 -c:v copy -c:a pcm_s32le output.mov
```

> **Tip:**
> - You can automate these tasks using [incron](Incron.md). It will automatically convert files appeared in a specified folder. See setup example on [this article](https://passthroughpo.st/painless-linux-video-production-part-3-organization-and-workflow/#:~:text=Auto%2DTranscode%20Your%20Footage). Another alternative is to write a resolve script for that purpose. See documentation for Resolve Scripting (linked in the [See also](DaVinci_Resolve.md#see-also) section) for more information.
> - One script for Studio is [resolve-aac-sidecars](https://github.com/jkutterer/resolve-aac-sidecars). It can generate a PCM WAV sidecar and link it to the original video through Resolve's scripting API, avoiding a video re-encode.

### HiDPI

To enable compatibility with high-resolution displays, set the following [environment variable](Environment_variables.md) accordingly:

```
QT_AUTO_SCREEN_SCALE_FACTOR=1
```

You can change UI scaling in settings: Preferences (ctrl + ,) > User tab > UI settings > UI Display Scale.

### Wine version

Some plugins are available for Windows, but not available for Linux, so you may want to use Davinci Resolve via wine. Also, wine version could potentially workaround the linux-only problem of mp4 format issues. Wine 6.5 brings [OpenCL 1.2 support](https://www.phoronix.com/scan.php?page=news_item&px=Wine-6.5-Released), which is [required](https://www.newsshooter.com/2020/11/13/blackmagic-design-davinci-resolve-17-1-released/) for DR. Unfortunately, there was no success to start DR via wine. See test results [here](https://appdb.winehq.org/objectManager.php?sClass=application&iId=17141). In 17.4.1 DR cannot see the list of available gpus (wine 6.21). Probably, need some hack to make wine present gpus to applications. In dr 18.5b1 with wine 8.7-1 I get the rocm error (5.4.3-1) that is filed [here](https://github.com/RadeonOpenCompute/ROCm-OpenCL-Runtime/issues/158#issuecomment-1529782323).

### Wrong OpenCL Version

If the application simply is not starting, even after showing installer and "tour" successfully your OpenCL Version may not match your NVIDIA driver. If you have installed nvidia-440xx make sure to install opencl-nvidia-440xx as well. A possible error message:

`~/.local/share/DaVinciResolve/logs/LogArchive/ResolveDebug_C1.txt`
```
...
OpenCL error -1001: 'Unspecified Error', GPUPropertiesUtilUnix.cpp:338
...
```

### Get back to Onboarding screen

If you are experimenting with driver installation, you may want to start from the welcome tour and onboarding screen, which checks your system and graphics card. You can achieve that by removing configs directory:

```
rm -r $HOME/.local/share/DaVinciResolve/configs
```

### Full screen preview function missing

This function is only available in the studio version. It is in menu *Workspace > Video Clean Feed*.

### No audio during video preview

DaVinci interfaces with ALSA directly, so if you use [PulseAudio](PulseAudio.md) you need to [install](Help/Reading.md#installation-of-packages) [pulseaudio-alsa](https://archlinux.org/packages/?name=pulseaudio-alsa) or [pipewire-alsa](https://archlinux.org/packages/?name=pipewire-alsa). Alternatively you can redirect it to use PulseAudio yourself by creating `asound.conf` in `/etc/` with the following content:

`/etc/asound.conf`
```
pcm.!default pulse
ctl.!default pulse
```

### No audio whatsoever with glitching audio application indicator

Depending on your audio recording device, Resolve may repeatedly fail to initialize it, and then constantly retry. The result is no audio output no matter the settings, and Resolve’s application indicator (visible in e.g. KDE’s audio settings) repeatedly appearing and disappearing very quickly. The only known solution is to remove and/or disable the offending audio input device. Resolve will work correctly with no audio input device available.

### Error code 999 on Intel/NVIDIA hybrid graphics card

"The GPU failed to perform image processing because of an error. Error Code: 999."

If the NVIDIA GPU is used in on-demand mode, you have to explicitly demand it. To enable set the following [environment variables](Environment_variables.md):

```
__NV_PRIME_RENDER_OFFLOAD=1
__GLX_VENDOR_LIBRARY_NAME=nvidia
```

> **Note:** The same environment variables may also resolve the **Your GPU memory is full** error on hybrid graphics systems with an Intel or AMD iGPU and an NVIDIA dGPU.

### Silent crash related to libcrypto.so.1.0.0

DaVinci Resolve is not starting in graphical mode. In the console, this error is thrown:

```
$ /opt/resolve/bin/resolve 
bin/resolve: error while loading shared libraries: libcrypt.so.1: cannot open shared object file: No such file or directory
```

You need to [install](Help/Reading.md#installation-of-packages) [libxcrypt-compat](https://archlinux.org/packages/?name=libxcrypt-compat).

### Missing Workflow Integrations menu

In DR Studio for Windows and Mac OS there is Workspace -> Workflow Integrations menu. Workflow Integration plugins are written in JavaScript (electron applications). As noted in documentation (you can reach it in Help -> Documentation -> Developer), Linux currently is not supported (checked in 17.4.3). They say Integration Scripts are supported in Linux, this is most probably a mistake, because they did not provided a path where to put them and still the menu is missing (it is that same Workspace -> Workflow Integrations).

### Python 3.6 not found

> **This article or section needs expansion.** **Reason:** Please help to write this section. (Discuss in [Talk:DaVinci Resolve#Python 3.6 not found problem](https://wiki.archlinux.org/title/Talk:DaVinci_Resolve#Python_3.6_not_found_problem))

When going to Workspace -> Console -> Py3 the error window appears saying "Python 3.6 not found".

One solution is the following (from [this](https://video.stackexchange.com/questions/32458/davinci-resolve-python-3-6-not-found) question):

```
env PYTHON_CONFIGURE_OPTS="--enable-shared" pyenv install 3.6.11
sudo ln -s $HOME/.pyenv/versions/3.6.11/lib/python3.6 /usr/local/lib/python3.6
sudo ln -s $HOME/.pyenv/versions/3.6.11/lib/libpython3.so /usr/local/lib/libpython3.6.so
```

In DR 18 they [say](https://forum.blackmagicdesign.com/viewtopic.php?f=21&t=158557#:~:text=support%20for%20all%20modern%20and%20future%20python%203%20versions%20for%20scripting) that all python 3 versions are supported.

### Kill hanged process

If dr hanged, fails to release a terminal when you press ctrl + c (to send sigint), and when its window is not shown and you cannot open dr again (it is saying another instance is already running), you can still fix it. Open task manager (ctrl + esc in KDE), then search for process named "GUI", then kill it (send signal 9). Now you can start dr normally.

### Use Dolphin instead of Qt File Picker

Unfortunately, DaVinci Resolve does not natively support XDG Desktop Portals yet (see the [Blackmagic Design feature request](https://forum.blackmagicdesign.com/viewtopic.php?f=33&t=149142)). As a workaround, you can use Andrew Shark's script [Import Media via Dolphin](https://gitlab.com/AndrewShark/davinci-resolve-scripts/-/blob/main/import%20media%20via%20dolphin.py).

Alternatively, the [DaVinci Resolve Smart Importer](https://github.com/wheremygit/DaVinci-Resolve-Smart-Importer) project provides a similar file-picker utility that also automatically handles AAC to FLAC audio transcoding on import. Always review external scripts before execution.

### Unable to start (onetbb/log4cxx)

The switch to [onetbb](https://archlinux.org/packages/?name=onetbb) is causing a hang with the following message:

`/opt/resolve/bin/resolve`
```
...
ActCCMessage Already in Table: Code= c005, Mode= 13, Level=  1, CmdKey= -1, Option= 0
ActCCMessage Already in Table: Code= c006, Mode= 13, Level=  1, CmdKey= -1, Option= 0
ActCCMessage Already in Table: Code= c007, Mode= 13, Level=  1, CmdKey= -1, Option= 0
ActCCMessage Already in Table: Code= 2282, Mode=  0, Level=  0, CmdKey= 8, Option= 0
PnlMsgActionStringAdapter Already in Table: Code= 615e, Mode=  0, Level=  0, CmdKey= -1, Option= 0
log4cxx: No appender could be found for logger (BtCommon).
log4cxx: Please initialize the log4cxx system properly.
...
```

One suggested workaround is to temporarily rename `/opt/intel/oneapi/compiler/2023.0.0/linux/lib/libOpenCL.so` to something else.

See the [tbb is replaced by onetbb and resolve cannot start on linux](https://forum.blackmagicdesign.com/viewtopic.php?f=21&t=177985) forum post for further discussion.

### Unable to start (libpango/glib)

Due to [the way Resolve handles libraries](https://unix.stackexchange.com/questions/743572/fedora-38-davinci-resolve-no-longer-opens-after-updating-from-fedora-37-to-38), starting the software may fail if the system libraries differ too much from the ones resolve ships.

```
/opt/resolve/bin/resolve: symbol lookup error: /usr/lib64/libpango-1.0.so.0: undefined symbol: g_string_free_and_steal
```

To circumvent it you can force Resolve to use the systems' version instead:

```
$ LD_PRELOAD="/usr/lib64/libglib-2.0.so" /opt/resolve/bin/resolve
```

Resolve may fail to launch on the first try, but it will work on subsequent attempts.

It may be resulted in a new error:

```
/opt/resolve/bin/resolve: symbol lookup error: /usr/lib/libgdk_pixbuf-2.0.so.0: undefined symbol: g_task_set_static_name
```

As of 2024-05-23, the fix for that \`g_task_set_static_name\` error is ([source for solution in Arch forum](https://bbs.archlinux.org/viewtopic.php?id=295687)):

```
$ LD_PRELOAD="/usr/lib/libgio-2.0.so /usr/lib/libgmodule-2.0.so" /opt/resolve/bin/resolve
```

Another workaround is to remove a few libs from Resolve's directory. This way Resolve will be forced to use system libs, not the ones packaged with it. See also the AUR comments for the packages and the PKGBUILD itself for more information on this trick.

```
/opt/resolve/libs/libglib-2.0.so*
/opt/resolve/libs/libgio-2.0.so*
/opt/resolve/libs/libgmodule-2.0.so*
```

### Unable to start (libc++)

Starting from version 21.0b3, the bundled libc++ libraries can, similarly to the aforementioned libpango/glib issue, cause the following error:

```
/opt/resolve/bin/resolve: symbol lookup error: /opt/resolve/bin/resolve: undefined symbol: _ZNSt3__117bad_function_callD1Ev
```

To circumvent it you can force Resolve to use the systems' version instead:

```
$ LD_PRELOAD="/usr/lib64/libc++.so.1" /opt/resolve/bin/resolve
```

Resolve may fail to launch on the first try, but it will work on subsequent attempts.

Another workaround is to remove the lib from Resolve's directory. This way Resolve will be forced to use system lib, not the one packaged with it.

```
/opt/resolve/libs/libc++.so.1
```

### Unable to start (wayland)

In a [wayland](Wayland.md) session, environment variable `QT_QPA_PLATFORM=wayland` may be already set to enable other QT programs to launch with Wayland support. However, DaVinci Resolve will fail to launch with the following error:

```
qt.qpa.plugin: Could not find the Qt platform plugin "wayland" in ""
This application failed to start because no Qt platform plugin could be initialized. Reinstalling the application may fix this problem.
```

DaVinci Resolve can instead be forced to use [X11](Xorg.md) when launched with:

```
QT_QPA_PLATFORM=xcb /opt/resolve/bin/resolve
```

### Exiting “successfully” at start

DaVinci Resolve may be unable to start, yet never exit abnormally (exit code 0) and not produce log files. The standard output of `/opt/resolve/bin/resolve` is something like this:

```
ActCCMessage Already in Table: Code= c005, Mode= 13, Level=  1, CmdKey= -1, Option= 0
ActCCMessage Already in Table: Code= c006, Mode= 13, Level=  1, CmdKey= -1, Option= 0
ActCCMessage Already in Table: Code= c007, Mode= 13, Level=  1, CmdKey= -1, Option= 0
ActCCMessage Already in Table: Code= 2282, Mode=  0, Level=  0, CmdKey= 8, Option= 0
log4cxx: No appender could be found for logger (BtCommon).
log4cxx: Please initialize the log4cxx system properly.
```

This state is usually related to lock files. Resolve uses lock files in `/tmp` to check for a running instance. For a variety of reasons, if Resolve didn’t exit properly the last time around, this lock file will hang around and prevent any new instance of Resolve starting up.

The lock file has the naming scheme `qtsingleapp-DaVinc-xxx-lockfile` where xxx is some kind of hexadecimal ID. You can manually remove this lock file and Resolve should start up again.

### Unable to download extras

When using the **Extras Download Manager** to download AI Voice Training data or other additions, all downloads immediately fail with Status **Download failed**. This is due to a [hardcoded TLS certificate path](https://forum.blackmagicdesign.com/viewtopic.php?f=40&t=218788#p1141546) in Resolve. You can manually add a symlink to get the internal downloader to work.

```
mkdir -p /etc/pki/
ln -s /etc/ssl /etc/pki/tls
```

Extras are stored in **/opt/resolve/Extras/**, make sure there is enough space left and the account used to start Resolve has write permission.

### Cannot activate license. Please try again later

This error sometimes occurs when activating Davinci Resolve Studio for the first time after a fresh install or update. This can usually be fixed by executing

```
sudo chmod -R 7777 /opt/resolve/.license/
```

Otherwise if you still have the .license folder from your previous installation the issue can also be fixed by copying it over.

### Installed fonts do not show up in DaVinci Resolve

DaVinci Resolve’s “Text” object only attempts to load [fonts](Fonts.md) installed on the system-wide `/usr/share/fonts` or `/usr/local/share/fonts` folder. However, the “Text+” object (which is also used for text in Fusion compositions) only loads fonts from `/usr/share/fonts`.

If you aren't finding a font that you installed, check if it is installed in `/usr/share/fonts` (system-wide fonts) instead of `/usr/local/share/fonts/` (system-wide fonts) or `~/.local/share/fonts` (user fonts). It is possible to create a symlink inside `/usr/share/fonts` that points to `/usr/local/share/fonts`. However, this is **not recommended**, as this directory is managed by [pacman](https://wiki.archlinux.org/title/Pacman) and may lead to conflicts with font packages.

### Crash when clicking key in Fusion tab

Fusion seems to require the US-locales, add them and generate locales [Locale#Generating locales](Locale.md#generating-locales) :

`/etc/locale.gen`
```
...
en_US.UTF-8 UTF-8
...
```

### Playback only possible in Fairlight

DaVinci Resolve with a Radeon 6700 XT (probably similar cards too) seems to need [opencl-amd](https://aur.archlinux.org/packages/opencl-amd/) (AUR) and doesn’t work with [rocm-opencl-runtime](https://archlinux.org/packages/?name=rocm-opencl-runtime).

## See also

- [NixOS Wiki entry](https://wiki.nixos.org/wiki/DaVinci_Resolve) for Resolve with complementary troubleshooting notes.
- [Post](https://forum.blackmagicdesign.com/viewtopic.php?f=21&t=56878&p=456990#p456924) on Davinci Resolve forum with tested configurations.
- PDF with list of [Supported Formats and Codecs](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_20_Supported_Codec_List.pdf) for DaVinci Resolve 20 ([link for DR 19](https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_19_Supported_Codec_List.pdf); appears to be missing for DR 21)
- [Support center](https://www.blackmagicdesign.com/support/family/davinci-resolve-and-fusion) containing direct links to download each Resolve version, all manuals (see Latest Support Notes column), and “what’s new” notes.
- [ResolveDevDoc](https://resolvedevdoc.readthedocs.io/en/latest/) - unofficial documentation for scripting. Formatted with readthedocs and is prettier to read and search than in original txt file.
- [pydavinci](https://github.com/pedrolabonia/pydavinci) - a reworked resolve scripting api
- [Puget Systems DaVinci Resolve GPU Hardware Recommendations](https://www.pugetsystems.com/solutions/video-editing-workstations/davinci-resolve/hardware-recommendations/#gpu) - Benchmarks and analysis of NVIDIA vs AMD GPU performance.
