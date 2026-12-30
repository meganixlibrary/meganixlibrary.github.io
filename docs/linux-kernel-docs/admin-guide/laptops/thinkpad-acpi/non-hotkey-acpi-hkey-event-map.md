---
title: "ThinkPad ACPI Extras Driver: Non hotkey ACPI HKEY event map"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/laptops/thinkpad-acpi.html#non-hotkey-acpi-hkey-event-map"
license: "GPL-2.0-only"
part_of: "admin-guide/laptops/thinkpad-acpi.md"
---

# ThinkPad ACPI Extras Driver: Non hotkey ACPI HKEY event map

Events that are never propagated by the driver:

|        |                                                   |
|--------|---------------------------------------------------|
| 0x2304 | System is waking up from suspend to undock        |
| 0x2305 | System is waking up from suspend to eject bay     |
| 0x2404 | System is waking up from hibernation to undock    |
| 0x2405 | System is waking up from hibernation to eject bay |
| 0x5001 | Lid closed                                        |
| 0x5002 | Lid opened                                        |
| 0x5009 | Tablet swivel: switched to tablet mode            |
| 0x500A | Tablet swivel: switched to normal mode            |
| 0x5010 | Brightness level changed/control event            |
| 0x6000 | KEYBOARD: Numlock key pressed                     |
| 0x6005 | KEYBOARD: Fn key pressed (TO BE VERIFIED)         |
| 0x7000 | Radio Switch may have changed state               |

Events that are propagated by the driver to userspace:

|  |  |
|----|----|
| 0x2313 | ALARM: System is waking up from suspend because the battery is nearly empty |
| 0x2413 | ALARM: System is waking up from hibernation because the battery is nearly empty |
| 0x3003 | Bay ejection (see 0x2x05) complete, can sleep again |
| 0x3006 | Bay hotplug request (hint to power up SATA link when the optical drive tray is ejected) |
| 0x4003 | Undocked (see 0x2x04), can sleep again |
| 0x4010 | Docked into hotplug port replicator (non-ACPI dock) |
| 0x4011 | Undocked from hotplug port replicator (non-ACPI dock) |
| 0x500B | Tablet pen inserted into its storage bay |
| 0x500C | Tablet pen removed from its storage bay |
| 0x6011 | ALARM: battery is too hot |
| 0x6012 | ALARM: battery is extremely hot |
| 0x6021 | ALARM: a sensor is too hot |
| 0x6022 | ALARM: a sensor is extremely hot |
| 0x6030 | System thermal table changed |
| 0x6032 | Thermal Control command set completion (DYTC, Windows) |
| 0x6040 | Nvidia Optimus/AC adapter related (TO BE VERIFIED) |
| 0x60C0 | X1 Yoga 2016, Tablet mode status changed |
| 0x60F0 | Thermal Transformation changed (GMTS, Windows) |

Battery nearly empty alarms are a last resort attempt to get the operating system to hibernate or shutdown cleanly (0x2313), or shutdown cleanly (0x2413) before power is lost. They must be acted upon, as the wake up caused by the firmware will have negated most safety nets...

When any of the "too hot" alarms happen, according to Lenovo the user should suspend or hibernate the laptop (and in the case of battery alarms, unplug the AC adapter) to let it cool down. These alarms do signal that something is wrong, they should never happen on normal operating conditions.

The "extremely hot" alarms are emergencies. According to Lenovo, the operating system is to force either an immediate suspend or hibernate cycle, or a system shutdown. Obviously, something is very wrong if this happens.

## Brightness hotkey notes

Don't mess with the brightness hotkeys in a Thinkpad. If you want notifications for OSD, use the sysfs backlight class event support.

The driver will issue KEY_BRIGHTNESS_UP and KEY_BRIGHTNESS_DOWN events automatically for the cases were userspace has to do something to implement brightness changes. When you override these events, you will either fail to handle properly the ThinkPads that require explicit action to change backlight brightness, or the ThinkPads that require that no action be taken to work properly.
