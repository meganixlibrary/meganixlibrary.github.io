---
title: "Linux allocated devices (4.x+ version): 10 char: Non-serial mice, misc features"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=10%20char,-Non%2Dserial"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 10 char: Non-serial mice, misc features

```
10 char       Non-serial mice, misc features
                0 = /dev/logibm       Logitech bus mouse
                1 = /dev/psaux        PS/2-style mouse port
                2 = /dev/inportbm     Microsoft Inport bus mouse
                3 = /dev/atibm        ATI XL bus mouse
                4 = /dev/jbm          J-mouse
                4 = /dev/amigamouse   Amiga mouse (68k/Amiga)
                5 = /dev/atarimouse   Atari mouse
                6 = /dev/sunmouse     Sun mouse
                7 = /dev/amigamouse1  Second Amiga mouse
                8 = /dev/smouse       Simple serial mouse driver
                9 = /dev/pc110pad     IBM PC-110 digitizer pad
               10 = /dev/adbmouse     Apple Desktop Bus mouse
               11 = /dev/vrtpanel     Vr41xx embedded touch panel
               13 = /dev/vpcmouse     Connectix Virtual PC Mouse
               14 = /dev/touchscreen/ucb1x00  UCB 1x00 touchscreen
               15 = /dev/touchscreen/mk712    MK712 touchscreen
              128 = /dev/beep         Fancy beep device
              129 =
              130 = /dev/watchdog     Watchdog timer port
              131 = /dev/temperature  Machine internal temperature
              132 = /dev/hwtrap       Hardware fault trap
              133 = /dev/exttrp       External device trap
              134 = /dev/apm_bios     Advanced Power Management BIOS
              135 = /dev/rtc          Real Time Clock
              137 = /dev/vhci         Bluetooth virtual HCI driver
              139 = /dev/openprom     SPARC OpenBoot PROM
              140 = /dev/relay8       Berkshire Products Octal relay card
              141 = /dev/relay16      Berkshire Products ISO-16 relay card
              142 =
              143 = /dev/pciconf      PCI configuration space
              144 = /dev/nvram        Non-volatile configuration RAM
              145 = /dev/hfmodem      Soundcard shortwave modem control
              146 = /dev/graphics     Linux/SGI graphics device
              147 = /dev/opengl       Linux/SGI OpenGL pipe
              148 = /dev/gfx          Linux/SGI graphics effects device
              149 = /dev/input/mouse  Linux/SGI Irix emulation mouse
              150 = /dev/input/keyboard Linux/SGI Irix emulation keyboard
              151 = /dev/led          Front panel LEDs
              152 = /dev/kpoll        Kernel Poll Driver
              153 = /dev/mergemem     Memory merge device
              154 = /dev/pmu          Macintosh PowerBook power manager
              155 =
              156 = /dev/lcd          Front panel LCD display
              157 = /dev/ac           Applicom Intl Profibus card
              158 = /dev/nwbutton     Netwinder external button
              159 = /dev/nwdebug      Netwinder debug interface
              160 = /dev/nwflash      Netwinder flash memory
              161 = /dev/userdma      User-space DMA access
              162 = /dev/smbus        System Management Bus
              163 = /dev/lik          Logitech Internet Keyboard
              164 = /dev/ipmo         Intel Intelligent Platform Management
              165 = /dev/vmmon        VMware virtual machine monitor
              166 = /dev/i2o/ctl      I2O configuration manager
              167 = /dev/specialix_sxctl Specialix serial control
              168 = /dev/tcldrv       Technology Concepts serial control
              169 = /dev/specialix_rioctl Specialix RIO serial control
              170 = /dev/thinkpad/thinkpad    IBM Thinkpad devices
              171 = /dev/srripc       QNX4 API IPC manager
              172 = /dev/usemaclone   Semaphore clone device
              173 = /dev/ipmikcs      Intelligent Platform Management
              174 = /dev/uctrl        SPARCbook 3 microcontroller
              175 = /dev/agpgart      AGP Graphics Address Remapping Table
              176 = /dev/gtrsc        Gorgy Timing radio clock
              177 = /dev/cbm          Serial CBM bus
              178 = /dev/jsflash      JavaStation OS flash SIMM
              179 = /dev/xsvc         High-speed shared-mem/semaphore service
              180 = /dev/vrbuttons    Vr41xx button input device
              181 = /dev/toshiba      Toshiba laptop SMM support
              182 = /dev/perfctr      Performance-monitoring counters
              183 = /dev/hwrng        Generic random number generator
              184 = /dev/cpu/microcode CPU microcode update interface
              186 = /dev/atomicps     Atomic snapshot of process state data
              187 = /dev/irnet        IrNET device
              188 = /dev/smbusbios    SMBus BIOS
              189 = /dev/ussp_ctl     User space serial port control
              190 = /dev/crash        Mission Critical Linux crash dump facility
              191 = /dev/pcl181       <information missing>
              192 = /dev/nas_xbus     NAS xbus LCD/buttons access
              193 = /dev/d7s          SPARC 7-segment display
              194 = /dev/zkshim       Zero-Knowledge network shim control
              195 = /dev/elographics/e2201    Elographics touchscreen E271-2201
              196 = /dev/vfio/vfio    VFIO userspace driver interface
              197 = /dev/pxa3xx-gcu   PXA3xx graphics controller unit driver
              198 = /dev/sexec        Signed executable interface
              199 = /dev/scanners/cuecat :CueCat barcode scanner
              200 = /dev/net/tun      TAP/TUN network device
              201 = /dev/button/gulpb Transmeta GULP-B buttons
              202 = /dev/emd/ctl      Enhanced Metadisk RAID (EMD) control
              203 = /dev/cuse         Cuse (character device in user-space)
              204 = /dev/video/em8300         EM8300 DVD decoder control
              205 = /dev/video/em8300_mv      EM8300 DVD decoder video
              206 = /dev/video/em8300_ma      EM8300 DVD decoder audio
              207 = /dev/video/em8300_sp      EM8300 DVD decoder subpicture
              208 = /dev/compaq/cpqphpc       Compaq PCI Hot Plug Controller
              209 = /dev/compaq/cpqrid        Compaq Remote Insight Driver
              210 = /dev/impi/bt      IMPI coprocessor block transfer
              211 = /dev/impi/smic    IMPI coprocessor stream interface
              212 = /dev/watchdogs/0  First watchdog device
              213 = /dev/watchdogs/1  Second watchdog device
              214 = /dev/watchdogs/2  Third watchdog device
              215 = /dev/watchdogs/3  Fourth watchdog device
              216 = /dev/fujitsu/apanel       Fujitsu/Siemens application panel
              217 = /dev/ni/natmotn           National Instruments Motion
              218 = /dev/kchuid       Inter-process chuid control
              219 = /dev/modems/mwave MWave modem firmware upload
              220 = /dev/mptctl       Message passing technology (MPT) control
              221 = /dev/mvista/hssdsi        Montavista PICMG hot swap system driver
              222 = /dev/mvista/hasi          Montavista PICMG high availability
              223 = /dev/input/uinput         User level driver support for input
              224 = /dev/tpm          TCPA TPM driver
              225 = /dev/pps          Pulse Per Second driver
              226 = /dev/systrace     Systrace device
              227 = /dev/mcelog       X86_64 Machine Check Exception driver
              228 = /dev/hpet         HPET driver
              229 = /dev/fuse         Fuse (virtual filesystem in user-space)
              230 = /dev/midishare    MidiShare driver
              231 = /dev/snapshot     System memory snapshot device
              232 = /dev/kvm          Kernel-based virtual machine (hardware virtualization extensions)
              233 = /dev/kmview       View-OS A process with a view
              234 = /dev/btrfs-control        Btrfs control device
              235 = /dev/autofs       Autofs control device
              236 = /dev/mapper/control       Device-Mapper control device
              237 = /dev/loop-control Loopback control device
              238 = /dev/vhost-net    Host kernel accelerator for virtio net
              239 = /dev/uhid         User-space I/O driver support for HID subsystem
              240 = /dev/userio       Serio driver testing device
              241 = /dev/vhost-vsock  Host kernel driver for virtio vsock
              242 = /dev/rfkill       Turning off radio transmissions (rfkill)

              243-254                 Reserved for local use
              255                     Reserved for MISC_DYNAMIC_MINOR
```
