---
title: "ThinkPad ACPI Extras Driver: Hot keys"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/laptops/thinkpad-acpi.html#hot-keys"
license: "GPL-2.0-only"
part_of: "admin-guide/laptops/thinkpad-acpi.md"
---

# ThinkPad ACPI Extras Driver: Hot keys

procfs: /proc/acpi/ibm/hotkey

sysfs device attribute: hotkey\_\*

In a ThinkPad, the ACPI HKEY handler is responsible for communicating some important events and also keyboard hot key presses to the operating system. Enabling the hotkey functionality of thinkpad-acpi signals the firmware that such a driver is present, and modifies how the ThinkPad firmware will behave in many situations.

The driver enables the HKEY ("hot key") event reporting automatically when loaded, and disables it when it is removed.

The driver will report HKEY events in the following format:

```
ibm/hotkey HKEY 00000080 0000xxxx
```

Some of these events refer to hot key presses, but not all of them.

The driver will generate events over the input layer for hot keys and radio switches, and over the ACPI netlink layer for other events. The input layer support accepts the standard IOCTLs to remap the keycodes assigned to each hot key.

The hot key bit mask allows some control over which hot keys generate events. If a key is "masked" (bit set to 0 in the mask), the firmware will handle it. If it is "unmasked", it signals the firmware that thinkpad-acpi would prefer to handle it, if the firmware would be so kind to allow it (and it often doesn't!).

Not all bits in the mask can be modified. Not all bits that can be modified do anything. Not all hot keys can be individually controlled by the mask. Some models do not support the mask at all. The behaviour of the mask is, therefore, highly dependent on the ThinkPad model.

The driver will filter out any unmasked hotkeys, so even if the firmware doesn't allow disabling an specific hotkey, the driver will not report events for unmasked hotkeys.

Note that unmasking some keys prevents their default behavior. For example, if Fn+F5 is unmasked, that key will no longer enable/disable Bluetooth by itself in firmware.

Note also that not all Fn key combinations are supported through ACPI depending on the ThinkPad model and firmware version. On those ThinkPads, it is still possible to support some extra hotkeys by polling the "CMOS NVRAM" at least 10 times per second. The driver attempts to enables this functionality automatically when required.

## procfs notes

The following commands can be written to the /proc/acpi/ibm/hotkey file:

```
echo 0xffffffff > /proc/acpi/ibm/hotkey -- enable all hot keys
echo 0 > /proc/acpi/ibm/hotkey -- disable all possible hot keys
... any other 8-hex-digit mask ...
echo reset > /proc/acpi/ibm/hotkey -- restore the recommended mask
```

The following commands have been deprecated and will cause the kernel to log a warning:

```
echo enable > /proc/acpi/ibm/hotkey -- does nothing
echo disable > /proc/acpi/ibm/hotkey -- returns an error
```

The procfs interface does not support NVRAM polling control. So as to maintain maximum bug-to-bug compatibility, it does not report any masks, nor does it allow one to manipulate the hot key mask when the firmware does not support masks at all, even if NVRAM polling is in use.

## sysfs notes

> - **hotkey_bios_enabled:**
>
>   DEPRECATED, WILL BE REMOVED SOON.
>
>   Returns 0.
>
> - **hotkey_bios_mask:**
>
>   DEPRECATED, DON'T USE, WILL BE REMOVED IN THE FUTURE.
>
>   Returns the hot keys mask when thinkpad-acpi was loaded. Upon module unload, the hot keys mask will be restored to this value. This is always 0x80c, because those are the hotkeys that were supported by ancient firmware without mask support.
>
> - **hotkey_enable:**
>
>   DEPRECATED, WILL BE REMOVED SOON.
>
>   0: returns -EPERM 1: does nothing
>
> - **hotkey_mask:**
>
>   bit mask to enable reporting (and depending on the firmware, ACPI event generation) for each hot key (see above). Returns the current status of the hot keys mask, and allows one to modify it.
>
> - **hotkey_all_mask:**
>
>   bit mask that should enable event reporting for all supported hot keys, when echoed to hotkey_mask above. Unless you know which events need to be handled passively (because the firmware *will* handle them anyway), do *not* use hotkey_all_mask. Use hotkey_recommended_mask, instead. You have been warned.
>
> - **hotkey_recommended_mask:**
>
>   bit mask that should enable event reporting for all supported hot keys, except those which are always handled by the firmware anyway. Echo it to hotkey_mask above, to use. This is the default mask used by the driver.
>
> - **hotkey_source_mask:**
>
>   bit mask that selects which hot keys will the driver poll the NVRAM for. This is auto-detected by the driver based on the capabilities reported by the ACPI firmware, but it can be overridden at runtime.
>
>   Hot keys whose bits are set in hotkey_source_mask are polled for in NVRAM, and reported as hotkey events if enabled in hotkey_mask. Only a few hot keys are available through CMOS NVRAM polling.
>
>   Warning: when in NVRAM mode, the volume up/down/mute keys are synthesized according to changes in the mixer, which uses a single volume up or volume down hotkey press to unmute, as per the ThinkPad volume mixer user interface. When in ACPI event mode, volume up/down/mute events are reported by the firmware and can behave differently (and that behaviour changes with firmware version -- not just with firmware models -- as well as OSI(Linux) state).
>
> - **hotkey_poll_freq:**
>
>   frequency in Hz for hot key polling. It must be between 0 and 25 Hz. Polling is only carried out when strictly needed.
>
>   Setting hotkey_poll_freq to zero disables polling, and will cause hot key presses that require NVRAM polling to never be reported.
>
>   Setting hotkey_poll_freq too low may cause repeated pressings of the same hot key to be misreported as a single key press, or to not even be detected at all. The recommended polling frequency is 10Hz.
>
> - **hotkey_radio_sw:**
>
>   If the ThinkPad has a hardware radio switch, this attribute will read 0 if the switch is in the "radios disabled" position, and 1 if the switch is in the "radios enabled" position.
>
>   This attribute has poll()/select() support.
>
> - **hotkey_tablet_mode:**
>
>   If the ThinkPad has tablet capabilities, this attribute will read 0 if the ThinkPad is in normal mode, and 1 if the ThinkPad is in tablet mode.
>
>   This attribute has poll()/select() support.
>
> - **wakeup_reason:**
>
>   Set to 1 if the system is waking up because the user requested a bay ejection. Set to 2 if the system is waking up because the user requested the system to undock. Set to zero for normal wake-ups or wake-ups due to unknown reasons.
>
>   This attribute has poll()/select() support.
>
> - **wakeup_hotunplug_complete:**
>
>   Set to 1 if the system was waken up because of an undock or bay ejection request, and that request was successfully completed. At this point, it might be useful to send the system back to sleep, at the user's choice. Refer to HKEY events 0x4003 and 0x3003, below.
>
>   This attribute has poll()/select() support.

## input layer notes

A Hot key is mapped to a single input layer EV_KEY event, possibly followed by an EV_MSC MSC_SCAN event that shall contain that key's scan code. An EV_SYN event will always be generated to mark the end of the event block.

Do not use the EV_MSC MSC_SCAN events to process keys. They are to be used as a helper to remap keys, only. They are particularly useful when remapping KEY_UNKNOWN keys.

The events are available in an input device, with the following id:

> |         |                                                             |
> |---------|-------------------------------------------------------------|
> | Bus     | BUS_HOST                                                    |
> | vendor  | 0x1014 (PCI_VENDOR_ID_IBM) or 0x17aa (PCI_VENDOR_ID_LENOVO) |
> | product | 0x5054 ("TP")                                               |
> | version | 0x4101                                                      |

The version will have its LSB incremented if the keymap changes in a backwards-compatible way. The MSB shall always be 0x41 for this input device. If the MSB is not 0x41, do not use the device as described in this section, as it is either something else (e.g. another input device exported by a thinkpad driver, such as HDAPS) or its functionality has been changed in a non-backwards compatible way.

Adding other event types for other functionalities shall be considered a backwards-compatible change for this input device.

Thinkpad-acpi Hot Key event map (version 0x4101):

| ACPI | Scan |  |  |
|----|----|----|----|
| event | code | Key | Notes |
| 0x1001 | 0x00 | FN+F1 | • |
| 0x1002 | 0x01 | FN+F2 | IBM: battery (rare) Lenovo: Screen lock |
| 0x1003 | 0x02 | FN+F3 | Many IBM models always report this hot key, even with hot keys disabled or with Fn+F3 masked off IBM: screen lock, often turns off the ThinkLight as side-effect Lenovo: battery |
| 0x1004 | 0x03 | FN+F4 | Sleep button (ACPI sleep button semantics, i.e. sleep-to-RAM). It always generates some kind of event, either the hot key event or an ACPI sleep button event. The firmware may refuse to generate further FN+F4 key presses until a S3 or S4 ACPI sleep cycle is performed or some time passes. |
| 0x1005 | 0x04 | FN+F5 | Radio. Enables/disables the internal Bluetooth hardware and W-WAN card if left in control of the firmware. Does not affect the WLAN card. Should be used to turn on/off all radios (Bluetooth+W-WAN+WLAN), really. |
| 0x1006 | 0x05 | FN+F6 | • |
| 0x1007 | 0x06 | FN+F7 | Video output cycle. Do you feel lucky today? |
| 0x1008 | 0x07 | FN+F8 | IBM: toggle screen expand Lenovo: configure UltraNav, or toggle screen expand. On 2024 platforms replaced by 0x131f (see below) and on newer platforms (2025 +) keycode is replaced by 0x1401 (see below). |
| 0x1009 | 0x08 | FN+F9 | • |
| ... | ... | ... | ... |
| 0x100B | 0x0A | FN+F11 | • |
| 0x100C | 0x0B | FN+F12 | Sleep to disk. You are always supposed to handle it yourself, either through the ACPI event, or through a hotkey event. The firmware may refuse to generate further FN+F12 key press events until a S3 or S4 ACPI sleep cycle is performed, or some time passes. |
| 0x100D | 0x0C | FN+BACKSPACE | • |
| 0x100E | 0x0D | FN+INSERT | • |
| 0x100F | 0x0E | FN+DELETE | • |
| 0x1010 | 0x0F | FN+HOME | Brightness up. This key is always handled by the firmware in IBM ThinkPads, even when unmasked. Just leave it alone. For Lenovo ThinkPads with a new BIOS, it has to be handled either by the ACPI OSI, or by userspace. The driver does the right thing, never mess with this. |
| 0x1011 | 0x10 | FN+END | Brightness down. See brightness up for details. |
| 0x1012 | 0x11 | FN+PGUP | ThinkLight toggle. This key is always handled by the firmware, even when unmasked. |
| 0x1013 | 0x12 | FN+PGDOWN | • |
| 0x1014 | 0x13 | FN+SPACE | Zoom key |
| 0x1015 | 0x14 | VOLUME UP | Internal mixer volume up. This key is always handled by the firmware, even when unmasked. NOTE: Lenovo seems to be changing this. |
| 0x1016 | 0x15 | VOLUME DOWN | Internal mixer volume up. This key is always handled by the firmware, even when unmasked. NOTE: Lenovo seems to be changing this. |
| 0x1017 | 0x16 | MUTE | Mute internal mixer. This key is always handled by the firmware, even when unmasked. |
| 0x1018 | 0x17 | THINKPAD | ThinkPad/Access IBM/Lenovo key |
| 0x1019 | 0x18 | unknown |  |
| 0x131f | ... | FN+F8 | Platform Mode change (2024 systems). Implemented in driver. |
| 0x1401 | ... | FN+F8 | Platform Mode change (2025 + systems). Implemented in driver. |
| ... | ... | ... |  |
| 0x1020 | 0x1F | unknown |  |

The ThinkPad firmware does not allow one to differentiate when most hot keys are pressed or released (either that, or we don't know how to, yet). For these keys, the driver generates a set of events for a key press and immediately issues the same set of events for a key release. It is unknown by the driver if the ThinkPad firmware triggered these events on hot key press or release, but the firmware will do it for either one, not both.

If a key is mapped to KEY_RESERVED, it generates no input events at all. If a key is mapped to KEY_UNKNOWN, it generates an input event that includes an scan code. If a key is mapped to anything else, it will generate input device EV_KEY events.

In addition to the EV_KEY events, thinkpad-acpi may also issue EV_SW events for switches:

|                |                                                |
|----------------|------------------------------------------------|
| SW_RFKILL_ALL  | T60 and later hardware rfkill rocker switch    |
| SW_TABLET_MODE | Tablet ThinkPads HKEY events 0x5009 and 0x500A |
