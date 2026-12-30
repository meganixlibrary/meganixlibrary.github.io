---
title: "Hardware video acceleration"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Hardware_video_acceleration"
license: "GFDL-1.3-or-later"
aliases: ["VA-API", "Vaapi", "Video acceleration"]
categories: ["Graphics", "X server"]
revision: 886411
updated: "2026-09-28"
---

# Hardware video acceleration

[Hardware video acceleration](https://en.wikipedia.org/wiki/Graphics_processing_unit#GPU_accelerated_video_decoding_and_encoding) makes it possible for the video card to decode/encode video, thus offloading the CPU and saving power.

There are several ways to achieve this on Linux:

- [Video Acceleration API](https://en.wikipedia.org/wiki/Video_Acceleration_API) (VA-API) is a specification and open source library to provide both hardware accelerated video encoding and decoding, developed by Intel.
- [Video Decode and Presentation API for Unix](https://en.wikipedia.org/wiki/VDPAU) (VDPAU) is an open source library and API to offload portions of the video decoding process and video post-processing to the GPU video-hardware, developed by NVIDIA.
- [Advanced Media Framework SDK](https://gpuopen.com/advanced-media-framework/) (AMF) is an open source framework which allows "Optimal" access to AMD GPUs for multimedia processing, developed by AMD.
- [NVDEC](https://en.wikipedia.org/wiki/Nvidia_NVDEC)/[NVENC](https://en.wikipedia.org/wiki/Nvidia_NVENC) - NVIDIA's proprietary APIs for hardware video acceleration, used by NVIDIA GPUs from Fermi onwards.
- [Vulkan Video](https://www.khronos.org/blog/an-introduction-to-vulkan-video) is an extension of the [Vulkan](Vulkan.md) graphics API designed to support hardware-accelerated video encoding and decoding.

For comprehensive overview of driver and application support see [#Comparison tables](Hardware_video_acceleration.md#comparison-tables).

## Installation

### Intel

#### VA-API

The [Intel graphics](Intel_graphics.md) open-source driver supports VA-API:

- HD Graphics series starting from [Broadwell](https://github.com/intel/media-driver/#supported-platforms) [(2014)](https://en.wikipedia.org/wiki/Template:Intel_processor_roadmap) and newer (e.g. Intel Arc) are supported by [intel-media-driver](https://archlinux.org/packages/?name=intel-media-driver).
- GMA 4500 (2008) up to [Coffee Lake](https://en.wikipedia.org/wiki/Coffee_Lake) (2017) are supported by [libva-intel-driver](https://archlinux.org/packages/?name=libva-intel-driver).
- [Haswell Refresh](https://en.wikipedia.org/wiki/Haswell_%28microarchitecture%29#Haswell_Refresh) to Skylake VP9 decoding and Broadwell to Skylake hybrid VP8 encoding is supported by [intel-hybrid-codec-driver-git](https://aur.archlinux.org/packages/intel-hybrid-codec-driver-git/) (AUR).

> **Note:** Skylake or later also need [linux-firmware-intel](https://archlinux.org/packages/?name=linux-firmware-intel).

Also see [VAAPI supported hardware and features](https://www.intel.com/content/www/us/en/developer/articles/technical/linuxmedia-vaapi.html).

#### Vulkan Video

ANV open-source [vulkan](Vulkan.md) driver provides Vulkan Video support via [vulkan-intel](https://archlinux.org/packages/?name=vulkan-intel).

> **Note:** Enabling Vulkan Video requires additional configuration, see [#Configuring Vulkan Video](Hardware_video_acceleration.md#configuring-vulkan-video)

#### Intel Video Processing Library (Intel VPL)

For [Intel VPL](https://github.com/intel/libvpl), [install](Help/Reading.md#installation-of-packages) the base library [libvpl](https://archlinux.org/packages/?name=libvpl), and at least one of the following runtime implementations:

- [vpl-gpu-rt](https://archlinux.org/packages/?name=vpl-gpu-rt): provides support for Tiger Lake and newer GPUs
- [intel-media-sdk](https://archlinux.org/packages/?name=intel-media-sdk) (Discontinued): provides support for older Intel GPUs

### NVIDIA

The [Nouveau](Nouveau.md) open-source driver supports VA-API:

- GeForce 8 series and newer GPUs up until GeForce GTX 750 are supported by [mesa](https://archlinux.org/packages/?name=mesa).
- [Requires](https://nouveau.freedesktop.org/wiki/VideoAcceleration/#firmware) [nouveau-fw](https://aur.archlinux.org/packages/nouveau-fw/) (AUR) firmware package, presently extracted from the NVIDIA binary driver.

The [NVIDIA](NVIDIA.md) proprietary driver supports (via [nvidia-utils](https://archlinux.org/packages/?name=nvidia-utils)):

- VDPAU on [GeForce 8 series](https://en.wikipedia.org/wiki/GeForce_8_series) and newer GPUs;
- NVDEC on [Fermi](https://en.wikipedia.org/wiki/Fermi_%28microarchitecture%29) and newer GPUs [\[1\]](https://developer.download.nvidia.com/assets/cuda/files/NVIDIA_Video_Decoder.pdf);
- NVENC on [Kepler](https://en.wikipedia.org/wiki/Kepler_%28microarchitecture%29) and newer GPUs;
- Vulkan Video on [Pascal](https://en.wikipedia.org/wiki/Pascal_%28microarchitecture%29) and newer GPUs [\[2\]](https://developer.nvidia.com/vulkan/video/get-started).

### AMD/ATI

[AMD](AMDGPU.md) and [ATI](ATI.md) open-source drivers support VA-API, Vulkan Video, and AMF:

- VA-API on Radeon HD 2000 and newer GPUs via [mesa](https://archlinux.org/packages/?name=mesa).

- Vulkan Video Encode and Decode via the RADV open-source [vulkan](Vulkan.md) driver [vulkan-radeon](https://archlinux.org/packages/?name=vulkan-radeon).

- AMF (Legacy Driver) on [Fiji](https://en.wikipedia.org/wiki/Radeon_Rx_300_series) up to [RDNA 2](https://en.wikipedia.org/wiki/RDNA_2) supported by the proprietary [amf-amdgpu-pro](https://aur.archlinux.org/packages/amf-amdgpu-pro/) (AUR) driver.

- AMF (Latest Driver) on [RDNA 3](https://en.wikipedia.org/wiki/RDNA_3) and newer GPUs supported via [amf-amdgpu](https://aur.archlinux.org/packages/amf-amdgpu/) (AUR), which uses an ["All Open"](https://github.com/GPUOpen-LibrariesAndSDKs/AMF/wiki/Driver%20Linux#prerequisites) stack with [vulkan-radeon](https://archlinux.org/packages/?name=vulkan-radeon).

> **Note:**
> - [HEVC](https://en.wikipedia.org/wiki/High_Efficiency_Video_Coding) encoding may not be available on GPUs older than [Navi](https://en.wikipedia.org/wiki/Radeon_RX_5000_series).

### Translation layers

- **libvdpau-va-gl** — VDPAU driver with OpenGL/VAAPI backend. H.264 only.
  <https://github.com/i-rinat/libvdpau-va-gl> || [libvdpau-va-gl](https://archlinux.org/packages/?name=libvdpau-va-gl)

- **nvidia-vaapi-driver** — A [CUDA](General-purpose_computing_on_graphics_processing_units.md#cuda) NVDEC based backend for VA-API.
  <https://github.com/elFarto/nvidia-vaapi-driver/> || [libva-nvidia-driver](https://archlinux.org/packages/?name=libva-nvidia-driver)

> **Note:** While the [libva-nvidia-driver](https://archlinux.org/packages/?name=libva-nvidia-driver) implementation does enable hardware video decoding, current limits for NVIDIA power management mean that with default settings it actually [consumes more power than CPU video decoding](https://github.com/elFarto/nvidia-vaapi-driver/issues/74). A workaround is possible using NVIDIA driver version 580.105.08 or newer, exporting the environment variable `CUDA_DISABLE_PERF_BOOST=1`.

## Verification

Your system may work perfectly out-of-the-box without needing any configuration. Therefore it is a good idea to start with this section to see that it is the case.

> **Tip:**
> - [mpv](Mpv.md#hardware-video-acceleration) with its command-line support is great for testing hardware acceleration. Look at the log of `mpv --hwdec=auto video_filename` and see [hwdec](https://mpv.io/manual/stable/#options-hwdec) for more details.
> - Use [nvtop](https://archlinux.org/packages/?name=nvtop) to check "DEC" (decoder) usage on the top lines while playing a video, for AMD, Intel and NVIDIA.
> - For Intel GPU, use [intel-gpu-tools](https://archlinux.org/packages/?name=intel-gpu-tools) and run `intel_gpu_top` as root to monitor the GPU activity during video playback for example. The video bar being above 0% indicates GPU video decoder/encoder usage. (If [new Xe driver](Intel_graphics.md) is in use `intel_gpu_top` [will throw error](https://gitlab.freedesktop.org/drm/igt-gpu-tools/-/issues/174), so to check run `gputop`, [vcs field (Video Command Streamer)](https://dri.freedesktop.org/docs/drm/gpu/i915.html#intel-gpu-basics) above 0% indicates GPU video decoder/encoder usage.)
> - For AMD GPU, use [amdgpu_top](https://archlinux.org/packages/?name=amdgpu_top) to monitor GPU activity.
> - For any GPU, you can compare CPU usage with a tool like [htop](https://archlinux.org/packages/?name=htop). Especially for higher resolution videos (4k+), CPU usage when VA-API is enabled and working should be dramatically lower on laptops and other relatively low-power devices.

### Verifying VA-API

Verify the settings for VA-API by running `vainfo`, which is provided by [libva-utils](https://archlinux.org/packages/?name=libva-utils):

`$ vainfo`
```
libva info: VA-API version 0.39.4
libva info: va_getDriverName() returns 0
libva info: Trying to open /usr/lib/dri/i965_drv_video.so
libva info: Found init function __vaDriverInit_0_39
libva info: va_openDriver() returns 0
vainfo: VA-API version: 0.39 (libva 1.7.3)
vainfo: Driver version: Intel i965 driver for Intel(R) Skylake - 1.7.3
vainfo: Supported profile and entrypoints
      VAProfileMPEG2Simple            :	VAEntrypointVLD
      VAProfileMPEG2Simple            :	VAEntrypointEncSlice
      VAProfileMPEG2Main              :	VAEntrypointVLD
      VAProfileMPEG2Main              :	VAEntrypointEncSlice
      VAProfileH264ConstrainedBaseline:	VAEntrypointVLD
      VAProfileH264ConstrainedBaseline:	VAEntrypointEncSlice
      VAProfileH264ConstrainedBaseline:	VAEntrypointEncSliceLP
      VAProfileH264Main               :	VAEntrypointVLD
      VAProfileH264Main               :	VAEntrypointEncSlice
      VAProfileH264Main               :	VAEntrypointEncSliceLP
      VAProfileH264High               :	VAEntrypointVLD
      VAProfileH264High               :	VAEntrypointEncSlice
      VAProfileH264High               :	VAEntrypointEncSliceLP
      VAProfileH264MultiviewHigh      :	VAEntrypointVLD
      VAProfileH264MultiviewHigh      :	VAEntrypointEncSlice
      VAProfileH264StereoHigh         :	VAEntrypointVLD
      VAProfileH264StereoHigh         :	VAEntrypointEncSlice
      VAProfileVC1Simple              :	VAEntrypointVLD
      VAProfileVC1Main                :	VAEntrypointVLD
      VAProfileVC1Advanced            :	VAEntrypointVLD
      VAProfileNone                   :	VAEntrypointVideoProc
      VAProfileJPEGBaseline           :	VAEntrypointVLD
      VAProfileJPEGBaseline           :	VAEntrypointEncPicture
      VAProfileVP8Version0_3          :	VAEntrypointVLD
      VAProfileVP8Version0_3          :	VAEntrypointEncSlice
      VAProfileHEVCMain               :	VAEntrypointVLD
      VAProfileHEVCMain               :	VAEntrypointEncSlice
```

`VAEntrypointVLD` means that your card is capable to decode this format, `VAEntrypointEncSlice` means that you can encode to this format.

In this example the `i965` driver is used, as you can see in this line:

```
vainfo: Driver version: Intel i965 driver for Intel(R) Skylake - 1.7.3
```

If the following error is displayed when running `vainfo`:

```
libva info: va_openDriver() returns -1
vaInitialize failed with error code -1 (unknown libva error),exit
```

You need to configure the correct driver, see [#Configuring VA-API](Hardware_video_acceleration.md#configuring-va-api).

### Verifying VDPAU

Install [vdpauinfo](https://archlinux.org/packages/?name=vdpauinfo) to verify if the VDPAU driver is loaded correctly and retrieve a full report of the configuration:

`$ vdpauinfo`
```
display: :0   screen: 0
API version: 1
Information string: OpenGL/VAAPI backend for VDPAU

Video surface:

name   width height types
-------------------------------------------
420     4096  4096  NV12 YV12 UYVY YUYV Y8U8V8A8 V8U8Y8A8 NV24 YV24 P010 P016 Y_U_V_444_16 
422     4096  4096  NV12 YV12 UYVY YUYV Y8U8V8A8 V8U8Y8A8 NV24 YV24 P010 P016 Y_U_V_444_16 
444     4096  4096  NV12 YV12 UYVY YUYV Y8U8V8A8 V8U8Y8A8 NV24 YV24 P010 P016 Y_U_V_444_16 
420_16  4096  4096  NV12 YV12 UYVY YUYV Y8U8V8A8 V8U8Y8A8 NV24 YV24 P010 P016 Y_U_V_444_16 
422_16  4096  4096  NV12 YV12 UYVY YUYV Y8U8V8A8 V8U8Y8A8 NV24 YV24 P010 P016 Y_U_V_444_16 
444_16  4096  4096  NV12 YV12 UYVY YUYV Y8U8V8A8 V8U8Y8A8 NV24 YV24 P010 P016 Y_U_V_444_16 

Decoder capabilities:

name                        level macbs width height
----------------------------------------------------
MPEG1                          --- not supported ---
MPEG2_SIMPLE                   --- not supported ---
MPEG2_MAIN                     --- not supported ---
H264_BASELINE                  51 16384  2048  2048
H264_MAIN                      51 16384  2048  2048
H264_HIGH                      51 16384  2048  2048
VC1_SIMPLE                     --- not supported ---
VC1_MAIN                       --- not supported ---
VC1_ADVANCED                   --- not supported ---
...
```

### Verifying Vulkan Video

Install [vulkan-tools](https://archlinux.org/packages/?name=vulkan-tools) and use *vulkaninfo* to verify if the video processing extensions are available:

`$ vulkaninfo | grep VK_KHR_video_`
```
	VK_KHR_video_decode_av1                       : extension revision 1
	VK_KHR_video_decode_h264                      : extension revision 9
	VK_KHR_video_decode_h265                      : extension revision 8
	VK_KHR_video_decode_queue                     : extension revision 8
	VK_KHR_video_encode_h264                      : extension revision 14
	VK_KHR_video_encode_h265                      : extension revision 14
	VK_KHR_video_encode_queue                     : extension revision 12
	VK_KHR_video_maintenance1                     : extension revision 1
	VK_KHR_video_queue                            : extension revision 8
```

## Configuration

> **The factual accuracy of this article or section is disputed.** **Reason:** Very [Xorg](Xorg.md)-centric: what is the way to tell which value is "guessed" on [Wayland](Wayland.md)? Is it even necessary to have this step if readers are expected to have followed the previous section? (Discuss in [Talk:Hardware video acceleration](https://wiki.archlinux.org/title/Talk:Hardware_video_acceleration))

> **This article or section is out of date.** **Reason:** [mesa](https://archlinux.org/packages/?name=mesa) 25.3.0 [removed](https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/36632) VDPAU support from the open source drivers, including from the `radeonsi` driver used in this example. (Discuss in [Talk:Hardware video acceleration](https://wiki.archlinux.org/title/Talk:Hardware_video_acceleration))

Although the video driver should automatically enable hardware video acceleration support for both VA-API and VDPAU, it may be needed to configure VA-API/VDPAU manually. Only continue to this section if you went through [#Verification](Hardware_video_acceleration.md#verification).

The default driver names, used if there is no other configuration present, are guessed by the system. However, they are often hacked together and may not work. The guessed value will be printed in the [Xorg](Xorg.md) log file, which is `~/.local/share/xorg/Xorg.0.log` if rootless, or `/var/log/Xorg.0.log` if Xorg is running as root. To search the log file for the values of interest:

`$ grep -iE 'vdpau | dri driver' xorg_log_file`
```
(II) RADEON(0): [DRI2] DRI driver: radeonsi
(II) RADEON(0): [DRI2] VDPAU driver: radeonsi
```

In this case `radeonsi` is the default for both VA-API and VDPAU.

> **Note:** If you use [GDM](GDM.md), run `journalctl -b --grep='vdpau | dri driver'` as root instead.

This does not represent the *configuration* however. The values above will not change even if you override them.

### Configuring VA-API

You can override the driver for VA-API by using the `LIBVA_DRIVER_NAME` [environment variable](Environment_variables.md):

- [Intel graphics](Intel_graphics.md):
  - For [libva-intel-driver](https://archlinux.org/packages/?name=libva-intel-driver) use `i965`.
  - For [intel-media-driver](https://archlinux.org/packages/?name=intel-media-driver) use `iHD`.
- NVIDIA:
  - For [Nouveau](Nouveau.md) use `nouveau`.
  - For [NVIDIA](NVIDIA.md) NVDEC use `nvidia`.
- AMD:
  - For [AMDGPU](AMDGPU.md) driver use `radeonsi`.

> **Note:**
> - You can find the installed drivers in `/usr/lib/dri/`. They are used as `/usr/lib/dri/${LIBVA_DRIVER_NAME}_drv_video.so`.
> - Some drivers are installed several times under different names for compatibility reasons. You can see which by running `sha1sum /usr/lib/dri/* | sort`.
> - `LIBVA_DRIVERS_PATH` can be used to overrule the VA-API drivers location.
> - Since version 12.0.1 Mesa provides `radeonsi` instead of `gallium`.

### Configuring VDPAU

You can override the driver for VDPAU by using the `VDPAU_DRIVER` [environment variable](Environment_variables.md).

The correct driver name depends on your setup:

- For the open source AMD, Intel and Nouveau drivers you [need](Hardware_video_acceleration.md#failed-to-open-vdpau-backend) to set it to `va_gl`.
- For NVIDIA's proprietary version set it to `nvidia`.

> **Note:**
> - You can find the installed drivers in `/usr/lib/vdpau/`. They are used as `/usr/lib/vdpau/libvdpau_${VDPAU_DRIVER}.so`.
> - Some drivers are installed several times under different names for compatibility reasons. You can see which by running `sha1sum /usr/lib/vdpau/*`.
> - For hybrid setups (both NVIDIA and AMD), it may be necessary to set the `DRI_PRIME` [environment variable](Environment_variables.md). For more information see [PRIME](PRIME.md).

### Configuring Vulkan Video

- [Intel graphics](Intel_graphics.md): Vulkan Video support in [vulkan-intel](https://archlinux.org/packages/?name=vulkan-intel) can be enabled with the `ANV_DEBUG=video-decode,video-encode` [environment variable](Environment_variables.md). [\[3\]](https://bbs.archlinux.org/viewtopic.php?id=305668)
- [AMD](AMDGPU.md): Vulkan Video support in [vulkan-radeon](https://archlinux.org/packages/?name=vulkan-radeon) is enabled by default for VCN 2+ since Mesa 25. To force-enable experimental support on older cards, set the `RADV_EXPERIMENTAL` [environment variable](Environment_variables.md) to `video_decode,video_encode`.

> **Warning:** Note that some older GPU models do not have Vulkan Video support in [Mesa](OpenGL.md). Force-enabling experimental Vulkan Video support on such GPUs may result in crashes with some applications (for example, [mpv](https://gitlab.archlinux.org/archlinux/packaging/packages/mpv/-/issues/20#note_340586)).

### Configuring applications

Multimedia frameworks:

- [FFmpeg#Hardware video acceleration](FFmpeg.md#hardware-video-acceleration)
- [GStreamer#Hardware video acceleration](GStreamer.md#hardware-video-acceleration)

Video players:

- [Kodi#Hardware video acceleration](Kodi.md#hardware-video-acceleration)
- [MPlayer#Hardware video acceleration](MPlayer.md#hardware-video-acceleration)
- [mpv#Hardware video acceleration](Mpv.md#hardware-video-acceleration)
- [VLC media player#Hardware video acceleration](VLC_media_player.md#hardware-video-acceleration)

Web browsers:

- [Chromium#Hardware video acceleration](Chromium.md#hardware-video-acceleration)
- [Firefox#Hardware video acceleration](Firefox/configuration.md#hardware-video-acceleration)
- [GNOME/Web#Video](GNOME/Web.md#video)

Multimedia recording/streaming:

- [Open Broadcaster Software#Hardware video acceleration](Open_Broadcaster_Software.md#hardware-video-acceleration)

## Troubleshooting

### Failed to open VDPAU backend

You need to set `VDPAU_DRIVER` variable to point to correct driver. See [#Configuring VDPAU](Hardware_video_acceleration.md#configuring-vdpau).

Starting from [mesa](https://archlinux.org/packages/?name=mesa) 25.3.0 the VDPAU support was [removed](https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/36632) from the open source drivers (`d3d12`, `nouveau`, `r600`, `radeonsi` and `virtio_gpu`). If you were using any of these drivers before, you will need to replace them with one of the [#Translation layers](Hardware_video_acceleration.md#translation-layers) or configure your applications to use VA-API directly.

### VAAPI init failed

An error along the lines of `libva: /usr/lib/dri/i965_drv_video.so init failed` is encountered. This can happen because of improper detection of Wayland. One solution is to unset `$DISPLAY` so that mpv, MPlayer, VLC, etc. do not assume it is X11. Another mpv-specific solution is to add the parameter `--gpu-context=wayland`.

This error can also occur if you installed the wrong VA-API driver for your hardware.

### Video decoding corruption or distortion with AMDGPU driver

When experiencing video decoding corruption or distortion with [AMDGPU](AMDGPU.md) driver, set `allow_rgb10_configs=false` as an [environment variable](Environment_variables.md). [\[4\]](https://bugs.freedesktop.org/show_bug.cgi?id=106490)

### vainfo fails when using iHD

If you encounter the following error:

`$ vainfo`
```
Trying display: wayland
Trying display: x11
error: can't connect to X server!
Trying display: drm
libva error: dlopen of /usr/lib64/dri/iHD_drv_video.so failed: /usr/lib64/dri/iHD_drv_video.so: undefined symbol: _ZN6GmmLib16GmmClientContext9GmmGetAILEv
vainfo: VA-API version: 1.22 (libva 2.22.0)
vainfo: Driver version: Intel i965 driver for Intel(R) Coffee Lake - 2.4.1
vainfo: Supported profile and entrypoints
[...]
```

Try installing the [intel-media-driver-legacy](https://aur.archlinux.org/packages/intel-media-driver-legacy/) (AUR) instead of the non-legacy one, which works with [intel-compute-runtime-legacy](https://aur.archlinux.org/packages/intel-compute-runtime-legacy/) (AUR). [\[5\]](https://aur.archlinux.org/packages/intel-compute-runtime-legacy-bin#comment-1024408)

### vainfo fails when using a secondary GPU

If you get an error message like:

```
DRM_IOCTL_VERSION, unsupported drm device by media driver
```

especially when setting the driver via `LIBVA_DRIVER_NAME`, you will likely need to use `--display drm`.

This also allows you to check the info of GPUs without a display attached.

## Comparison tables

### VA-API drivers

| Codec | [libva-intel-driver](https://archlinux.org/packages/?name=libva-intel-driver) [\[6\]](https://github.com/01org/intel-vaapi-driver/blob/master/README) | [intel-media-driver](https://archlinux.org/packages/?name=intel-media-driver) [\[7\]](https://github.com/intel/media-driver/blob/master/README.md) | [mesa](https://archlinux.org/packages/?name=mesa) [\[8\]](https://www.x.org/wiki/RadeonFeature/) [\[9\]](https://nouveau.freedesktop.org/wiki/VideoAcceleration/) | [libva-nvidia-driver](https://archlinux.org/packages/?name=libva-nvidia-driver)<br>(NVDEC adapter) |  |
|---|---|---|---|---|---|
| **Decoding** |  |  |  |  |  |
| **MPEG-2** | GMA 4500 to Ice Lake | Broadwell and newer | Radeon HD 6000 - Radeon RX 6000<br>GeForce 8 to GTX 750 | See [#NVIDIA driver only](Hardware_video_acceleration.md#nvidia-driver-only) |  |
| **VC-1** | Sandy Bridge to Ice Lake | Broadwell and newer | Radeon HD 2000 - Radeon RX 6000<br>GeForce 9300 to GTX 750 | See [#NVIDIA driver only](Hardware_video_acceleration.md#nvidia-driver-only) |  |
| **H.264/MPEG-4 AVC** | Ironlake to Ice Lake | Broadwell and newer | Radeon HD 2000 and newer<br>GeForce 8 to GTX 750 | See [#NVIDIA driver only](Hardware_video_acceleration.md#nvidia-driver-only) |  |
| **H.265/HEVC 8bit** | Cherryview/Braswell to Ice Lake | Skylake and newer | Radeon R9 Fury and newer | See [#NVIDIA driver only](Hardware_video_acceleration.md#nvidia-driver-only) |  |
| **H.265/HEVC 10bit** | Broxton to Ice Lake | Broxton/Apollo Lake and newer | Radeon 400 and newer | See [#NVIDIA driver only](Hardware_video_acceleration.md#nvidia-driver-only) |  |
| **VP8** | Broadwell to Ice Lake | Broadwell and newer | No | See [#NVIDIA driver only](Hardware_video_acceleration.md#nvidia-driver-only) |  |
| **VP9 8bit** | Broxton to Ice Lake<br>Hybrid: Haswell refresh to Skylake¹ | Broxton/Apollo Lake and newer | Raven Ridge + Radeon RX 5000 and newer | See [#NVIDIA driver only](Hardware_video_acceleration.md#nvidia-driver-only) |  |
| **VP9 10bit & 12bit** | Kaby Lake to Ice Lake | Kaby Lake and newer | Raven Ridge + Radeon RX 5000 and newer | See [#NVIDIA driver only](Hardware_video_acceleration.md#nvidia-driver-only) |  |
| **AV1 8bit & 10bit** | No | Tiger Lake and newer | Radeon RX 6600 and higher/newer | See [#NVIDIA driver only](Hardware_video_acceleration.md#nvidia-driver-only) |  |
| **Encoding** |  |  |  |  |  |
| **MPEG-2** | Ivy Bridge to Ice Lake | Broadwell and newer<br>except Broxton/Apollo Lake | No | See [#NVIDIA driver only](Hardware_video_acceleration.md#nvidia-driver-only) | No² |
| **H.264/MPEG-4 AVC** | Sandy Bridge to Ice Lake | Broadwell and newer | Radeon HD 7000 and newer |  |  |
| **H.265/HEVC 8bit** | Skylake to Ice Lake | Skylake and newer | Radeon 400 and newer |  |  |
| **H.265/HEVC 10bit** | Kaby Lake to Ice Lake | Kaby Lake and newer | Raven Ridge + Radeon RX 5000 and newer |  |  |
| **VP8** | Cherryview/Braswell to Ice Lake<br>Hybrid: Haswell to Skylake¹ | Kaby Lake and newer | No |  |  |
| **VP9 8bit** | Kaby Lake to Ice Lake | Ice Lake and newer | No |  |  |
| **VP9 10bit & 12bit** | No | Ice Lake and newer | No |  |  |
| **AV1 8bit & 10bit** | No | Alchemist and newer | Radeon RX 7900 and higher/newer |  |  |

1. Hybrid VP8 encoder and VP9 decoder supported by [intel-hybrid-codec-driver-git](https://aur.archlinux.org/packages/intel-hybrid-codec-driver-git/) (AUR).
2. NVIDIA CUDA adapter codec support is in active development and susceptible to change [\[10\]](https://github.com/elFarto/nvidia-vaapi-driver/issues/116).

### VDPAU drivers

| Codec | Color<br>depth | [nvidia-utils](https://archlinux.org/packages/?name=nvidia-utils) | [libvdpau-va-gl](https://archlinux.org/packages/?name=libvdpau-va-gl)<br>(VA-API adapter) |
|---|---|---|---|
| **Decoding** |  |  |  |
| **MPEG-2** | **8bit** | GeForce 8 and newer | No |
| **H.263/MPEG-4 Visual** | **8bit** | GeForce 200 and newer | No |
| **VC-1** | **8bit** | GeForce 8 and newer¹ | No |
| **H.264/MPEG-4 AVC** | **8bit** | GeForce 8 and newer | See [#VA-API drivers](Hardware_video_acceleration.md#va-api-drivers) |
| **H.265/HEVC** | **8bit** | GeForce 900 and newer² | No |
| **H.265/HEVC** | **10bit** | No³ | No |
| **VP9** | **8bit** | GeForce 900 and newer² | No |
| **VP9** | **10bit/12bit** | No³ | No |
| **AV1** | **8bit** | RTX 30 series and newer⁴ | No |
| **AV1** | **10bit** | No³ | No |

1. [Except](https://en.wikipedia.org/wiki/Nvidia_PureVideo) GeForce 8800 Ultra, 8800 GTX, 8800 GTS (320/640 MB).
2. Except GeForce GTX 970 and GTX 980.
3. NVIDIA implementation is limited to 8bit streams [\[11\]](https://forums.developer.nvidia.com/t/vdpau-expose-hevc-main10-support-where-available-on-die/43163) [\[12\]](https://us.download.nvidia.com/XFree86/Linux-x86_64/410.57/README/vdpausupport.html#vdpau-implementation-limits).
4. Starting with driver version 510.[\[13\]](https://www.phoronix.com/scan.php?page=news_item&px=NVIDIA-510-Linux-Beta)

### NVIDIA driver only

| Codec | [nvidia-utils](https://archlinux.org/packages/?name=nvidia-utils) [\[14\]](https://developer.nvidia.com/nvidia-video-codec-sdk) | [nvidia-utils](https://archlinux.org/packages/?name=nvidia-utils) [\[14\]](https://developer.nvidia.com/nvidia-video-codec-sdk) |
|---|---|---|
| **Codec** | **NVDEC** | **NVENC** |
| **MPEG-2** | Fermi and newer¹ | No |
| **VC-1** | Fermi and newer¹ | No |
| **H.264/MPEG-4 AVC** | Fermi and newer¹ | Kepler and newer² |
| **H.265/HEVC 8bit** | Maxwell (GM206) and newer | Maxwell (2nd Gen) and newer |
| **H.265/HEVC 10bit** | Maxwell (GM206) and newer | Pascal and newer |
| **VP8** | Maxwell (2nd Gen) and newer | No |
| **VP9 8bit** | Maxwell (GM206) and newer | No |
| **VP9 10bit & 12bit** | Pascal and newer | No |
| **AV1 8bit & 10bit** | Ampere and newer³ | Ada Lovelace and newer |

1. Except GM108 (not supported)
2. Except GM108 and GP108 (not supported)
3. Except A100 (not supported)

### Application support

| Application | Decoding | Decoding | Decoding | Decoding | Encoding | Encoding | Encoding | Documentation |
|---|---|---|---|---|---|---|---|---|
| **Application** | **VA-API** | **VDPAU** | **NVDEC** | **Vulkan** | **VA-API** | **NVENC** | **Vulkan** | **Documentation** |
| **[FFmpeg](FFmpeg.md)** | Yes | Yes | Yes | Yes | Yes | Yes | Yes | [FFmpeg#Hardware video acceleration](FFmpeg.md#hardware-video-acceleration) |
| **[GStreamer](GStreamer.md)** | Yes | [No](https://gitlab.freedesktop.org/gstreamer/gst-plugins-bad/-/merge_requests/393) | Yes | Yes | Yes | Yes | Yes | [GStreamer#Hardware video acceleration](GStreamer.md#hardware-video-acceleration) |
| **[Kodi](Kodi.md)** | Yes | Yes | No | No | – | – | – | [Kodi#Hardware video acceleration](Kodi.md#hardware-video-acceleration) |
| **[mpv](Mpv.md)** | Yes | Yes | Yes | Yes | – | – | – | [mpv#Hardware video acceleration](Mpv.md#hardware-video-acceleration) |
| **[VLC media player](VLC_media_player.md)** | Yes | Yes | No | [No](https://code.videolan.org/videolan/vlc/-/issues/28362) | – | – | – | [VLC media player#Hardware video acceleration](VLC_media_player.md#hardware-video-acceleration) |
| **[MPlayer](MPlayer.md)** | No | Yes | No | No | – | – | – | [MPlayer#Hardware video acceleration](MPlayer.md#hardware-video-acceleration) |
| **[Chromium](Chromium.md)** | Yes | No | No | No | Yes | No | No | [Chromium#Hardware video acceleration](Chromium.md#hardware-video-acceleration) |
| **[Firefox](Firefox.md)** | Yes | No | No | [Partial](https://bugzilla.mozilla.org/show_bug.cgi?id=2053144) | [No](https://bugzilla.mozilla.org/show_bug.cgi?id=1658900) | No | No | [Firefox#Hardware video acceleration](Firefox/configuration.md#hardware-video-acceleration) |
| **[GNOME/Web](GNOME/Web.md)** | GStreamer |  |  |  | ? | ? | ? | [GNOME/Web#Video](GNOME/Web.md#video) |
