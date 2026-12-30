---
title: "Omnikey Cardman 5321"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Omnikey_Cardman_5321"
license: "GFDL-1.3-or-later"
categories: ["Smartcards"]
revision: 883699
updated: "2026-08-21"
---

# Omnikey Cardman 5321

> **This article or section is a candidate for merging with [Smartcards](Smartcards.md).** **Notes:** Not enough content to justify its own page. (Discuss in [Talk:Omnikey Cardman 5321](https://wiki.archlinux.org/title/Talk:Omnikey_Cardman_5321))

This page explains how to get the Omnikey Cardman 5321 SmartCard Reader up and running.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [pcsc-tools](https://archlinux.org/packages/?name=pcsc-tools), and [omnikey_ifdokccid](https://aur.archlinux.org/packages/omnikey_ifdokccid/) (AUR) packages.

[Start](Help/Reading.md#control-of-systemd-units) `pcscd.service`.

## Test with pcsc_scan

You can test the installation by running *pcsc_scan*. If everything worked fine, you should get something like that:

```
PC/SC device scanner
V 1.4.16 (c) 2001-2009, Ludovic Rousseau <ludovic.rousseau@free.fr>
Compiled with PC/SC lite version: 1.5.5
Scanning present readers...
0: OMNIKEY CardMan 5x21 00 00
1: OMNIKEY CardMan 5x21 00 01

Sun Feb 21 18:21:05 2010
 Reader 0: OMNIKEY CardMan 5x21 00 00
  Card state: Card removed, 

Sun Feb 21 18:21:05 2010
 Reader 1: OMNIKEY CardMan 5x21 00 01
  Card state: Card removed, 

Sun Feb 21 18:21:11 2010
 Reader 1: OMNIKEY CardMan 5x21 00 01
  Card state: Card inserted, 
  ATR: 3B 89 80 01 4A 43 4F 50 34 31 56 32 32 4D

ATR: 3B 89 80 01 4A 43 4F 50 34 31 56 32 32 4D
+ TS = 3B --> Direct Convention
+ T0 = 89, Y(1): 1000, K: 9 (historical bytes)
  TD(1) = 80 --> Y(i+1) = 1000, Protocol T = 0 
-----
  TD(2) = 01 --> Y(i+1) = 0000, Protocol T = 1 
-----
+ Historical bytes: 4A 43 4F 50 34 31 56 32 32
  Category indicator byte: 4A (proprietary format)
+ TCK = 4D (correct checksum)

Possibly identified card (using /usr/share/pcsc/smartcard_list.txt):
3B 89 80 01 4A 43 4F 50 34 31 56 32 32 4D
	New Zealand e-Passport
```
