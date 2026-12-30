---
title: "RepRap"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/RepRap"
license: "GFDL-1.3-or-later"
categories: ["Printers"]
revision: 823670
updated: "2024-12-22"
---

# RepRap

> **This article or section is a candidate for moving to [3D Printing](List_of_applications/Science/engineering.md#3d-printing).** **Notes:** RepRap is a project from the early days of hobbyist 3D printing and is much less relevant these days. Mention of several pieces of popular and heavily used modern software such as PrusaSlicer and OctoPrint is missing as well. It would be better to migrate to a generic 3D printing page with RepRap as a subsection. (Discuss in [Talk:RepRap](https://wiki.archlinux.org/title/Talk:RepRap))

RepRap is an open-source 3D printer project. A RepRap prints objects of plastic and is intended for rapid-prototyping, the printer itself is built with small plastic parts which can be printed out and replaced. This page explains how to install RepRap host software on Arch Linux and how to print 3D models. More information is available on the [RepRap homepage](https://www.reprap.org).

## Installation

> **Note:** Custom firmware may be available to you from your electronics supplier, it may even be pre-installed.

Many of the controller chips for RepRap are arduino based, or arduino derived (such as Melzi). Figure out what electronics you have from the RepRap [Official Electronics](https://reprap.org/wiki/%22Official%22_Electronics) page. You will also find what firmware you have on that page.

Follow the [arduino](Arduino.md) wiki page if you have an arduino based controller. Do the Installation and Configuration steps.

Install the host software by following this guide [Installing RepRap on your computer](https://reprap.org/wiki/Installing_RepRap_on_your_computer). There are alternative host software solutions which are easier to install and are described in the following sections.

## Configuration

> **Note:** If you do not have firmware installed on your electronics, you may not be able to connect via USB or control the motors.

Connect your 3D printer to your computer and run the host software. Use the host software's user interface to send commands to the printer.

> **Warning:** If you have not tested your printer previously, make sure you have your hand on the emergency stop button (your power plug). Do not let the hotend go through the hotbed, if the stepper motors do not stop when they reach the end stoppers or move the wrong way, stop the printer and check your wiring.

## Host software alternatives

See [List of applications/Science#3D printing](List_of_applications/Science/engineering.md#3d-printing).

## See also

### Calibration

- <https://youtu.be/wAL9d7FgInk>
- <http://calculator.josefprusa.cz/>
- <https://reprap.org/wiki/Calibration>
- <https://reprap.org/wiki/Triffid_Hunter%27s_Calibration_Guide>
- <https://www.thingiverse.com/thing:5573>
- <https://web.archive.org/web/20220907014303/https://sites.google.com/site/repraplogphase/calibration-of-your-reprap>

### 3D models & STL files

<https://www.thingiverse.com/>

### Manual

<http://reprapbook.appspot.com/>
