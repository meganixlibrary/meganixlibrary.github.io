---
title: "VMware"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/VMware"
license: "GFDL-1.3-or-later"
categories: ["Hypervisors"]
revision: 882760
updated: "2026-08-06"
---

# VMware

**Related articles**

- [Category:Hypervisors](Category/Hypervisors.md)
- [/Install Arch Linux as a guest](VMware/Install_Arch_Linux_as_a_guest.md)
- [Moving an existing install into (or out of) a virtual machine](Moving_an_existing_install_into_(or_out_of)_a_virtual_machine.md)

This article is about [VMware Workstation](https://en.wikipedia.org/wiki/VMware_Workstation) Pro, covering major versions 17, 16, 15, 14 and 12.5, as well as newer date-based releases (e.g. 25H2).

> **Note:** VMware Workstation Player was discontinued by Broadcom in 2024 and its 17.x branch reached end of life in November 2025. Workstation Pro absorbed Player's functionality and, since November 2024, is free for personal, educational and commercial use with no license key required. References to Player and to license keys below apply to older installs.

You may also be interested in [/Install Arch Linux as a guest](VMware/Install_Arch_Linux_as_a_guest.md).

## Installation

> **Note:** VMware has dropped support for a number of CPUs including early Intel Core i7 CPUs since version 14. Check the [Processor Requirements for Host Systems](https://techdocs.broadcom.com/us/en/vmware-cis/desktop-hypervisors/workstation-pro/17-0/using-vmware-workstation-pro/introduction-and-system-requirements/host-system-requirements-for-workstation-pro/processor-requirements-for-host-systems.html) and make sure that a virtualization technology for your CPU (AMD-V or VT-x) is enabled in your BIOS/UEFI firmware. If your CPU is not supported in the newer releases then you can use [vmware-workstation12](https://aur.archlinux.org/packages/vmware-workstation12/) (AUR).

[Install](Help/Reading.md#installation-of-packages) the [vmware-workstation](https://aur.archlinux.org/packages/vmware-workstation/) (AUR) package.

To compile the VMware modules, it will also be necessary to install the appropriate headers package(s) for your installed kernel(s) (e.g. [linux-headers](https://archlinux.org/packages/?name=linux-headers) for [linux](https://archlinux.org/packages/?name=linux)). When either VMware or the kernel is updated, the kernel modules will be automatically recompiled thanks to the [DKMS](Dynamic_Kernel_Module_Support.md) [pacman hook](https://wiki.archlinux.org/title/Pacman#Hooks).

[Start](Help/Reading.md#control-of-systemd-units) `vmware-networks-configuration.service` first to generate `/etc/vmware/networking`.

Then, as desired, enable some of the following services:

- `vmware-networks.service` for guest network access (otherwise you will get an error `could no connect 'ethernet 0' to virtual network` and you will not be able to use *vmware-netcfg*)
- `vmware-usbarbitrator.service` for connecting USB devices to guest
- `vmware-hostd.service` for sharing virtual machines (not available since version 16)

Lastly, load the VMware modules:

```
# modprobe -a vmw_vmci vmmon
```

If it loads for too long without response, try [#Cannot load module vmmon](VMware.md#cannot-load-module-vmmon).

## Usage

To open VMware Workstation Pro:

```
$ vmware
```

or, on an older install that still has the discontinued Player component:

```
$ vmplayer
```

## Tips and tricks

### Entering the Workstation Pro license key

> **Note:** Since November 2024, Workstation Pro is free for all users and no longer requires a license key. This section applies to older releases (such as the [vmware-workstation12](https://aur.archlinux.org/packages/vmware-workstation12/) (AUR) package) that still enforce licensing.

#### From terminal

```
# /usr/lib/vmware/bin/vmware-vmx-debug --new-sn XXXXX-XXXXX-XXXXX-XXXXX-XXXXX
```

Where `XXXXX-XXXXX-XXXXX-XXXXX-XXXXX` is your license key.

> **Note:** The `-debug` binary informs the user of an incorrect license.

#### From GUI

If the above does not work, you can try:

```
# /usr/lib/vmware/bin/vmware-enter-serial
```

### Extracting the VMware BIOS

```
$ objcopy /usr/lib/vmware/bin/vmware-vmx -O binary -j bios440 --set-section-flags bios440=a bios440.rom.Z
$ perl -e 'use Compress::Zlib; my $v; read STDIN, $v, '$(stat -c%s "./bios440.rom.Z")'; $v = uncompress($v); print $v;' < bios440.rom.Z > bios440.rom
```

### Extracting the installer

To view the contents of the installer `.bundle`:

```
$ sh VMware-edition-version.release.architecture.bundle --extract /tmp/vmware-bundle/
```

#### Using the modified BIOS

If and when you decide to modify the extracted BIOS you can make your virtual machine use it by moving it to `~/vmware/Virtual_machine_name`:

```
$ mv bios440.rom ~/vmware/Virtual_machine_name/
```

then adding the name to the `Virtual_machine_name.vmx` file:

`~/vmware/Virtual_machine_name/Virtual_machine_name.vmx`
```
bios440.filename = "bios440.rom"
```

### Enable 3D graphics on Intel, Optimus and AMD

Some graphics drivers are blacklisted by default, due to poor and/or unstable 3D acceleration. After enabling *Accelerate 3D graphics*, the log may show something like:

```
Disabling 3D on this host due to presence of Mesa DRI driver.  Set mks.gl.allowBlacklistedDrivers = TRUE to override.
```

The configuration file where you can set this setting is `~/.vmware/preferences`.

VMware Workstation 16.2 switched from OpenGL to Vulkan, so the setting is a bit different. If your driver is unsupported, you might see a message like this in the log:

```
mks Vulkan Renderer: Only the AMDVLK driver is supported at this time.
mks Vulkan Renderer: No supported Vulkan device/driver found (See mks.vk.allowUnsupportedDevices or mks.vk.forceDevice configuration options).
```

If your Vulkan driver is blacklisted, you might have to add `mks.vk.allowUnsupportedDevices = "TRUE"` to `~/.vmware/preferences` or switch to a supported driver - check `vmware.log` in the VM's directory if unsure.

> **Note:** You might need to add the `mks.gl.allowBlacklistedDrivers = "TRUE"` inside the `.vmx` file for the specific virtual machine as well, for 3D acceleration with `intel` drivers to be enabled.

When using Vulkan with multiple graphics adapters (GPUs) a specific device can be chosen by examining `mksSandbox.log` to retrieve the correct adapter string then placing it into the VM's `.vmx` file. Example from `mksSandbox.log`:

```
mks Vulkan Renderer: Name: 'AMD Radeon RX 570 Series (RADV POLARIS10)'
```

Then to the VM's `.vmx` file we would add:

```
mks.vk.ForceDevice = "AMD Radeon RX 570 Series (RADV POLARIS10)"
```

### Suspend virtual machines before host suspend/hibernate

Create an [executable](Help/Reading.md#make-executable) file:

`/usr/lib/systemd/system-sleep/vmware_suspend_all.sh`
```
#!/bin/bash

set -eu

if [[ $# -ne 2 ]]; then
    echo "Usage: $0 <period> <action>"
    exit 1
fi

period=$1
action=$2

echo "vmware system-sleep hook argv: ${period} ${action}"

if ! command -v vmrun &>/dev/null; then
    echo "command not found: vmrun"
fi

if [[ "${period}" = "pre" ]]; then
    readarray -t vms < <(vmrun list | tail -n +2)

    echo "Number of running VMs: ${#vms[@]}"

    if [[ ${#vms[@]} -eq 0 ]]; then
        exit
    fi

    for vm in "${vms[@]}"; do
        echo -n "Suspending ${vm}... "
        vmrun suspend "${vm}"
        echo "done"
    done

    sleep 1
else
    echo "Nothing to do"
fi
```

See also [Power management/Suspend and hibernate#Hooks in /usr/lib/systemd/system-sleep](Power_management/Suspend_and_hibernate.md#hooks-in-usrlibsystemdsystem-sleep), [suspend all virtual machines with vmrun](https://superuser.com/questions/119313/vmware-workstation-suspend-all-virtual-machines-with-vmrun) and [Support for hibernation](https://communities.vmware.com/thread/439380).

### Performance

See also [Improving performance](Improving_performance.md).

#### Transparent hugepages

> **This article or section is a candidate for merging with [Improving performance](Improving_performance.md).** **Notes:** Not specific to VMware. (Discuss in [Talk:VMware](https://wiki.archlinux.org/title/Talk:VMware))

If you experience host or guest freezes during VM operation, tuning or disabling transparent hugepages (THP) can resolve latency spikes caused by memory defragmentation.

You can configure THP depending on your needs:

- **never**: Disables THP entirely. This eliminates THP-related freeze spikes, but deprives all applications of hugepage benefits.
- **madvise**: Restricts THP allocation only to applications that explicitly request it via `madvise()`. This prevents global background allocation stalls while letting optimized software retain performance gains.

> **Note:** Some custom or modern performance-tuned kernels default to `always`. In newer kernels, features such as multi-size THP (mTHP), THP shrinkers, and asynchronous defragmentation (`defer+madvise`) mitigate the memory bloat and allocation stalls traditionally associated with `always`, allowing applications lacking explicit `madvise()` support to benefit from reduced TLB misses automatically.

To apply changes immediately for the current session, run:

```
echo madvise > /sys/kernel/mm/transparent_hugepage/enabled
echo defer > /sys/kernel/mm/transparent_hugepage/defrag
```

##### Persistent configuration

To make changes persistent across reboots, use one of the following methods:

###### Using kernel parameters

Append `transparent_hugepage=never` or `transparent_hugepage=madvise` to your [kernel parameters](Kernel_parameters.md).

###### Using systemd-tmpfiles

To set runtime THP behavior (including defragmentation strategy) on boot, create the following file:

`/etc/tmpfiles.d/transparent_hugepage.conf`
```
w /sys/kernel/mm/transparent_hugepage/enabled - - - - madvise
w /sys/kernel/mm/transparent_hugepage/defrag - - - - defer
```

- Setting `defrag` to `defer` instructs the kernel to wake up `kswapd` for asynchronous background defragmentation instead of stalling application threads for synchronous allocation.

#### Ensure direct RAM access

By default, VMware writes a running guest system's RAM to a file on disk. If you are certain you have enough spare memory, you can ensure the guest OS writes its memory directly to the host's RAM by adding the following to the VM's `.vmx`:

`Virtual_machine_name.vmx`
```
MemTrimRate = "0"
sched.mem.pshare.enable = "FALSE"
prefvmx.useRecommendedLockedMemSize = "TRUE"
mainMem.useNamedFile = "FALSE"
mainmem.backing = "swap"
```

#### Choppy/Slow Chromium Browser Graphics in VM Guests

Browse to `chrome://flags` and enable `Override software rendering list` then restart the browser.

### Performance tips

To improve the performance of your virtual machine, try the following tips:

#### Paravirtual SCSI adapter

[VMware Paravirtual SCSI (PVSCSI) adapters](https://kb.vmware.com/kb/1010398) are high-performance storage adapters for VMware ESXi that can result in greater throughput and lower CPU utilization. PVSCSI adapters are best suited for environments, where hardware or applications drive a very high amount of I/O throughput.

The SCSI adapter type `VMware Paravirtual` is available in the Virtual Machine settings.

If these settings are not in the virtual machine's configuration, the paravirtual SCSI adapter can still be enabled. Ensure that the paravirtual SCSI adapter is included in the kernel image by modifying the `mkinitcpio.conf`:

`/etc/mkinitcpio.conf`
```
...
MODULES=(... vmw_pvscsi)
...
```

[Regenerate the initramfs](Mkinitcpio.md#image-creation-and-activation).

Shut down the virtual machine and change the SCSI adapter: set the `.vmx` to the following:

```
scsi0.virtualDev = "pvscsi"
```

#### Paravirtual network adapter

VMware offers [multiple network adapters](https://kb.vmware.com/kb/1001805) for the guest OS. The default adapter used is usually the `e1000` adapter, which emulates an Intel 82545EM Gigabit Ethernet NIC. This Intel adapter is generally compatible with the built-in drivers across most operating systems, including Arch.

For [more performance and additional features](https://rickardnobel.se/vmxnet3-vs-e1000e-and-e1000-part-1/) (such as multiqueue support), the VMware native `vmxnet3` network adapter can be used.

Arch has the `vmxnet3` kernel module available with a default install. Once enabled in [mkinitcpio](Mkinitcpio.md) (or if it is auto-detected; check by running `lsmod | grep vmxnet3` to see if it is loaded), shut down and change the network adapter type in the *.vmx* file to the following:

```
ethernet0.virtualDev = "vmxnet3"
```

After changing network adapters, the network and [dhcpcd](Dhcpcd.md) settings will need to be updated to use the new adapter name and MAC address.

```
# dhcpcd new_interface_name
# systemctl enable dhcpcd@new_interface_name.service
```

The new interface name can be obtained by running `ip link`.

#### Virtual machine settings

These settings could help improve the responsiveness of the virtual machine by reducing disk I/O, at the expense of using more host memory. [VMware's KB1008885](https://knowledge.broadcom.com/external/article?legacyId=1008885) provides the following optimizations:

`Virtual_machine_name.vmx`
```
mainMem.useNamedFile = "FALSE"
mainmem.backing = "swap"
MemTrimRate = "0"
prefvmx.useRecommendedLockedMemSize = "TRUE"
MemAllowAutoScaleDown = "FALSE"
sched.mem.pshare.enable = "FALSE"
```

- **mainMem.useNamedFile**: This will only work for Windows hosts and this parameter can be used if high disk activity is experienced upon shutting down the virtual machine. This will prevent VMware from creating a *.vmem* file. Use *mainmem.backing = "swap"* on Linux hosts instead.
- **MemTrimRate**: This setting prevents that memory which was released by the guest is released on the host also.
- **prefvmx.useRecommendedLockedMemSize**: Unfortunately there does not seem to exist a proper explanation for this setting; it seems to prevent the host system from swapping parts of the guest memory.
- **MemAllowAutoScaleDown**: Prevents VMware from adjusting the memory size of the virtual machine if it cannot allocate enough memory.
- **sched.mem.pshare.enable**: If several virtual machines are running simultaneously, VMware will try to locate identical pages and share these between the virtual machines. This can be very I/O intensive.

The following settings can also be set in the configuration dialog of VMware Workstation(*Edit -> Preferences... -> Memory/Priority*).

`/etc/vmware/config (or ~/.vmware/config)`
```
prefvmx.minVmMemPct = "100"
mainMem.partialLazySave = "FALSE"
mainMem.partialLazyRestore = "FALSE"
```

- **prefvmx.minVmMemPct**: Sets the percentage of a virtual machine's configured RAM that must be backed by actual host RAM (i.e. not swapped to disk). This corresponds to the *Additional memory* option in the Memory preferences dialog, which offers three predefined modes:
  - **"100"** - *Fit all virtual machine memory into reserved host RAM*. The full amount of RAM assigned to a virtual machine is backed by host RAM. This gives the best performance, but limits the number and/or memory size of virtual machines that can run at once, since none of the reserved host RAM may be swapped out.
  - **"50"** - *Allow some virtual machine memory to be swapped*. Only half of the memory assigned to a virtual machine is guaranteed to be backed by host RAM; the rest may be swapped to disk if needed. This allows more or larger virtual machines to run concurrently, at the cost of possible performance degradation.
  - **"25"** - *Allow most virtual machine memory to be swapped*. Only a quarter of a virtual machine's assigned memory is guaranteed to be backed by host RAM. This permits running many more (or much larger) virtual machines than the host's physical RAM would otherwise allow, but can lead to significant hard drive usage and reduced performance if the guest actively uses more memory than is backed by RAM.
- **mainMem.partialLazySave** and **mainMem.partialLazyRestore**: These two parameters will prevent the virtual machine from creating partial snapshots for suspends. When these parameters are used, virtual machine suspension will take slightly longer, but there should be less hard disk activity from VMware trying to store this information.

#### Where to save these settings

These settings (and other advanced parameters listed on this page) can be placed in several configuration files. All of them use the same `key = "value"` syntax.

> **Note:** The exact precedence between `~/.vmware/config` and `~/.vmware/preferences` is not documented by VMware; verify empirically before relying on it. The `.vmx` file is confirmed to take precedence over both, as it is the most specific, per-VM file.

| Location | Scope | Requires root/admin | Notes |
|---|---|---|---|
| `/etc/vmware/config` | All users on the host | Yes | System-wide defaults; applies to every virtual machine run by every user unless overridden by a more specific file. |
| `~/.vmware/config` | Current user only | No | Per-user global defaults, equivalent in syntax and function to `/etc/vmware/config` but scoped to one user. Not created by default; must be created manually if it doesn't exist. |
| `~/.vmware/preferences` | Current user only | No | Per-user application preferences. This is the file VMware Workstation itself writes to when you change settings in *Edit -> Preferences*. Parsed the same way as `~/.vmware/config` for parameters like `prefvmx.minVmMemPct`; using this file simply keeps hand-edited settings in sync with what the GUI would write. |
| `Virtual_machine_name.vmx` | Single virtual machine only | No | Per-VM override, takes precedence over all files above. Owned by the regular user; no root needed to edit or run it. |

**Note:** If the same parameter is set in both a system-wide and a per-VM file, the `.vmx` value wins.

## Troubleshooting

### Kernel headers not found

If VMware reports an error similar to `Kernel headers for version x.y-zzzz were not found. If you installed them, make sure they matches your running kernel`, install the headers ([linux-headers](https://archlinux.org/packages/?name=linux-headers)).

> **Note:** Upgrading the kernel and the headers will require you to boot to the new kernel to match the version of the headers. This is a relatively common error.

### Cannot load module vmmon

As [VMware Comunity](https://communities.vmware.com/t5/VMware-Workstation-Pro/Kernel-module-vmmon-not-loading-on-Fedora-21-w-Workstation-11/m-p/2242975#M133526) explained, please disable [Secure Boot](Unified_Extensible_Firmware_Interface/Secure_Boot.md) to use `vmmon` to load the VMware module.

### Incorrect login/password when trying to access VMware remotely

VMware Workstation provides the possibility to remotely manage Shared VMs through the `vmware-workstation-server` service. However, this will fail with the error `"incorrect username/password"` due to incorrect [PAM](PAM.md) configuration of the `vmware-authd` service. To fix it, edit `/etc/pam.d/vmware-authd` like this:

`/etc/pam.d/vmware-authd`
```
#%PAM-1.0
auth     required       pam_unix.so
account  required       pam_unix.so
password required       pam_permit.so
session  required       pam_unix.so
```

and restart the `vmware` [systemd](Systemd.md) service.

Now you can connect to the server with the credentials provided during the installation.

> **Note:** [libxslt](https://archlinux.org/packages/?name=libxslt) may be required for starting virtual machines.

### Issues with ALSA output

[To fix](https://bankimbhavsar.blogspot.co.nz/2011/09/hd-audio-in-vmware-fusion-4-and-vmware.html) sound quality issues or enabling proper HD audio output, first run:

```
$ aplay -L
```

If interested in playing 5.1 *surround sound* from the guest, look for `surround51:CARD=vendor_name,DEV=num`, if experiencing quality issues, look for `front:CARD=vendor_name,DEV=num`. Finally put the name in the `.vmx`:

`~/vmware/Virtual_machine_name/Virtual_machine_name.vmx`
```
sound.fileName="surround51:CARD=Live,DEV=0"
sound.autodetect="FALSE"
```

[OSS emulation](Advanced_Linux_Sound_Architecture.md#oss-emulation) should also be disabled.

### Kernel-based Virtual Machine (KVM) is running

To disable `KVM` on boot, you can use something like:

`/etc/modprobe.d/vmware.conf`
```
blacklist kvm
blacklist kvm-amd   # For AMD CPUs
blacklist kvm-intel # For Intel CPUs
```

> **Tip:** If `kvm` modules continue to load, despite being blacklisted, and you are running a system with integrated Intel graphics (i915,i965), it may be necessary to blacklist the `kvmgt` kernel module directly from the kernel command line options. See [Kernel module#Using kernel command line_2](Kernel_module.md#using-kernel-command-line-1) for more details.

### Icons and padding in VMware application UI are not scaled properly on HiDPI display

See [HiDPI#VMware](HiDPI.md#vmware).

### Wayland issues

#### Keyboard capture does not work on GNOME

VMWare Player/Workstation 17.5 (and older) have issues [discussed here](https://community.broadcom.com/vmware-cloud-foundation/communities/community-home/digestviewer/viewthread?GroupId=7171&MessageKey=b5468d18-1e9f-49f3-8964-95ce88d9d700&CommunityKey=fb707ac3-9412-4fad-b7af-018f5da56d9f).

To allow the user interface to capture the keyboard:

```
$ gsettings set org.gnome.mutter.wayland xwayland-allow-grabs "true"
$ gsettings set org.gnome.mutter.wayland xwayland-grab-access-rules "['vmplayer','vmware-vmx','mksSandbox']"
```

As an alternative, you can use the following keyboard shortcuts in Windows:

- `Super+Alt+Tab` instead of `Alt+Tab` for the task switcher
- `Ctrl+Esc` for the Start menu

### Module issues

#### /dev/vmmon not found

The full error is:

```
Could not open /dev/vmmon: No such file or directory.
Please make sure that the kernel module 'vmmon' is loaded.
```

This means that at least the `vmmon` module is not loaded. [Enable](Help/Reading.md#control-of-systemd-units) the services (see [#Installation](VMware.md#installation)) for automatic loading.

Another possible reason is Indirect Branch Tracking on 11th Gen and later Intel processors and starting from kernel 5.18.

Add `ibt=off` to your [kernel command line](Kernel_parameters.md). See [\[1\]](https://communities.vmware.com/t5/VMware-Workstation-Player/kernel-6-3-4-may-break-vmware-player/td-p/2971432) for more details.

#### /dev/vmci not found

The full error is:

```
Failed to open device "/dev/vmci": No such file or directory
Please make sure that the kernel module 'vmci' is loaded.
```

First, try to manually load the modules

```
# modprobe -a vmw_vmci
```

Try to recompile VMware kernel modules with:

```
# vmware-modconfig --console --install-all
```

### VMware fails to start

#### Module CPUIDEarly power on failed

Version 14 has stricter CPU requirements than version 12. If you try to start a virtual machine with an affected CPU, the following message will appear:

```
 This host does not support virtualizing real mode.
 The Intel "VMX Unrestricted Guest" feature is necessary to run this virtual machine on an Intel processor.
```

The solution is to uninstall version 14 and install version 12 ([vmware-workstation12](https://aur.archlinux.org/packages/vmware-workstation12/) (AUR)).

When VMware was usable and this error suddenly appears it could be due to a warm/soft boot or after suspending the system. Please try a cold boot (shutting the system down and starting it again).

#### Segmentation fault at startup due to old Intel microcode

Old Intel microcode may result in the following kind of segmentation fault at startup:

```
/usr/bin/vmware: line 31: 4941 Segmentation fault "$BINDIR"/vmware-modconfig --appname="VMware Workstation" --icon="vmware-workstation"
```

See [Microcode](Microcode.md) for how to update the microcode.

#### vmplayer/vmware version 14 fails to start

On systems with `librsvg` version 2:2.44.0 and above, the log files (located in `/tmp/vmware-<id>`) show several instances of the following error:

```
appLoader| I125+ undefined symbol
```

A workaround is to downgrade `librsvg` to earlier version, or more preferably, force VMware to use its own shipped version of `librsvg`:

```
# export LD_LIBRARY_PATH=/lib/vmware/lib/librsvg-2.so.2:$LD_LIBRARY_PATH
```

VMware also has a `VMWARE_USE_SHIPPED_LIBS` variable:

```
$ env VMWARE_USE_SHIPPED_LIBS=1 vmware
```

#### vmplayer/vmware fails to start from version 12.5.4

As per [\[2\]](https://bbs.archlinux.org/viewtopic.php?id=224667) the temporary workaround is to downgrade the package `libpng` to version 1.6.28-1 and keep it in the `IgnorePkg` parameter in [/etc/pacman.conf](https://wiki.archlinux.org/title/Pacman#Skip_package_from_being_upgraded).

An easier workaround is to make VMWare use the system's version of zlib instead of its own one:

```
# cd /usr/lib/vmware/lib/libz.so.1
# mv libz.so.1 libz.so.1.old
# ln -s /usr/lib/libz.so.1 .
```

#### vmplayer/vmware fails to start from version 12.5.3 to version 12.5.5

It seems to be a problem with the file `/usr/lib/vmware/lib/libstdc++.so.6/libstdc++.so.6`, missing `CXXABI_1.3.8`.

If the system have installed [gcc-libs](https://archlinux.org/packages/?name=gcc-libs), that library is already installed. Therefore, it is possible to remove that file and vmplayer will use the one provided by gcc-libs instead. As root do:

```
# mv /usr/lib/vmware/lib/libstdc++.so.6/libstdc++.so.6 /usr/lib/vmware/lib/libstdc++.so.6/libstdc++.so.6.bak
```

Also there is a workaround:

```
# export VMWARE_USE_SHIPPED_LIBS='yes'
```

#### vmware 12 process terminates immediately after start, no GUI is launched

Registered bug at [Mageia](https://bugs.mageia.org/show_bug.cgi?id=9739), but it seems that there are no error messages shown in terminal with arch. When inspecting the logs, which are in `/tmp/vmware-<id>`, there are `VMWARE_SHIPPED_LIBS_LIST is not set`, `VMWARE_SYSTEM_LIBS_LIST is not set`, `VMWARE_USE_SHIPPED_LIBS is not set`, `VMWARE_USE_SYSTEM_LIBS is not set` issues. Process simply terminates with `Unable to execute /usr/lib/vmware/bin/vmware-modconfig.` after vmware or vmplayer is executed. Solution is the same, as root do:

```
# mv /etc/vmware/icu/icudt44l.dat /etc/vmware/icu/icudt44l.dat.bak
```

Also there is a workaround:

```
# export VMWARE_USE_SHIPPED_LIBS='yes'
```

Despite setting the VMWARE_USE_SHIPPED_LIBS variable, VMWare may still fail to find certain libraries. An example is the libfontconfig.so.1 library. Check vmware logs in the tmp directory to see which libraries are still not found. Copy them to the appropriate path with libraries existing on the system:

```
# cp /usr/lib/libfontconfig.so.1 /usr/lib/vmware/lib/libfontconfig.so.1/
```

Instead of copying all these files manually, you may want to try exporting an additional setting:

```
# export VMWARE_USE_SYSTEM_LIBS='yes'
```

On systems with fontconfig version **2.13.0** and above, it may be needed to force VMware to use the shipped libfontconfig file instead of the newer system file. In such case, it is also necessary to provide a shared object library file `libexpat.so.0` for the shipped fontconfig. This applies for at least VMware version **12.5.9**. As root do:

```
# ln -s /usr/lib/libexpat.so /usr/lib/vmware/lib/libfontconfig.so.1/libexpat.so.0
# export LD_LIBRARY_PATH=/usr/lib/vmware/lib/libfontconfig.so.1:$LD_LIBRARY_PATH
```

### Guest issues

#### Unable to download VMware Tools for guests

To download the tools manually, visit the [VMware repository](https://softwareupdate.vmware.com/cds/vmw-desktop/) \[[dead link](https://en.wikipedia.org/wiki/Wikipedia:Link_rot) 2025-04-06—domain name not resolved\].

> **Note:** Broadcom has locked most VMware downloads behind an authenticated support-portal login; if the repository link above is unreachable, VMware Tools packages may need to be obtained through the Broadcom support portal instead.

Navigate to: "*application name* / *version* / *build ID* / linux / packages/" and download the appropriate Tools.

Extract with:

```
$ tar -xvf vmware-tools-name-version-buildID.x86_64.component.tar
```

And install using the VMware installer:

```
# vmware-installer --install-component=/path/vmware-tools-name-version-buildID.x86_64.component
```

If the above does not work, try installing [ncurses5-compat-libs](https://aur.archlinux.org/packages/ncurses5-compat-libs/) (AUR).

#### Networking on Guests not available after system restart

This is likely due to the `vmnet` module not being loaded [\[3\]](https://www.linuxquestions.org/questions/slackware-14/could-not-connect-ethernet0-to-virtual-network-dev-vmnet8-796095/). [Enable](Help/Reading.md#control-of-systemd-units) the services (see [#Installation](VMware.md#installation)) for automatic loading.

#### Mouse issues

##### Mouse buttons above 5 do not work

If your mouse's thumb buttons or other additional buttons do not work, [set guest to use advanced mouse](Mouse_buttons.md#if-arch-is-a-guest-virtual-machine).

##### Strange mouse wheel behavior on Guest

This is related to the current Xorg keyboard layout on Host system. Keep primary layout (e.g., English) selected on Host while working on Guest.

#### No IP address and network access for nested VMs

This issue is related to promiscuous mode which, following standard Linux practice, can only be enabled by the root user. To work around these limitations, the permissions for the networking device in question have to be changed.

Give permissions to one group:

```
# chgrp group /dev/vmnetX
```

```
# chmod g+rw /dev/vmnetX
```

Give permissions to all users:

```
# chmod a+rw /dev/vmnetX
```
