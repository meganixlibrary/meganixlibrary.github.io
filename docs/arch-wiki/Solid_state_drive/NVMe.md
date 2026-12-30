---
title: "Solid state drive/NVMe"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/Solid_state_drive/NVMe"
license: "GFDL-1.3-or-later"
aliases: ["NVM Express", "NVMe", "Solid State Drives/NVMe"]
categories: ["Storage"]
revision: 887571
updated: "2026-10-12"
---

# Solid state drive/NVMe

> **This article or section is a candidate for moving to [NVMe](NVMe.md).** **Notes:** The NVMe specification supports rotational media (HDDs) too. (Discuss in [Talk:Solid state drive/NVMe](https://wiki.archlinux.org/title/Talk:Solid_state_drive/NVMe))

**Related articles**

- [Solid state drive](../Solid_state_drive.md)

[NVM Express](https://en.wikipedia.org/wiki/NVM_Express) (NVMe) is a specification for accessing [SSDs](../Solid_state_drive.md) attached through the PCI Express bus. As a logical device interface, NVM Express has been designed from the ground up, capitalizing on the low latency and parallelism of PCI Express SSDs, and mirroring the parallelism of contemporary CPUs, platforms and applications.

## Installation

NVMe devices should show up as `/dev/nvme*`. See [Device file#NVMe](../Device_file.md#nvme) for an explanation on their naming.

Extra userspace NVMe tools can be found in [nvme-cli](https://archlinux.org/packages/?name=nvme-cli).

See [Solid state drive](../Solid_state_drive.md) for supported filesystems, maximizing performance, minimizing disk reads/writes, etc.

## Management

> **Note:** This section was adapted from [\[1\]](https://nvmexpress.org/open-source-nvme-management-utility-nvme-command-line-interface-nvme-cli/).

List all the NVMe SSDs attached with name, serial number, size, LBA format and serial:

```
# nvme list
```

List information about a drive and features it supports in a human-friendly way:

```
# nvme id ctrl -H /dev/nvme0
```

> **Tip:** In order to make sense of the abbreviations used, see reference section "Identify Controller data structure" in the relevant [NVMe specification](https://nvmexpress.org/developers/nvme-specification/), (e.g. bottom of page 172 for the 1.4a specification).

List information about a namespace and features it supports:

> **Note:** Namespaces are the construct in NVMe technology that hold user data. An NVMe controller can have multiple namespaces attached to it. Most NVMe SSDs today just use a single namespace, but multi-tenant applications, virtualization and security have use cases for multiple namespaces.

```
# nvme id ns /dev/nvme0n1
```

> **Tip:** In order to make sense of the abbreviations used, see reference section "Identify Namespace data structure" in the relevant [NVMe specification](https://nvmexpress.org/developers/nvme-specification/) (e.g. page 163 for the 1.4a specification).

Output the NVMe error log page:

```
# nvme log error /dev/nvme0
```

> **Tip:** Look for output where error count does not equal 0 to find out if there are any errors in the error log.

Delete a namespace:

> **Warning:** This command will delete all data on the specified namespace. Use with caution!

```
# nvme ns delete /dev/nvme0n1
```

Create a new namespace, e.g creating a smaller size namespace to overprovision an SSD for improved endurance, performance, and latency:

```
# nvme ns create /dev/nvme0
```

See `nvme help` and [nvme(1)](https://man.archlinux.org/man/nvme.1) for a list of all commands along with a terse description.

### SMART

Output the NVMe SMART log page for health status, temp, endurance, and more:

```
# nvme log smart /dev/nvme0
```

> **Tip:** Use the `-H` option to output even more information, e.g. `nvme log smart -H /dev/nvme0`.

[smartmontools](../S.M.A.R.T.md) has [experimental support](https://www.smartmontools.org/wiki/NVMe_Support#SmartmontoolsNVMesupport1) for NVMe. See the [smartmontools NVMe wiki article](https://www.smartmontools.org/wiki/NVMe_Support) for a list of currently implemented features and [this article](https://www.percona.com/blog/2017/02/09/using-nvme-command-line-tools-to-check-nvme-flash-health/) for contextual information about the output.

### Secure erase

See [Solid state drive/Memory cell clearing#NVMe drive](Memory_cell_clearing.md#nvme-drive).

### Firmware update

> **Warning:** Device node assignment (e.g. `/dev/nvme0`, `/dev/nvme1`) is arbitrary. If your system has multiple drives with the same naming scheme, double-check that you are performing the firmware upgrade on the correct drive.

#### Generic

Firmware can be managed using [nvme-cli](https://archlinux.org/packages/?name=nvme-cli). To display available slots and check whether Slot 1 is read-only:

`# nvme log fw /dev/nvme0`
```
Firmware Log for device:nvme0
afi  : 0x11
frs1 : 0x32303132345a3553 (S5Z42102)
frs2 : 0x32303132345a3553 (S5Z42102)
```

`# nvme id ctrl /dev/nvme0 -H | grep Firmware`
```
  [9:9] : 0x1	Firmware Activation Notices Supported
  [4:4] : 0x1	Firmware Activate Without Reset Supported
  [3:1] : 0x2	Number of Firmware Slots
  [0:0] : 0	Firmware Slot 1 Read/Write
```

Download and commit firmware to specified slot. In the example below, firmware is first committed without activation (`-a 0`). Next, an existing image is activated (`-a 2`). Refer to the [NVMe specification](https://nvmexpress.org/wp-content/uploads/NVM-Express-1_4b-2020.09.21-Ratified.pdf) for details on firmware commit *action* values.

`# nvme fw download -f S5Z42_fw_S5Z42105.bin /dev/nvme0`
```
Firmware download success
```

`# nvme fw commit -s 2 -a 0 /dev/nvme0`
```
Success committing firmware action:0 slot:2
```

`# nvme log fw /dev/nvme0`
```
Firmware Log for device:nvme0
afi  : 0x21
frs1 : 0x32303132345a3553 (S5Z42102)
frs2 : 0x35303132345a3553 (S5Z42105)
```

`# nvme fw commit -s 2 -a 2 /dev/nvme0`
```
Success committing firmware action:2 slot:2
```

Finally reset the controller to load the new firmware:

> **Note:** If `Firmware Activate Without Reset` is marked as supported as in the example above, this step may not be necessary.

```
# nvme reset /dev/nvme0
```

This can also be done manually if needed:

```
# echo 1 > /sys/class/nvme/nvme0/reset_controller
```

#### Intel/Solidigm

After Intel SSD business was acquired by SK Hynix[\[2\]](https://news.solidigm.com/en-WW/212943-sk-hynix-completes-the-first-phase-of-intel-nand-and-ssd-business-acquisition)[\[3\]](https://www.anandtech.com/show/17134/intel-sells-ssd-business-to-sk-hynix-as-new-subsidiary-solidigm), its "Memory and Storage Tool" (Intel MAS) lost support for SSDs and can now only be used to manage Optane devices.[\[4\]](https://www.intel.com/content/www/us/en/download/19520/intel-memory-and-storage-tool-cli-command-line-interface.html)

Solidigm, the US subsidiary formed from Intel's SSD business acquisition, provides a new utility to manage former Intel SSDs: *"The Solidigm Storage Tool, also called SST, assists with managing Solidigm SSDs. It provides access to drive information and health, SMART Attributes, Firmware Updates, diagnostic scans, and secure erase."*[\[5\]](https://www.solidigm.com/content/solidigm/us/en/support-page/drivers-downloads/ka-00085.html)

Install [solidigm-sst-storage-tool-cli](https://aur.archlinux.org/packages/solidigm-sst-storage-tool-cli/) (AUR), then check whether your drive has an update available:

`# sst show -ssd`
```
- ABCD012345NS512A -

Capacity : 512.11 GB (512,110,190,592 bytes)
DevicePath : /dev/nvme0n1
DeviceStatus : Healthy
Firmware : 004C
FirmwareUpdateAvailable : 005C
Index : 0
MaximumLBA : 1000215215
ModelNumber : INTEL SSDPEKNW512G8
ProductFamily : Intel SSD 660p Series
SMARTEnabled : True
SectorDataSize : 512
SerialNumber : ABCD012345NS512A
```

If so execute the `load` command as follows, using the index value given in the previous command:

`# sst load -ssd index`
```
WARNING! You have selected to update the drives firmware! 
Proceed with the update? (Y|N): Y
Updating firmware...
Firmware update successful
```

For more information, refer to the user guide provided on the tool's aforementioned official page.

#### Kingston

Kingston does not provide separate firmware downloads on their website, instead referring users to a Windows only utility. Firmware files appear to use a predictable naming scheme based on the firmware revision:

https://media.kingston.com/support/downloads/**S5Z42105.zip**

Then proceed with the [generic flashing instructions](NVMe.md#generic).

#### Samsung

##### Using Samsung Magician Software

> **Note:** It is the official and recommended way to update the firmware of your Samsung device.

Next to "Samsung Magician Software" for Windows users, Samsung also provides SSD firmware as bootable ISO images:

<https://semiconductor.samsung.com/consumer-storage/support/tools/>

They can be written onto a bootable CD or USB drive, or you can unpack the image and do everything live:

```
$ curl -OL https://samsung.com/.../xxx.iso
$ bsdtar -xf xxx.iso initrd
$ bsdtar -xf initrd root
# ./root/fumagician/fumagician
```

You need to reboot for the firmware update to take effect.

##### Using nvme-cli

Instead of using the manufacturer's program you might prefer to use [nvme-cli](https://archlinux.org/packages/?name=nvme-cli).

> **Warning:** The following way of obtaining and flashing the SSD firmware is not officially supported by Samsung. It might brick your drive and you might lose all your data. Proceed at your own risk.

As of January 2025, the firmware files on the ISO are encrypted by an AES key hidden inside the `fumagician` binary [\[6\]](https://github.com/chrivers/samsung-firmware-magic)[\[7\]](https://github.com/linux-nvme/nvme-cli/issues/2298#issuecomment-2566547697). You will find two encrypted files next to it:

`$ ls -1 root/fumagician/*.enc`
```
root/fumagician/2B2QKXG7.enc
root/fumagician/DSRD.enc
```

The actual firmware file is:

1. encrypted by an AES key,
2. then it is inserted into a ZIP file,
3. and the ZIP file is encrypted again, yielding the `2B2QKXG7.enc` file. The exact file name may differ between SSD models.

You first need to determine the AES key used. The key can be extracted from the `fumagician` utility by running [\[8\]](https://github.com/Qwertylex/samdecrypt.sh/blob/a1bc854f565eb3733585a1b551a1990bfd7b7854/README.md)

`$ strings root/fumagician/fumagician | grep -E '^[A-Za-z0-9+/]{42}[AEIMQUYcgkosw048]=$' | base64 -d | xxd -p -c 32`
```
bde8eedf5d75327b516decd4d2723209697c4c3e30550d98253319076b4d649a
```

You can then use the [samdecrypt.sh](https://github.com/Qwertylex/samdecrypt.sh/blob/a1bc854f565eb3733585a1b551a1990bfd7b7854/samdecrypt.sh) utility to decrypt the file. First, insert the key found above into the script. Then, decrypt the ZIP file (the result will be written into `root/fumagician/2B2QKXG7.bin`):

```
$ ./samdecrypt.sh root/fumagician/1B2QJXD7.enc
```

Decompress the ZIP file:

`$ unzip -d ssd_firmware root/fumagician/2B2QKXG7.bin`
```
Archive:  root/fumagician/2B2QKXG7.bin
  inflating: ssd_firmware/2B2QKXG7_20241112.enc  
```

> **Warning:** If multiple files were extracted from the ZIP, stop following this guide. The way by which the `fumagician` binary picks the right firmware is not yet known. Flashing the wrong firmware might brick your drive.

Finally, decrypt the inner file, yielding `ssd_firmware/2B2QKXG7_20241112.bin`:

```
$ ./samdecrypt.sh ssd_firmware/2B2QKXG7_20241112.enc
```

You can now upload the firmware image in `ssd_firmware/2B2QKXG7_20241112.bin` manually as explained in the [previous section](NVMe.md#generic). **However**, you will need to provide an extra `--xfer` argument to the download operation [\[9\]](https://github.com/linux-nvme/nvme-cli/issues/2298#issuecomment-2569912680):

```
# nvme fw download /dev/nvme0 --fw ssd_firmware/2B2QKXG7_20241112.bin --xfer 0x8000
```

Afterwards, the commit operation should work normally.

#### Western Digital

Western Digital only supports updating via their Windows based Dashboard software. However, the firmware can be downloaded directly if you know where to look.[\[10\]](https://community.frame.work/t/western-digital-drive-update-guide-without-windows-wd-dashboard/20616)

First, navigate to the [list of all drives](https://sddashboarddownloads.sandisk.com/wdDashboard/config/devices/lista_devices.xml) and find your drive (`model=model_number`).

Under your particular drive model there will be one or more `<url>` entries. If there are multiple URLs then you may need to try each one using the directions below and check the `<dependency>` tag for your current firmware version.

Now, download the drive-specific XML file:

```
$ curl https://sddashboarddownloads.sandisk.com/url_entry
```

Inside this drive-specific XML file should be a `<fwfile>` tag with a `xxxx.fluf` filename. This is the name of the file you want; you can download it by replacing `device_properties.xml` from the previous URL with this filename.

A full URL example for a SN850X drive:

```
$ curl --remote-name https://sddashboarddownloads.sandisk.com/wdDashboard/firmware/WD_BLACK_SN850X_2000GB/620331WD/620331WD.fluf
```

Once you have the *.fluf* file, updating can be performed using the [generic flashing instructions](NVMe.md#generic). Be aware that this is not officially supported by Western Digital, may not work correctly, and could possibly damage your device. Be extra careful that you are updating with the correct drive and version of firmware.

## Performance

### Sector size

See [Advanced Format#NVMe solid state drives](../Advanced_Format.md#nvme-solid-state-drives).

### Airflow

NVMe SSDs are known to be affected by high operating temperatures and will throttle performance over certain thresholds.[\[11\]](https://www.legitreviews.com/samsung-ssd-950-pro-512gb-nvme-pcie-ssd-review_174096/3)

### Testing

Raw device performance tests can be run with [hdparm](https://archlinux.org/packages/?name=hdparm):

```
# hdparm -Tt --direct /dev/nvme0n1
```

## Power saving

### Allow drive to enter low-power states (APST)

To check NVMe power states, install [nvme-cli](https://archlinux.org/packages/?name=nvme-cli) or [nvme-cli-git](https://aur.archlinux.org/packages/nvme-cli-git/) (AUR), and run `nvme get-feature /dev/nvme[0-9] -f 0x0c -H`:

`# nvme get-feature /dev/nvme0 -f 0x0c -H`
```
get-feature:0xc (Autonomous Power State Transition), Current value:0x000001
        Autonomous Power State Transition Enable (APSTE): Enabled
        Auto PST Entries        .................

...
```

When APST is enabled the output should contain "Autonomous Power State Transition Enable (APSTE): Enabled" and there should be non-zero entries in the table below indicating the idle time before transitioning into each of the available states.

If APST is enabled but no non-zero states appear in the table, the latencies might be too high for any states to be enabled by default. The output of `nvme id ctrl /dev/nvme[0-9]` (as the root user) should show the available non-operational power states of the NVME controller. If the total latency of any state (enlat + xlat) is greater than 25000 (25ms) you must pass a value at least that high as parameter `default_ps_max_latency_us` for the `nvme_core` [kernel module](../Kernel_module.md). This should enable APST and make the table in `nvme get-feature` (as the root user) show the entries.

### Control background processing during low-power states (NOPPM)

A drive's low-power states may be *non-operational* states in which the drive accepts only certain management commands. Version 1.3 of the NVMe specification introduced the Non-Operational Power State Permissive Mode (NOPPM) feature to control background processing in non-operational power states. When enabled and the drive is in a non-operational power state, the drive may exceed the current power state's declared power limit (but not the limit of the lowest operational power state) to perform background processing, such as garbage collection or refreshing old data. When disabled, the drive will respect the current state's power limit and defer such processing until it next enters an operational power state, possibly reducing performance until that processing is done. The default setting is vendor- and drive-specific.

To check if your drive supports NOPPM, use `nvme id ctrl /dev/nvme0 -H | grep 'Non-Operational Power State Permissive'`; the output will include `Not Supported` or `Supported`. To change the setting, use `nvme set-feature /dev/nvme0 -f 0x11 -V <value>`, where `<value>` is `0x0` to disable NOPPM (prefer power saving) or `0x1` to enable NOPPM (prefer performance). By default, the setting will revert to default when the drive is reset (on reboot, and possibly on waking from sleep). If your drive supports the Save and Select Feature Support (SSFS) feature, you can make your change persistent by appending the `--save` option to the `nvme set-feature` command.

## Troubleshooting

### Controller failure due to broken APST support

Some NVMe devices may exhibit issues related to power saving (APST). This is a known issue for Kingston A2000 [\[12\]](https://bbs.archlinux.org/viewtopic.php?pid=1926994#p1926994) as of firmware *S5Z42105* and has previously been reported on Samsung NVMe drives (Linux v4.10) [\[13\]](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/1678184)[\[14\]](https://askubuntu.com/questions/905710/ext4-fs-error-after-ubuntu-17-04-upgrade/906105#906105). Also reported for some WesternDigital/Sandisk devices [\[15\]](https://bugzilla.kernel.org/show_bug.cgi?id=208123) and SK Hynix devices [\[16\]](https://lore.kernel.org/lkml/CACbz5yFi8hiPD0Avg=KVTpdEeJC=3MMSkGtYOBQ=OmB_O0khyQ@mail.gmail.com/).

A failure renders the device unusable until system reset, with kernel logs similar to:

```
 nvme nvme0: I/O 566 QID 7 timeout, aborting
 nvme nvme0: I/O 989 QID 1 timeout, aborting
 nvme nvme0: I/O 990 QID 1 timeout, aborting
 nvme nvme0: I/O 840 QID 6 timeout, reset controller
 nvme nvme0: I/O 24 QID 0 timeout, reset controller
 nvme nvme0: Device not ready; aborting reset, CSTS=0x1
 ...
 nvme nvme0: Device not ready; aborting reset, CSTS=0x1
 nvme nvme0: Device not ready; aborting reset, CSTS=0x1
 nvme nvme0: failed to set APST feature (-19)
```

Other symptoms are Btrfs storage becoming read-only and Ext4 reporting I/O errors.

As a workaround, add the [kernel parameter](../Kernel_parameters.md) `nvme_core.default_ps_max_latency_us=0` to completely disable APST, or set a custom threshold to disable specific states.

If setting latency still does not works, try adding `pcie_aspm=off` and `pcie_port_pm=off` (as suggested by [\[17\]](https://lore.kernel.org/r/all/20240711225952.5445-1-bvanassche@acm.org/T/)). You may also need to disable NVMe and PCIe power saving measures within the BIOS.

> **This article or section is out of date.** **Reason:** This kernel parameter may no longer be necessary with recent versions of Linux Kernel. (e.g., v4.14.221, v4.19.175, v5.4.97, v5.10.15, v5.11-rc7, and later). [\[18\]](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=538e4a8c571efdf131834431e0c14808bcfb1004) (Discuss in [Talk:Solid state drive/NVMe](https://wiki.archlinux.org/title/Talk:Solid_state_drive/NVMe))

Since March 2021 a firmware update [9](https://www.kingston.com/unitedkingdom/en/support/technical/ksm-firmware-update) from Kingston is available. As Kingston only supports Windows, downloads for Linux can be found via [heise.de](https://www.heise.de/downloads/18/3/0/9/6/7/4/4/A2000_-_S5Z42109.zip) or [github](https://github.com/vulgo/kingston-a2000-firmware-bin-linux). It is expected that, as long as the kernel workaround is in place, the firmware update will not do much as the deepest powersaving states are not reached anyway.

`# smartctl -c /dev/nvme0`
```
Supported Power States
St Op     Max   Active     Idle   RL RT WL WT  Ent_Lat  Ex_Lat
 0 +     9.00W       -        -    0  0  0  0        0       0
 1 +     4.60W       -        -    1  1  1  1        0       0
 2 +     3.80W       -        -    2  2  2  2        0       0
 3 -   0.0450W       -        -    3  3  3  3     2000    2000
 4 -   0.0040W       -        -    4  4  4  4    15000   15000
```

The value passed is the maximum exit latency (*Ex_Lat*). For example, to disable PS4 set `nvme_core.default_ps_max_latency_us=2000`.

### Controller failure due to broken suspend support

Some users (for example, see [Laptop/HP](../Laptop/HP.md)) have reported suspend failures with certain NVMe drives. As above, the failure renders the device inoperable until system reset, with kernel messages

```
nvme nvme0: Device not ready; aborting reset, CSTS=0x3
nvme nvme0: Removing after probe failure status: -19
```

As a workaround, add the [kernel parameter](../Kernel_parameters.md) `iommu=soft` to use a software replacement for the hardware IOMMU. (For further details, see [this documentation](https://docs.kernel.org/arch/x86/x86_64/boot-options.html) \[[dead link](https://en.wikipedia.org/wiki/Wikipedia:Link_rot) 2025-03-15—HTTP 404\].) This has the potential to cause some slight processing overhead.

> **The factual accuracy of this article or section is disputed.** **Reason:** The following solution does not explain why it works, nor provide sources. (Discuss in [Talk:Solid state drive/NVMe](https://wiki.archlinux.org/title/Talk:Solid_state_drive/NVMe))

Also you can try kernel parameter `amd_iommu=off` or better `amd_iommu=fullflush` on HP laptops with AMD CPU and KIOXIA KBG40ZN\* nvme's, after you get I/O error with messages like this:

```
Failed to rotate /var/log/journal/*/system.journal: Read-only file system
nvme nvme0: Device not ready; aborting reset, CSTS=0x3
BTRFS error (device nvme0n1): bdev /dev/nvme0n1p* errs: wr 2, rd 0, flush 0, corrupt 0, gen 0
```

## See also

- [Open Source NVMe™ Management Utility – NVMe Command Line Interface (NVMe-CLI)](https://nvmexpress.org/open-source-nvme-ssd-management-utility-nvme-command-line-interface-nvme-cli/)
- [A Quick Tour of NVM Express (NVMe)](https://metebalci.com/blog/a-quick-tour-of-nvm-express-nvme/)
- [NVM Express Base Specification, Revision 1.4b](https://nvmexpress.org/wp-content/uploads/NVM-Express-1_4b-2020.09.21-Ratified.pdf)
