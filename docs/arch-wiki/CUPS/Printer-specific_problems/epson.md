---
title: "CUPS/Printer-specific problems: Epson"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/CUPS/Printer-specific_problems#Epson"
license: "GFDL-1.3-or-later"
categories: ["Printers"]
revision: 886201
updated: "2026-09-25"
part_of: "CUPS/Printer-specific_problems.md"
---

# CUPS/Printer-specific problems: Epson

## Inkjet

Most models are covered by the official Epson Inkjet Printer Driver for Linux, either [epson-inkjet-printer-escpr](https://aur.archlinux.org/packages/epson-inkjet-printer-escpr/) (AUR) or [epson-inkjet-printer-escpr2](https://aur.archlinux.org/packages/epson-inkjet-printer-escpr2/) (AUR), which are sets of CUPS drivers for printers using the ESC/P-R or ESC/P-R 2 specifications of the [ESC/P](https://en.wikipedia.org/wiki/ESC/P) protocol, respectively.

Drivers using the original ESC/P protocol are distributed across multiple packages:

| Printers | Driver/filter |
|---|---|
| ME 340, Stylus NX130, Stylus SX130, Stylus TX130, Stylus TX133, Stylus TX135 | [epson-inkjet-printer-201101w](https://aur.archlinux.org/packages/epson-inkjet-printer-201101w/) (AUR) |
| PX-7V | [epson-inkjet-printer-201102j](https://aur.archlinux.org/packages/epson-inkjet-printer-201102j/) (AUR) |
| R2000 | [epson-inkjet-printer-201102w](https://aur.archlinux.org/packages/epson-inkjet-printer-201102w/) (AUR) |
| PX-403A | [epson-inkjet-printer-201103j](https://aur.archlinux.org/packages/epson-inkjet-printer-201103j/) (AUR) |
| K300, WorkForce K301 | [epson-inkjet-printer-201104w](https://aur.archlinux.org/packages/epson-inkjet-printer-201104w/) (AUR) |
| PX-434A | [epson-inkjet-printer-201105j](https://aur.archlinux.org/packages/epson-inkjet-printer-201105j/) (AUR) |
| ME OFFICE 570W, Stylus NX330, Stylus NX430, Stylus SX430W, Stylus SX435W, Stylus SX440W, Stylus SX445W, Stylus TX430W, Stylus TX435W | [epson-inkjet-printer-201105w](https://aur.archlinux.org/packages/epson-inkjet-printer-201105w/) (AUR) |
| PX-204, PX-504A | [epson-inkjet-printer-201106j](https://aur.archlinux.org/packages/epson-inkjet-printer-201106j/) (AUR) |
| ME OFFICE 940FW, Stylus NX530, Stylus NX635, Stylus SX535WD, Stylus Office BX535WD, Stylus Office BX630FW, Stylus Office BX635FWD, WorkForce 545, WorkForce 645 | [epson-inkjet-printer-201106w](https://aur.archlinux.org/packages/epson-inkjet-printer-201106w/) (AUR) |
| Stylus Office BX935FWD, WorkForce 845 | [epson-inkjet-printer-201107w](https://aur.archlinux.org/packages/epson-inkjet-printer-201107w/) (AUR) |
| PX-404A | [epson-inkjet-printer-201108j](https://aur.archlinux.org/packages/epson-inkjet-printer-201108j/) (AUR) |
| ME OFFICE 535, Stylus NX230, Stylus SX230, Stylus SX235W, Stylus TX230W, Stylus TX235, Stylus TX235W | [epson-inkjet-printer-201108w](https://aur.archlinux.org/packages/epson-inkjet-printer-201108w/) (AUR) |
| Stylus Office BX305FW Plus, WorkForce 435 | [epson-inkjet-printer-201109w](https://aur.archlinux.org/packages/epson-inkjet-printer-201109w/) (AUR) |
| PX-1600F | [epson-inkjet-printer-201110j](https://aur.archlinux.org/packages/epson-inkjet-printer-201110j/) (AUR) |
| WF-7510, WF-7511, WF-7515 | [epson-inkjet-printer-201110w](https://aur.archlinux.org/packages/epson-inkjet-printer-201110w/) (AUR) |
| EP-704A | [epson-inkjet-printer-201111j](https://aur.archlinux.org/packages/epson-inkjet-printer-201111j/) (AUR) |
| Artisan 635 | [epson-inkjet-printer-201111w](https://aur.archlinux.org/packages/epson-inkjet-printer-201111w/) (AUR) |
| EP-804A, EP-804AR, EP-804AW, EP-904A, EP-904F | [epson-inkjet-printer-201112j](https://aur.archlinux.org/packages/epson-inkjet-printer-201112j/) (AUR) |
| Artisan 730, Artisan 837, Stylus Photo PX730WD, Stylus Photo PX830FWD, Stylus Photo TX730WD | [epson-inkjet-printer-201112w](https://aur.archlinux.org/packages/epson-inkjet-printer-201112w/) (AUR) |
| PX-B700, PX-B750F | [epson-inkjet-printer-201113j](https://aur.archlinux.org/packages/epson-inkjet-printer-201113j/) (AUR) |
| WP-4010, WP-4011, WP-4015, WP-4020, WP-4022, WP-4023, WP-4025, WP-4090, WP-4091, WP-4092, WP-4095, WP-4511, WP-4515, WP-4520, WP-4521, WP-4525, WP-4530, WP-4531, WP-4532, WP-4533, WP-4535, WP-4540, WP-4545, WP-4590, WP-4592, WP-4595 | [epson-inkjet-printer-201113w](https://aur.archlinux.org/packages/epson-inkjet-printer-201113w/) (AUR) |
| EP-4004 | [epson-inkjet-printer-201114j](https://aur.archlinux.org/packages/epson-inkjet-printer-201114j/) (AUR) |
| Artisan 1430, Stylus Photo 1430W, Stylus Photo 1500W | [epson-inkjet-printer-201114w](https://aur.archlinux.org/packages/epson-inkjet-printer-201114w/) (AUR) |
| PX-1200, PX-1700F | [epson-inkjet-printer-201115j](https://aur.archlinux.org/packages/epson-inkjet-printer-201115j/) (AUR) |
| WF-7010, WF-7011, WF-7012, WF-7015, WF-7520, WF-7521, WF-7525 | [epson-inkjet-printer-201115w](https://aur.archlinux.org/packages/epson-inkjet-printer-201115w/) (AUR) |
| PX-1004 | [epson-inkjet-printer-201116j](https://aur.archlinux.org/packages/epson-inkjet-printer-201116j/) (AUR) |
| XP-302, XP-303, XP-305, XP-306, XP-402, XP-403, XP-405, XP-406 | [epson-inkjet-printer-201201w](https://aur.archlinux.org/packages/epson-inkjet-printer-201201w/) (AUR) |
| XP-30, XP-33, XP-102, XP-103, XP-202, XP-203, XP-205, XP-207 | [epson-inkjet-printer-201202w](https://aur.archlinux.org/packages/epson-inkjet-printer-201202w/) (AUR) |
| PX-405A, PX-435A | [epson-inkjet-printer-201203j](https://aur.archlinux.org/packages/epson-inkjet-printer-201203j/) (AUR) |
| ME-303, ME-401, XP-300, XP-400, XP-401 | [epson-inkjet-printer-201203w](https://aur.archlinux.org/packages/epson-inkjet-printer-201203w/) (AUR) |
| PX-045A | [epson-inkjet-printer-201204j](https://aur.archlinux.org/packages/epson-inkjet-printer-201204j/) (AUR) |
| ME-301, XP-100, XP-101, XP-104, XP-200, XP-201, XP-204 | [epson-inkjet-printer-201204w](https://aur.archlinux.org/packages/epson-inkjet-printer-201204w/) (AUR) |
| EP-705A | [epson-inkjet-printer-201205j](https://aur.archlinux.org/packages/epson-inkjet-printer-201205j/) (AUR) |
| ME-10, ME-101 | [epson-inkjet-printer-201206w](https://aur.archlinux.org/packages/epson-inkjet-printer-201206w/) (AUR) |
| L110, L111, L210, L211, L300, L301, L303, L350, L351, L353, L355, L356, L550, L551, L555 | [epson-inkjet-printer-201207w](https://aur.archlinux.org/packages/epson-inkjet-printer-201207w/) (AUR) |
| XP-600, XP-601, XP-605, XP-700, XP-701, XP-702, XP-800, XP-801, XP-802 | [epson-inkjet-printer-201208w](https://aur.archlinux.org/packages/epson-inkjet-printer-201208w/) (AUR) |
| EP-805A, EP-805AR, EP-805AW, EP-905A, EP-905F | [epson-inkjet-printer-201209j](https://aur.archlinux.org/packages/epson-inkjet-printer-201209j/) (AUR) |
| XP-750, XP-850 | [epson-inkjet-printer-201209w](https://aur.archlinux.org/packages/epson-inkjet-printer-201209w/) (AUR) |
| EP-775A, EP-775AW | [epson-inkjet-printer-201210j](https://aur.archlinux.org/packages/epson-inkjet-printer-201210j/) (AUR) |
| PX-105, PX-505F, PX-535F | [epson-inkjet-printer-201211j](https://aur.archlinux.org/packages/epson-inkjet-printer-201211j/) (AUR) |
| WF-2010, WF-2510, WF-2520, WF-2521, WF-2528, WF-2530, WF-2531, WF-2532, WF-2538, WF-2540, WF-2541, WF-2548 | [epson-inkjet-printer-201211w](https://aur.archlinux.org/packages/epson-inkjet-printer-201211w/) (AUR) |
| PX-205, PX-605F, PX-675F | [epson-inkjet-printer-201212j](https://aur.archlinux.org/packages/epson-inkjet-printer-201212j/) (AUR) |
| WF-3010, WF-3011, WF-3012, WF-3520, WF-3521, WF-3530, WF-3531, WF-3540, WF-3541 | [epson-inkjet-printer-201212w](https://aur.archlinux.org/packages/epson-inkjet-printer-201212w/) (AUR) |
| PX-K701, PX-K751F | [epson-inkjet-printer-201213j](https://aur.archlinux.org/packages/epson-inkjet-printer-201213j/) (AUR) |
| WP-M4011, WP-M4015, WP-M4023, WP-M4090, WP-M4095, WP-M4521, WP-M4525, WP-M4533, WP-M4590, WP-M4595 | [epson-inkjet-printer-201213w](https://aur.archlinux.org/packages/epson-inkjet-printer-201213w/) (AUR) |
| PX-K150 | [epson-inkjet-printer-201214j](https://aur.archlinux.org/packages/epson-inkjet-printer-201214j/) (AUR) |
| WF-M1030, WF-M1560, WF-M1561 | [epson-inkjet-printer-201214w](https://aur.archlinux.org/packages/epson-inkjet-printer-201214w/) (AUR) |
| M100, M101, M105, M200, M201, M205 | [epson-inkjet-printer-201215w](https://aur.archlinux.org/packages/epson-inkjet-printer-201215w/) (AUR) |
| XP-312, XP-313, XP-315, XP-412, XP-413, XP-415 | [epson-inkjet-printer-201301w](https://aur.archlinux.org/packages/epson-inkjet-printer-201301w/) (AUR) |
| XP-212, XP-213, XP-215, XP-217 | [epson-inkjet-printer-201302w](https://aur.archlinux.org/packages/epson-inkjet-printer-201302w/) (AUR) |
| PX-436A | [epson-inkjet-printer-201303j](https://aur.archlinux.org/packages/epson-inkjet-printer-201303j/) (AUR) |
| XP-310, XP-410 | [epson-inkjet-printer-201303w](https://aur.archlinux.org/packages/epson-inkjet-printer-201303w/) (AUR) |
| PX-046A | [epson-inkjet-printer-201304j](https://aur.archlinux.org/packages/epson-inkjet-printer-201304j/) (AUR) |
| XP-211, XP-214, XP-216 | [epson-inkjet-printer-201304w](https://aur.archlinux.org/packages/epson-inkjet-printer-201304w/) (AUR) |
| EP-976A3 | [epson-inkjet-printer-201305j](https://aur.archlinux.org/packages/epson-inkjet-printer-201305j/) (AUR) |
| XP-950 | [epson-inkjet-printer-201305w](https://aur.archlinux.org/packages/epson-inkjet-printer-201305w/) (AUR) |
| EP-306, EP-806AB, EP-806AR, EP-806AW, EP-906F | [epson-inkjet-printer-201306j](https://aur.archlinux.org/packages/epson-inkjet-printer-201306j/) (AUR) |
| EP-706A, EP-776A | [epson-inkjet-printer-201307j](https://aur.archlinux.org/packages/epson-inkjet-printer-201307j/) (AUR) |
| XP-610, XP-710, XP-810 | [epson-inkjet-printer-201308w](https://aur.archlinux.org/packages/epson-inkjet-printer-201308w/) (AUR) |
| XP-510 | [epson-inkjet-printer-201309w](https://aur.archlinux.org/packages/epson-inkjet-printer-201309w/) (AUR) |
| L120 | [epson-inkjet-printer-201310w](https://aur.archlinux.org/packages/epson-inkjet-printer-201310w/) (AUR) |
| ET-14000, L1300 | [epson-inkjet-printer-201311w](https://aur.archlinux.org/packages/epson-inkjet-printer-201311w/) (AUR) |
| L1800 | [epson-inkjet-printer-201312w](https://aur.archlinux.org/packages/epson-inkjet-printer-201312w/) (AUR) |
| L130, L132, L220, L222, L310, L312, L360, L362, L365, L366, L455, L456 | [epson-inkjet-printer-201401w](https://aur.archlinux.org/packages/epson-inkjet-printer-201401w/) (AUR) |
| L380, L382 | [epson-inkjet-printer-201601w](https://aur.archlinux.org/packages/epson-inkjet-printer-201601w/) (AUR) |
| L1210, L1250, L3200, L3210 | [epson-inkjet-printer-202101w](https://aur.archlinux.org/packages/epson-inkjet-printer-202101w/) (AUR) |
| Artisan 725, Artisan 835, Stylus Photo PX720WD, Stylus Photo PX820FWD, Stylus Photo TX720WD, Stylus Photo TX820FWD | [epson-inkjet-printer-artisan-725-835-series](https://aur.archlinux.org/packages/epson-inkjet-printer-artisan-725-835-series/) (AUR) |
| EP-302 | [epson-inkjet-printer-ep-302](https://aur.archlinux.org/packages/epson-inkjet-printer-ep-302/) (AUR) |
| EP-702A | [epson-inkjet-printer-ep-702a](https://aur.archlinux.org/packages/epson-inkjet-printer-ep-702a/) (AUR) |
| EP-703A | [epson-inkjet-printer-ep-703a](https://aur.archlinux.org/packages/epson-inkjet-printer-ep-703a/) (AUR) |
| EP-774A, EP-803A, EP-803AW, EP-903A, EP-903F | [epson-inkjet-printer-ep-803a-903f-series](https://aur.archlinux.org/packages/epson-inkjet-printer-ep-803a-903f-series/) (AUR) |
| EP-802A, EP-902A | [epson-inkjet-printer-ep-902a-series](https://aur.archlinux.org/packages/epson-inkjet-printer-ep-902a-series/) (AUR) |
| K100, K200, WorkForce K101 | [epson-inkjet-printer-k100-k200-series](https://aur.archlinux.org/packages/epson-inkjet-printer-k100-k200-series/) (AUR) |
| L100, L101, L200, L201 | [epson-inkjet-printer-l100l200](https://aur.archlinux.org/packages/epson-inkjet-printer-l100l200/) (AUR) |
| L800 | [epson-inkjet-printer-l800](https://aur.archlinux.org/packages/epson-inkjet-printer-l800/) (AUR) |
| L805 | [epson-inkjet-printer-l805](https://aur.archlinux.org/packages/epson-inkjet-printer-l805/) (AUR) |
| ME 10, ME 32, ME 33, ME 35, ME 320, ME 330, ME 350, Stylus N10, Stylus N11, Stylus NX125, Stylus NX127, Stylus S22, Stylus SX125, Stylus T12, Stylus T13, Stylus T22, Stylus T22E, Stylus T25, Stylus TX120, Stylus TX121, Stylus TX123, Stylus TX125, Stylus TX129 | [epson-inkjet-printer-n10-nx127](https://aur.archlinux.org/packages/epson-inkjet-printer-n10-nx127/) (AUR) |
| ME OFFICE 560W, Stylus NX420, Stylus SX420W, Stylus SX425W, Stylus TX420W | [epson-inkjet-printer-nx420](https://aur.archlinux.org/packages/epson-inkjet-printer-nx420/) (AUR) |
| PX-20000 | [epson-inkjet-printer-px-20000](https://aur.archlinux.org/packages/epson-inkjet-printer-px-20000/) (AUR) |
| PX-402A | [epson-inkjet-printer-px-402a](https://aur.archlinux.org/packages/epson-inkjet-printer-px-402a/) (AUR) |
| PX-502A | [epson-inkjet-printer-px-502a](https://aur.archlinux.org/packages/epson-inkjet-printer-px-502a/) (AUR) |
| PX-203, PX-503A, PX-603F | [epson-inkjet-printer-px-503a-203-series](https://aur.archlinux.org/packages/epson-inkjet-printer-px-503a-203-series/) (AUR) |
| PX-5V | [epson-inkjet-printer-px-5v](https://aur.archlinux.org/packages/epson-inkjet-printer-px-5v/) (AUR) |
| PX-602F | [epson-inkjet-printer-px-602f](https://aur.archlinux.org/packages/epson-inkjet-printer-px-602f/) (AUR) |
| PX-673F | [epson-inkjet-printer-px-673f](https://aur.archlinux.org/packages/epson-inkjet-printer-px-673f/) (AUR) |
| PX-F8000, PX-F10000 | [epson-inkjet-printer-px-f8000-f10000-series](https://aur.archlinux.org/packages/epson-inkjet-printer-px-f8000-f10000-series/) (AUR) |
| PX-H7000, PX-H9000 | [epson-inkjet-printer-px-h7000-h9000-series](https://aur.archlinux.org/packages/epson-inkjet-printer-px-h7000-h9000-series/) (AUR) |
| PX-K100 | [epson-inkjet-printer-px-k100](https://aur.archlinux.org/packages/epson-inkjet-printer-px-k100/) (AUR) |
| SC-P10000, SC-P20000 | [epson-inkjet-printer-sc-p20k10k-jp](https://aur.archlinux.org/packages/epson-inkjet-printer-sc-p20k10k-jp/) (AUR) |
| SC-P10000, SC-P20000 | [epson-inkjet-printer-sc-p20k10k-ww](https://aur.archlinux.org/packages/epson-inkjet-printer-sc-p20k10k-ww/) (AUR) |
| SC-P5000 | [epson-inkjet-printer-sc-p5000-jp](https://aur.archlinux.org/packages/epson-inkjet-printer-sc-p5000-jp/) (AUR) |
| SC-P5000 | [epson-inkjet-printer-sc-p5000-ww](https://aur.archlinux.org/packages/epson-inkjet-printer-sc-p5000-ww/) (AUR) |
| SC-P5300 | [epson-inkjet-printer-sc-p5300](https://aur.archlinux.org/packages/epson-inkjet-printer-sc-p5300/) (AUR) |
| SC-P7500, SC-P9500 | [epson-inkjet-printer-sc-p7500p9500](https://aur.archlinux.org/packages/epson-inkjet-printer-sc-p7500p9500/) (AUR) |
| SC-P6500, SC-P6500D, SC-P8500D, SC-P8500DL, SC-P8500DM | [epson-inkjet-printer-sc-p8500d](https://aur.archlinux.org/packages/epson-inkjet-printer-sc-p8500d/) (AUR) |
| SC-P6000, SC-P7000, SC-P8000, SC-P9000 | [epson-inkjet-printer-sc-p9k8k7k6k-jp](https://aur.archlinux.org/packages/epson-inkjet-printer-sc-p9k8k7k6k-jp/) (AUR) |
| SC-P6000, SC-P7000, SC-P8000, SC-P9000 | [epson-inkjet-printer-sc-p9k8k7k6k-ww](https://aur.archlinux.org/packages/epson-inkjet-printer-sc-p9k8k7k6k-ww/) (AUR) |
| SC-T2100 | [epson-inkjet-printer-sc-t2100](https://aur.archlinux.org/packages/epson-inkjet-printer-sc-t2100/) (AUR) |
| SC-T3100M | [epson-inkjet-printer-sc-t3100m](https://aur.archlinux.org/packages/epson-inkjet-printer-sc-t3100m/) (AUR) |
| SC-T3100, SC-T5100 | [epson-inkjet-printer-sc-t3100t5100](https://aur.archlinux.org/packages/epson-inkjet-printer-sc-t3100t5100/) (AUR) |
| SC-T3400, SC-T5400 | [epson-inkjet-printer-sc-t3400t5400](https://aur.archlinux.org/packages/epson-inkjet-printer-sc-t3400t5400/) (AUR) |
| SC-T3050, SC-T5050, SC-T7050 | [epson-inkjet-printer-sc-t3k5k7k-jp](https://aur.archlinux.org/packages/epson-inkjet-printer-sc-t3k5k7k-jp/) (AUR) |
| SC-T3000, SC-T3070, SC-T3080, SC-T5000, SC-T5070, SC-T5080, SC-T7000, SC-T7070, SC-T7080 | [epson-inkjet-printer-sc-t3k5k7k-ww](https://aur.archlinux.org/packages/epson-inkjet-printer-sc-t3k5k7k-ww/) (AUR) |
| SC-T5100M | [epson-inkjet-printer-sc-t5100m](https://aur.archlinux.org/packages/epson-inkjet-printer-sc-t5100m/) (AUR) |
| SC-T3700D, SC-T5700D, SC-T5700DM, SC-T7700D, SC-T7700DL, SC-T7700DM | [epson-inkjet-printer-sc-t7700d](https://aur.archlinux.org/packages/epson-inkjet-printer-sc-t7700d/) (AUR) |
| SC-T3200, SC-T5200, SC-T7200, SC-T5200D, SC-T7200D | [epson-inkjet-printer-sc-tx200-jp](https://aur.archlinux.org/packages/epson-inkjet-printer-sc-tx200-jp/) (AUR) |
| SC-T3200, SC-T3270, SC-T3280, SC-T5200, SC-T5270, SC-T5280, SC-T7200, SC-T7270, SC-T7280, SC-T5200D, SC-T5270D, SC-T5280D, SC-T7200D, SC-T7270D, SC-T7280D | [epson-inkjet-printer-sc-tx200-ww](https://aur.archlinux.org/packages/epson-inkjet-printer-sc-tx200-ww/) (AUR) |
| Stylus NX110, Stylus NX115, Stylus SX110, Stylus SX115, Stylus TX110, Stylus TX111, Stylus TX112, Stylus TX113, Stylus TX115, Stylus TX117, Stylus TX119 | [epson-inkjet-printer-stylus-nx110-series](https://aur.archlinux.org/packages/epson-inkjet-printer-stylus-nx110-series/) (AUR) |
| ME OFFICE 650FN, Stylus Office BX310FN, Stylus Office TX510FN, Stylus Office TX515FN, WorkForce 310 | [epson-inkjet-printer-stylus-office-tx510fn-series](https://aur.archlinux.org/packages/epson-inkjet-printer-stylus-office-tx510fn-series/) (AUR) |
| Stylus SX610FW, Stylus Office BX610FW, Stylus Office TX610FW, WorkForce 610, WorkForce 615 | [epson-inkjet-printer-stylus-office-tx610fw-series](https://aur.archlinux.org/packages/epson-inkjet-printer-stylus-office-tx610fw-series/) (AUR) |
| Stylus Photo PX660 | [epson-inkjet-printer-stylus-photo-px660-series](https://aur.archlinux.org/packages/epson-inkjet-printer-stylus-photo-px660-series/) (AUR) |
| Artisan 710, Artisan 810, Stylus Photo PX710W, Stylus Photo PX810FW, Stylus Photo TX710W, Stylus Photo TX810FW | [epson-inkjet-printer-stylus-photo-px810fw-series](https://aur.archlinux.org/packages/epson-inkjet-printer-stylus-photo-px810fw-series/) (AUR) |
| Stylus Photo R3000 | [epson-inkjet-printer-stylus-photo-r3000](https://aur.archlinux.org/packages/epson-inkjet-printer-stylus-photo-r3000/) (AUR) |
| Artisan 50, Stylus Photo P50, Stylus Photo R330, Stylus Photo T50, Stylus Photo T59, Stylus Photo T60 | [epson-inkjet-printer-stylus-photo-t50-series](https://aur.archlinux.org/packages/epson-inkjet-printer-stylus-photo-t50-series/) (AUR) |
| Stylus Photo PX650, Stylus Photo TX650, Stylus Photo TX659 | [epson-inkjet-printer-stylus-photo-tx650-series](https://aur.archlinux.org/packages/epson-inkjet-printer-stylus-photo-tx650-series/) (AUR) |
| Stylus Pro 11880, Stylus Pro 11880C | [epson-inkjet-printer-stylus-pro-11880-series](https://aur.archlinux.org/packages/epson-inkjet-printer-stylus-pro-11880-series/) (AUR) |
| Stylus Pro 4450 | [epson-inkjet-printer-stylus-pro-4450-series](https://aur.archlinux.org/packages/epson-inkjet-printer-stylus-pro-4450-series/) (AUR) |
| Stylus Pro 4880, Stylus Pro 4880C | [epson-inkjet-printer-stylus-pro-4880-series](https://aur.archlinux.org/packages/epson-inkjet-printer-stylus-pro-4880-series/) (AUR) |
| Stylus Pro 4900, Stylus Pro 4910 | [epson-inkjet-printer-stylus-pro-4900-series](https://aur.archlinux.org/packages/epson-inkjet-printer-stylus-pro-4900-series/) (AUR) |
| Stylus Pro 7700, Stylus Pro 7710, Stylus Pro 9700, Stylus Pro 9710 | [epson-inkjet-printer-stylus-pro-7700-9700-series](https://aur.archlinux.org/packages/epson-inkjet-printer-stylus-pro-7700-9700-series/) (AUR) |
| Stylus Pro 7890, Stylus Pro 7908, Stylus Pro 9890, Stylus Pro 9908 | [epson-inkjet-printer-stylus-pro-7890-9890-series](https://aur.archlinux.org/packages/epson-inkjet-printer-stylus-pro-7890-9890-series/) (AUR) |
| Stylus S21, Stylus T21, Stylus T24, Stylus T27 | [epson-inkjet-printer-stylus-s21-series](https://aur.archlinux.org/packages/epson-inkjet-printer-stylus-s21-series/) (AUR) |
| Stylus NX510, Stylus NX515, Stylus SX510W, Stylus SX515W, Stylus TX550W | [epson-inkjet-printer-stylus-tx550w-series](https://aur.archlinux.org/packages/epson-inkjet-printer-stylus-tx550w-series/) (AUR) |
| ME OFFICE 520, ME OFFICE 620F, Stylus NX220, Stylus SX218, Stylus TX220, Stylus TX228, Stylus Office BX305F, Stylus BX305FW, Stylus TX320F, Stylus TX325F, WorkForce 320, WorkForce 323, WorkForce 325 | [epson-inkjet-printer-workforce-320-sx218](https://aur.archlinux.org/packages/epson-inkjet-printer-workforce-320-sx218/) (AUR) |
| Stylus Office BX320FW, Stylus Office TX525FW, WorkForce 520, WorkForce 525 | [epson-inkjet-printer-workforce-525](https://aur.archlinux.org/packages/epson-inkjet-printer-workforce-525/) (AUR) |
| ME OFFICE 82WD, ME OFFICE 85ND, ME OFFICE 900WD, ME OFFICE 960FWD, Stylus NX625, Stylus SX525WD, Stylus SX620FW, Stylus TX560WD, Stylus Office B42WD, Stylus BX525WD, Stylus BX625FWD, Stylus TX620FWD, WorkForce 60, WorkForce 625, WorkForce 630, WorkForce 633, WorkForce 635, WorkForce T42WD | [epson-inkjet-printer-workforce-635-nx625-series](https://aur.archlinux.org/packages/epson-inkjet-printer-workforce-635-nx625-series/) (AUR) |
| Stylus Office BX925, WorkForce 840 | [epson-inkjet-printer-workforce-840-series](https://aur.archlinux.org/packages/epson-inkjet-printer-workforce-840-series/) (AUR) |
| **Printers** | **Driver/filter** |

## Laser

Some printers require a PPD file, which can be obtained from [Epson's driver download page](https://download.ebz.epson.net/dsc/search/01/search/?OSC=LX). Others are supported through packaged drivers:

| Printers | Driver/filter | Notes |
|---|---|---|
| LP-M8180A, LP-M8180F | [epson-laser-printer-lp-m8180f](https://aur.archlinux.org/packages/epson-laser-printer-lp-m8180f/) (AUR) |  |
| LP-S180D | [epson-laser-printer-lp-s180d](https://aur.archlinux.org/packages/epson-laser-printer-lp-s180d/) (AUR) |  |
| LP-S180DN | [epson-laser-printer-lp-s180dn](https://aur.archlinux.org/packages/epson-laser-printer-lp-s180dn/) (AUR) |  |
| LP-S2290, LP-S3290, LP-S3590, LP-S4290 | [epson-laser-printer-lp-s4290](https://aur.archlinux.org/packages/epson-laser-printer-lp-s4290/) (AUR) |  |
| LP-S6160 | [epson-laser-printer-lp-s6160](https://aur.archlinux.org/packages/epson-laser-printer-lp-s6160/) (AUR) |  |
| LP-S7160 | [epson-laser-printer-lp-s7160](https://aur.archlinux.org/packages/epson-laser-printer-lp-s7160/) (AUR) |  |
| LP-S7180, LP-S8180 | [epson-laser-printer-lp-s8180](https://aur.archlinux.org/packages/epson-laser-printer-lp-s8180/) (AUR) |  |
| **Printers** | **Driver/filter** | **Notes** |

## TM Series

| Printers | Driver/filter | Notes |
|---|---|---|
| TM-U220 | [epson-tm-series-printer-impact-receipt](https://aur.archlinux.org/packages/epson-tm-series-printer-impact-receipt/) (AUR) |  |
| TM-H6000IV | [epson-tm-series-printer-impact-slip](https://aur.archlinux.org/packages/epson-tm-series-printer-impact-slip/) (AUR) |  |
| TM-m30, TM-T88VI, TM-H6000V | [epson-tm-series-printer-thermal-receipt](https://aur.archlinux.org/packages/epson-tm-series-printer-thermal-receipt/) (AUR) |  |
| **Printers** | **Driver/filter** | **Notes** |

## Utilities

### Epson Printer Utility

[epson-printer-utility](https://aur.archlinux.org/packages/epson-printer-utility/) (AUR) provides a graphical interface for managing Epson printers. It can be used to check ink levels, view error messages and other printer status information, perform nozzle checks and head cleanings, and manage print settings. The utility integrates with CUPS and is designed to complement the ESC/P-R driver packages.

### escputil

escputil is part of the [gutenprint](https://archlinux.org/packages/?name=gutenprint) package, and performs some utility functions on Epson printers such as nozzle cleaning.

### ReInkPy

This is a Python utility that allows resetting of the Waste Ink Counters (WIC), in case of a message similar to "A printer's ink pad is at the end of its service life".

The [ReInkPy repo on Codeberg](https://codeberg.org/atufi/reinkpy) contains instructions to install and use, but one should replace `pip` with `pipx` from [python-pipx](https://archlinux.org/packages/?name=python-pipx) to install the utility in a virtual environment.

Note that physical servicing (either by replacing the Ink Pad tray with a new one or by manually cleaning the pad) might actually be needed. This utility merely resets the internal counters that act as a heuristic as to when to change the pads.

### mtink

This is a printer status monitor which enables to get the remaining ink quantity, to print test patterns, to reset printer and to clean nozzle. It use an intuitive graphical user interface.

### Stylus-toolbox

This is a GUI using escputil and cups drivers. It supports nearly all USB printer of Epson and displays ink quantity, can clean and align print heads and print test patterns.

## Adding missing paper sizes

Some of the PPD files in [epson-inkjet-printer-escpr2](https://aur.archlinux.org/packages/epson-inkjet-printer-escpr2/) (AUR) are missing paper size definitions for media that is supported by the printers and the filter. It is relatively straightforward to add the missing media types to the PPD files.

To begin, download the PKGBUILD for [epson-inkjet-printer-escpr2](https://aur.archlinux.org/packages/epson-inkjet-printer-escpr2/) (AUR). Once in the directory with the PKGBUILD, download and extract the source of the package by running:

```
$ makepkg --nobuild
```

Change directory to `src/epson-inkjet-printer-escpr2-$PKGVER`. Open the file `src/optBase.h` in a text editor for reference.

Identify the PPD used by your printer in the `ppd` directory. For example, a Workforce 7710 printer uses `Epson-WF-7710_Series-epson-escpr2-en.ppd`. Let us call it `your_ppd_filename`. Convert the relevant PPD to a PPD compiler source file using the `ppdi` utility from the [cups](https://archlinux.org/packages/?name=cups) package.

```
$ ppdi -o your_ppd_filename.drv ppd/your_ppd_filename.ppd
```

Open the newly-created `your_ppd_filename.drv` in a text editor. Identify the section of the file with a lot of lines starting with `CustomMedia`. Duplicate one such line to modify. For example:

```
CustomMedia "Legal/US Legal" 612.00 1008.00 8.40 8.40 8.40 8.40 "<</PageSize[612.00 1008.00]/ImagingBBox null>>setpagedevice" "<</PageRegion[612.00 1008.00]/ImagingBBox null>>setpagedevice"
```

The pair of numbers `612.00 1008.00` represents the width and height of the paper in inches, multiplied by 72. Replace all three instances of these numbers with the dimensions of the paper you want to add. For example to add 11"x17" paper, replace the numbers with `792.00 1224.00`.

The string `"Legal/US Legal"` identifies the paper. On the left side of the slash, `Legal` is a magic identifier that the filter uses to identify the paper size. Replace it with the one you want to use. Refer to the `mediaSizeData` array in `optBase.h` for a list of possible values. The string to the right of the slash can be set to any human-readable value.

If you want to enable borderless printing for a paper size, prefix the magic identifier string you just found with the letter T. So `Letter` would become `TLetter`. Additionally, change the four numbers `8.40 8.40 8.40 8.40` to `0.00 0.00 0.00 0.00`.

For example, I was able to add 11x17 paper to the PPD for a Workforce 7710 by adding the following lines:

```
CustomMedia "USB/US B(11x17 in)" 792.00 1224.00 8.40 8.40 8.40 8.40 "<</PageSize[792.00 1224.00]/ImagingBBox null>>setpagedevice" "<</PageRegion[792.00 1224.00]/ImagingBBox null>>setpagedevice"
CustomMedia "TUSB/US B(11x17 in) (Borderless)" 792.00 1224.00 0.00 0.00 0.00 0.00 "<</PageSize[792.00 1224.00]/ImagingBBox null>>setpagedevice" "<</PageRegion[792.00 1224.00]/ImagingBBox null>>setpagedevice"
```

Once you have added your custom size, recompile `your_ppd_filename.drv` into a PPD file with ppdc (also from [cups](https://archlinux.org/packages/?name=cups)):

```
$ ppdc your_ppd_filename.drv
```

This will create a ppd file in the `ppd` directory with a file name derived from the `PCFileName` parameter in `your_ppd_filename.drv`. You can test this file by uploading it to the CUPS web interface, or install it permanently by overwriting the original PPD file and making the package with `makepkg`.
