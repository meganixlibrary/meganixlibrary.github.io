---
title: "PCI passthrough via OVMF: Passing through other devices"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/PCI_passthrough_via_OVMF#Passing_through_other_devices"
license: "GFDL-1.3-or-later"
categories: ["Virtualization"]
revision: 883556
updated: "2026-08-18"
part_of: "PCI_passthrough_via_OVMF.md"
---

# PCI passthrough via OVMF: Passing through other devices

## USB controller

If your motherboard has multiple USB controllers mapped to multiple groups, it is possible to pass those instead of USB devices. Passing an actual controller over an individual USB device provides the following advantages :

- If a device disconnects or changes ID over the course of an given operation (such as a phone undergoing an update), the virtual machine will not suddenly stop seeing it.
- Any USB port managed by this controller is directly handled by the virtual machine and can have its devices unplugged, replugged and changed without having to notify the hypervisor.
- Libvirt will not complain if one of the USB devices you usually pass to the guest is missing when starting the virtual machine.

Unlike with GPUs, drivers for most USB controllers do not require any specific configuration to work on a virtual machine and control can normally be passed back and forth between the host and guest systems with no side effects.

> **Warning:** Make sure your USB controller supports resetting: [#Passing through a device that does not support resetting](passing-through-other-devices.md#passing-through-a-device-that-does-not-support-resetting)

You can find out which USB devices correspond to which controller and how various ports and devices are assigned to each one of them using this command:

`$ for usb_ctrl in /sys/bus/pci/devices/*/usb*; do pci_path=${usb_ctrl%/*}; iommu_group=$(readlink $pci_path/iommu_group); echo "Bus $(cat $usb_ctrl/busnum) --> ${pci_path##*/} (IOMMU group ${iommu_group##*/})"; lsusb -s ${usb_ctrl#*/usb}:; echo; done`
```
Bus 1 --> 0000:00:1a.0 (IOMMU group 4)
Bus 001 Device 004: ID 04f2:b217 Chicony Electronics Co., Ltd Lenovo Integrated Camera (0.3MP)
Bus 001 Device 007: ID 0a5c:21e6 Broadcom Corp. BCM20702 Bluetooth 4.0 [ThinkPad]
Bus 001 Device 008: ID 0781:5530 SanDisk Corp. Cruzer
Bus 001 Device 002: ID 8087:0024 Intel Corp. Integrated Rate Matching Hub
Bus 001 Device 001: ID 1d6b:0002 Linux Foundation 2.0 root hub

Bus 2 --> 0000:00:1d.0 (IOMMU group 9)
Bus 002 Device 006: ID 0451:e012 Texas Instruments, Inc. TI-Nspire Calculator
Bus 002 Device 002: ID 8087:0024 Intel Corp. Integrated Rate Matching Hub
Bus 002 Device 001: ID 1d6b:0002 Linux Foundation 2.0 root hub
```

This laptop has 3 USB ports managed by 2 USB controllers, each with their own IOMMU group. In this example, Bus 001 manages a single USB port (with a SanDisk USB pendrive plugged into it so it appears on the list), but also a number of internal devices, such as the internal webcam and the bluetooth card. Bus 002, on the other hand, does not apprear to manage anything except for the calculator that is plugged into it. The third port is empty, which is why it does not show up on the list, but is actually managed by Bus 002.

Once you have identified which controller manages which ports by plugging various devices into them and decided which one you want to passthrough, simply add it to the list of PCI host devices controlled by the virtual machine in your guest configuration. No other configuration should be needed.

> **Note:** If your USB controller does not support resetting, is not in an isolated group, or is otherwise unable to be passed through then it may still be possible to accomplish similar results through [udev](../Udev.md) rules. See [\[6\]](https://github.com/olavmrk/usb-libvirt-hotplug) which allows any device connected to specified USB ports to be automatically attached to a virtual machine.

## Passing audio from virtual machine to host via PipeWire directly

This is preferable to passing audio to the pipewire's pulseaudio emulation layer.

`$ virsh edit vmname`
```
    <devices>
    ...
      <audio id="1" type="pipewire" runtimeDir="/run/user/1000">
        <input name="qemuinput"/>
        <output name="qemuoutput"/>
      </audio>
    </devices>
```

(Please change the runtimeDir value from 1000 accordingly to your desktop user uid)

To resolve 'Failed to initialize PW context' error you can modify the qemu configuration to use your user.

`/etc/libvirt/qemu.conf`
```
user = "example"
```

## Passing audio from virtual machine to host via PulseAudio

It is possible to route the virtual machine's audio to the host as an application using libvirt. This has the advantage of multiple audio streams being routable to one host output, and working with audio output devices that do not support passthrough. This requires [PulseAudio](../PulseAudio.md) to be running on the host system.

First, [install](../Help/Reading.md#installation-of-packages) [qemu-audio-pa](https://archlinux.org/packages/?name=qemu-audio-pa).

Then, remove the comment from the `#user = ""` line. Then add your username in the quotations. This tells QEMU which user's pulseaudio stream to route through.

`/etc/libvirt/qemu.conf`
```
user = "example"
```

An emulated audio setup consists of two components: An emulated sound device exposed to the guest and an audio backend connecting the sound device to the host's PulseAudio.

Of the emulated sound devices available, two are of main interest: ICH9 and usb-audio. ICH9 features both output and input but is limited to stereo. usb-audio only features audio output but supports up to 6 channels in 5.1 configuration. For ICH9 remove any pre-existing audio backend in the `<devices>` section and add:

`$ virsh edit vmname`
```
    <sound model='ich9'>
      <codec type='micro'/>
      <audio id='1'/>
    </sound>
    <audio id='1' type='pulseaudio' serverName='/run/user/1000/pulse/native'/>
```

Note the matching `id` elements. The example above assumes a single-user system with user ID 1000. Use the `id` command to find the correct ID. You can also use the `/tmp` directory if you have multiple users accessing PulseAudio:

`$ virsh edit vmname`
```
    <audio id='1' type='pulseaudio' serverName='unix:/tmp/pulse-socket'/>
```

If you get crackling or distorted sound, try experimenting with some latency settings. The following example uses 20000 microseconds:

`$ virsh edit vmname`
```
    <audio id="1" type="pulseaudio" serverName="/run/user/1000/pulse/native">
      <input latency="20000"/>
      <output latency="20000"/>
    </audio>
```

You can also try disabling the software mixer included in QEMU. This should, in theory, be more efficient and allow for lower latencies since mixing will then take place on your host only:

`$ virsh edit vmname`
```
    <audio id="1" type="pulseaudio" serverName="/run/user/1000/pulse/native">
      <input mixingEngine="no"/>
      <output mixingEngine="no"/>
    </audio>
```

For usb-audio, the corresponding elements read

`$ virsh edit vmname`
```
    <sound model='usb'>
      <audio id='1'/>
    </sound>
    <audio id='1' type='pulseaudio' serverName='/run/user/1000/pulse/native'/>
```

However, if a 5.1 configuration is required the sound device needs to be configured via QEMU command line arguments:

`$ virsh edit vmname`
```
  </devices>
  <qemu:commandline>
    <qemu:arg value='-device'/>
    <qemu:arg value='usb-audio,id=sound0,audiodev=audio1,multi=on'/>
  </qemu:commandline>
</domain>
```

The `audiodev` tag has to be set to match the audio backend's `id` element. `id='1'` corresponds to `audio1` and so on.

> **Note:**
> - You can have multiple audio backends, by simply specifying `<audio>`/`-audiodev` multiple times in your XML and by assigning them different ids. This can be useful for a use case of having two identical backends. With PulseAudio each backend is a separate stream and can be routed to different output devices on the host (using a pulse mixer like [pavucontrol](https://archlinux.org/packages/?name=pavucontrol) or [pulsemixer](https://archlinux.org/packages/?name=pulsemixer)).
> - USB 3 emulation is needed in Libvirt/QEMU to enable the usb-audio.
> - It is recommended to enable MSI interrupts with a tool such as [\[7\]](https://forums.guru3d.com/threads/windows-line-based-vs-message-signaled-based-interrupts-msi-tool.378044/) on the ICH9 audio device to mitigate any crackling, stuttering, speedup, or no audio at all after virtual machine restart.
> - If audio is crackling/stuttering/speedup etc. is still present you may want to adjust parameters such as `buffer-length` and `timer-period`, more information on these parameters and more can be found in the [qemu(1)](https://man.archlinux.org/man/qemu.1) manual.
> - Some audio chipsets such as [Realtek alc1220](https://bugzilla.kernel.org/show_bug.cgi?id=195303) may also have issues out of the box so do consider this when using any audio emulation with QEMU.
> - Improper pinning or heavy host usage without using [isolcpus](performance-tuning.md#isolating-pinned-cpus) can also influence sound bugs, especially while gaming in a virtual machine.

## Passing audio from virtual machine to host via JACK and PipeWire

It is also possible to pass the virtual machine's audio to the host via JACK and PipeWire.

First, make sure you have a working [PipeWire](../PipeWire.md) setup with [JACK support](../PipeWire.md#jack-clients).

Next, you will need to tell libvirt to run QEMU as your user:

`/etc/libvirt/qemu.conf`
```
user = "example"
```

Do not forget to [restart](../Help/Reading.md#control-of-systemd-units) `libvirtd.service`.

As a final preparation, the XML scheme has to be extended to allow passing of environment variables. For this, modify the virtual machine domain configuration

`$ virsh edit vmname`
```
<domain type='kvm'>
```

to

`$ virsh edit vmname`
```
<domain type='kvm' xmlns:qemu='http://libvirt.org/schemas/domain/qemu/1.0'>
```

Then, you can add the actual audio config to your virtual machine:

`$ virsh edit vmname`
```
    <devices>
    ...
      <audio id="1" type="jack">
        <input clientName="vm-win10" connectPorts="your-input"/>
        <output clientName="vm-win10" connectPorts="your-output"/>
      </audio>
    </devices>
      <qemu:commandline>
        <qemu:env name="PIPEWIRE_RUNTIME_DIR" value="/run/user/1000"/>
        <qemu:env name="PIPEWIRE_LATENCY" value="512/48000"/>
      </qemu:commandline>
 </domain>
```

> **Note:** Use a tool like [carla](https://archlinux.org/packages/?name=carla) to figure out which input and outputs you want.

Note the matching `id` elements. Above's example assumes a single-user system with user ID 1000. Use the `id` command to find the correct ID.

You might have to play with the `PIPEWIRE_LATENCY` values to get to the desired latency without crackling.

## Passing audio from virtual machine to host via Scream

It is possible to pass the virtual machine's audio through a bridged network such as the one provided by Libvirt or by adding a IVSHMEM device to the host by using a application called [Scream](https://github.com/duncanthrax/scream). This section will only cover using PulseAudio as a receiver on the host. See the project page for more details and instructions on other methods.

### Using Scream with a bridged network

> **Note:**
> - This is the *preferred* way to use this, although results may vary per user
> - It is recommend to use the [#Virtio network](performance-tuning.md#virtio-network) adapter while using Scream, other virtual adapters provided by QEMU such as **e1000e** may lead to poor performance

To use scream via your network you will want to find your bridge name via `ip a`, in most cases it will be called **br0** or **virbr0**. Below is a example of the command needed to start the Scream application:

```
$ scream -o pulse -i virbr0 &
```

> **Warning:** This will not work with a **macvtap bridge** as that does not allow host to guest communication, also make sure you have the proper firewall ports open for it to communicate with the virtual machine

### Adding the IVSHMEM device to use Scream with IVSHMEM

With the virtual machine turned off, edit the machine configuration

`$ virsh edit vmname`
```
...
<devices>
    ...
  <shmem name='scream-ivshmem'>
    <model type='ivshmem-plain'/>
    <size unit='M'>2</size>
  </shmem>
</devices>
...
```

In the above configuration, the size of the IVSHMEM device is 2MB (the recommended amount). Change this as needed.

Now refer to [#Adding IVSHMEM Device to virtual machines](special-procedures.md#adding-ivshmem-device-to-virtual-machines) to configure the host to create the shared memory file on boot, replacing `looking-glass` with `scream-ivshmem`.

#### Configuring the Windows guest for IVSHMEM

The correct driver must be installed for the IVSHMEM device on the guest. See [#Installing the IVSHMEM Host to Windows guest](special-procedures.md#installing-the-ivshmem-host-to-windows-guest). Ignore the part about `looking-glass-host`.

Install the [Scream](https://github.com/duncanthrax/scream/releases) virtual audio driver on the guest. If you have secure boot enabled for your virtual machine, you may need to disable it.

Using the registry editor, set the DWORD `HKLM\SYSTEM\CurrentControlSet\Services\Scream\Options\UseIVSHMEM` to the size of the IVSHMEM device in MB. Note that scream identifies its IVSHMEM device using its size, so make sure there is only one device of that size (the suggested default is `2` for 2MB).

Use the following command in an admin CMD shell to create both key and DWORD: `REG ADD HKLM\SYSTEM\CurrentControlSet\Services\Scream\Options /v UseIVSHMEM /t REG_DWORD /d 2` ([sourced from scream on Github](https://github.com/duncanthrax/scream))

##### Configuring the host

Install [scream](https://aur.archlinux.org/packages/scream/) (AUR).

Create a [systemd user service](../Systemd/User.md) to control the receiver:

`~/.config/systemd/user/scream-ivshmem-pulse.service`
```
[Unit]
Description=Scream IVSHMEM pulse receiver
After=pulseaudio.service
Wants=pulseaudio.service

[Service]
Type=simple
ExecStartPre=/usr/bin/truncate -s 0 /dev/shm/scream-ivshmem
ExecStartPre=/usr/bin/dd if=/dev/zero of=/dev/shm/scream-ivshmem bs=1M count=2
ExecStart=/usr/bin/scream -m /dev/shm/scream-ivshmem

[Install]
WantedBy=default.target
```

Edit `count=2` with the size of the IVSHMEM device in MiB.

> **Tip:** If you are using [PipeWire](../PipeWire.md), replace `pulseaudio.service` with `pipewire-pulse.service` and add `After=wireplumber.service`.

Now [start](../Help/Reading.md#control-of-systemd-units) the `scream-ivshmem-pulse.service` [user unit](../Systemd/User.md).

To have it automatically start on next login, [enable](../Help/Reading.md#control-of-systemd-units) the [user unit](../Systemd/User.md).

## Physical disk/partition

Raw and qcow2 especially can have noticeable overhead for heavy IO. A whole disk or a partition may be used directly to bypass the filesystem and improve I/O performance. If you wish to dual boot the guest OS natively you would need to pass the entire disk without any partitioning. It is suggested to use /dev/disk/by- paths to refer to the disk since /dev/sdX entries can change between boots. To find out which disk/partition is associated with the one you would like to pass:

`$ ls -l /dev/disk/by-id/*`
```
/dev/disk/by-id/ata-ST1000LM002-9VQ14L_Z0501SZ9 -> ../../sdd
```

See [#Virtio disk](performance-tuning.md#virtio-disk) on how to add these with libvirt XML. You can also add the disk with Virt-Manager's **Add Hardware** menu and then type the disk you want in the **Select or create custom storage** box, e.g. **/dev/disk/by-id/ata-ST1000LM002-9VQ14L_Z0501SZ9**

## Gotchas

### Passing through a device that does not support resetting

When the virtual machine shuts down, all devices used by the guest are deinitialized by its OS in preparation for shutdown. In this state, those devices are no longer functional and must then be power-cycled before they can resume normal operation. Linux can handle this power-cycling on its own, but when a device has no known reset methods, it remains in this disabled state and becomes unavailable. Since Libvirt and Qemu both expect all host PCI devices to be ready to reattach to the host before completely stopping the virtual machine, when encountering a device that will not reset, they will hang in a "Shutting down" state where they will not be able to be restarted until the host system has been rebooted. It is therefore recommended to only pass through PCI devices which the kernel is able to reset, as evidenced by the presence of a `reset` file in the PCI device sysfs node, such as `/sys/bus/pci/devices/0000:00:1a.0/reset`.

The following bash command shows which devices can and cannot be reset.

`for iommu_group in $(find /sys/kernel/iommu_groups/ -maxdepth 1 -mindepth 1 -type d);do echo "IOMMU group $(basename "$iommu_group")"; for device in $(\ls -1 "$iommu_group"/devices/); do if [[ -e "$iommu_group"/devices/"$device"/reset ]]; then echo -n "[RESET]"; fi; echo -n $'\t';lspci -nns "$device"; done; done`
```
IOMMU group 0
	00:00.0 Host bridge [0600]: Intel Corporation Xeon E3-1200 v2/Ivy Bridge DRAM Controller [8086:0158] (rev 09)
IOMMU group 1
	00:01.0 PCI bridge [0604]: Intel Corporation Xeon E3-1200 v2/3rd Gen Core processor PCI Express Root Port [8086:0151] (rev 09)
	01:00.0 VGA compatible controller [0300]: NVIDIA Corporation GK208 [GeForce GT 720] [10de:1288] (rev a1)
	01:00.1 Audio device [0403]: NVIDIA Corporation GK208 HDMI/DP Audio Controller [10de:0e0f] (rev a1)
IOMMU group 2
	00:14.0 USB controller [0c03]: Intel Corporation 7 Series/C210 Series Chipset Family USB xHCI Host Controller [8086:1e31] (rev 04)
IOMMU group 4
[RESET]	00:1a.0 USB controller [0c03]: Intel Corporation 7 Series/C210 Series Chipset Family USB Enhanced Host Controller #2 [8086:1e2d] (rev 04)
IOMMU group 5
[RESET]	00:1b.0 Audio device [0403]: Intel Corporation 7 Series/C210 Series Chipset Family High Definition Audio Controller [8086:1e20] (rev 04)
IOMMU group 10
[RESET]	00:1d.0 USB controller [0c03]: Intel Corporation 7 Series/C210 Series Chipset Family USB Enhanced Host Controller #1 [8086:1e26] (rev 04)
IOMMU group 13
	06:00.0 VGA compatible controller [0300]: NVIDIA Corporation GM204 [GeForce GTX 970] [10de:13c2] (rev a1)
	06:00.1 Audio device [0403]: NVIDIA Corporation GM204 High Definition Audio Controller [10de:0fbb] (rev a1)
```

This signals that the xHCI USB controller in 00:14.0 cannot be reset and will therefore stop the virtual machine from shutting down properly, while the integrated sound card in 00:1b.0 and the other two controllers in 00:1a.0 and 00:1d.0 do not share this problem and can be passed without issue.
