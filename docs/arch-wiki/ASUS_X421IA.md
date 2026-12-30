---
title: "ASUS X421IA"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/ASUS_X421IA"
license: "GFDL-1.3-or-later"
categories: ["ASUS"]
revision: 830912
updated: "2025-04-05"
---

# ASUS X421IA

| Hardware | PCI/USB ID | Working? |
|---|---|---|
| GPU |  | Yes |
| Wireless |  | Yes |
| Audio |  | Yes |
| Touchpad |  | Yes |
| Fingerprint sensor |  | No |
| Camera |  | Yes |
| Card Reader |  | Yes |
| Bluetooth |  | Yes |

This article contains information about running Linux on the laptop ASUS X421IA which are known as [ASUS Vivobook S14 M433](https://www.asus.com/my/Laptops/ASUS-VivoBook-S14-M433IA/) in Malaysia. The laptop are almost fully functional on Linux out of the box, requiring a few tweaks to meet a user's basic needs.

## Booting into Linux

### Secure boot

In order to boot Arch (or any OS not supporting [Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md)), enter the UEFI parameters by holding `F2` (or `ESC` key and then selecting "Firmware Setup"), then navigate with the keyboard arrows to the "Security" tab and set "Secure Boot" to Off.

### Fast startup

If you are planning to dual boot with Windows, it is advisable to disable Fast Startup in the UEFI menu at the "Boot" tab. For more information, see [Fast Startup](Dual_boot_with_Windows.md#fast-startup-and-hibernation).

## Hardware

### Battery charge threshold

See [Laptop/ASUS#Battery charge threshold](Laptop/ASUS.md#battery-charge-threshold).

## Limitation

> **The factual accuracy of this article or section is disputed.** **Reason:** The limitations below are mostly updated as of 2020-07-31 (kernel 5.7.11) and may not be subjected to all models. (Discuss in [Talk:ASUS X421IA](https://wiki.archlinux.org/title/Talk:ASUS_X421IA))

### Suspend and Hibernation

Unfortunately, [Suspend to RAM](Power_management/Suspend_and_hibernate.md) is not available in this model. The supported suspension methods are suspend to idle and hibernate. To wake from suspend, simply press any keyboard keys other than the power button. Note that suspend may not work consistently. See [#Freezing issue](ASUS_X421IA.md#freezing-issue).

> **Note:** As the laptop does not suspend fully, it may overheat so do not leave the laptop unsupervised. Alternatively, [hibernation](Power_management/Suspend_and_hibernate.md#hibernation) works fine and the laptop is able to boot up quickly (~3s with boot screen).

### Fingerprint sensor

The fingerprint sensor (available to some models) are too small to be able to be enrolled and used successfully.

### Fan speed control

Full fan speed control is not supported in this laptop. Only `pwm1_enable` is available for the `asus-nb-wmi` driver which can be set to 2 for automatic and 0 for maximum fan speed (6000 RPM). See [Fan speed control#ASUS laptops](Fan_speed_control.md#asus-laptops).

## Troubleshooting

### Freezing issue

> **The factual accuracy of this article or section is disputed.** **Reason:** Not tested fully yet, will be updated in the future (Discuss in [Talk:ASUS X421IA](https://wiki.archlinux.org/title/Talk:ASUS_X421IA))

Under certain circumstances (such as gaming or resuming from suspend), the screen may freeze and the user are not able to do anything except doing a force reboot. Before proceeding, make sure that the kernel, [AMDGPU](AMDGPU.md), AMD [microcode](Microcode.md) and BIOS is updated.

#### Gaming

```
kernel: [drm:amdgpu_dm_atomic_commit_tail [amdgpu]] *ERROR* Waiting for fences timed out!
kernel: [drm:amdgpu_job_timedout [amdgpu]] *ERROR* ring gfx timeout, but soft recovered
```

If you encounter freezing and the above error log while gaming, try adding `amdgpu.noretry=0` to the [kernel parameters](Kernel_parameters.md). See [freedesktop issue](https://gitlab.freedesktop.org/drm/amd/-/issues/934).

#### Resuming from suspend

```
kernel: amdgpu 0000:03:00.0: [drm:amdgpu_ib_ring_tests [amdgpu]] *ERROR* IB test failed on gfx
kernel: [drm:process_one_work] *ERROR* ib ring test failed
```

If you encounter freezing and the above error log while resuming from suspend (particularly when suspend time is longer), try adding `amd_iommu=on iommu=pt` to the [kernel parameters](Kernel_parameters.md). See [kernel issue](https://bugzilla.kernel.org/show_bug.cgi?id=204241).

### Backlight brightness cannot be restored at boot

```
Failed to start Load/Save Screen Backlight Brightness of backlight:amdgpu_bl0
```

If the backlight brightness cannot be restored at boot and is therefore always set to a value of 100% or (close to) 0%, you can add `fbcon=nodefer` as a workaround to the [kernel parameters](Kernel_parameters.md). See [kernel issue](https://bugzilla.kernel.org/show_bug.cgi?id=210263).

## Tips and tricks

There are a few ways that can be done to improve the battery life and performance of laptop. In order to achieve this, see:

- BIOS update - It is generally recommended to update BIOS, as it usually brings performance, power-saving and security features.
- [Power Saving](Power_management.md) - List of general recommendations to increase battery life.
- [Improving performance](Improving_performance.md) - List of general recommendations to increase performance.
- [SSD](Solid_state_drive.md) - Tips and tricks for Solid State Drives.
