---
title: "MATLAB"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/MATLAB"
license: "GFDL-1.3-or-later"
aliases: ["Matlab"]
categories: ["Numerical analysis"]
revision: 888330
updated: "2026-10-19"
---

# MATLAB

**Related articles**

- [Octave](Octave.md)
- [Sage-mathematics](SageMath.md)
- [Mathematica](Mathematica.md)

From the [official website](https://www.mathworks.com/products/matlab.html):

MATLAB is a programming and numeric computing platform used by millions of engineers and scientists to analyze data, develop algorithms, and create models.

## Installation

MATLAB is proprietary software produced by The MathWorks and requires a license to obtain, install, and activate. New versions of MATLAB are released twice a year, release names are composed of `R`, the year of the release and `a` or `b`.

Arch Linux is not in the list of [officially supported distributions](https://www.mathworks.com/support/requirements/matlab-linux.html).

A complete copy of the MATLAB software must be obtained before it can be installed. The MATLAB software is available to licenses holders on both a DVD and through the [MathWorks website](https://www.mathworks.com). In addition to the software a file installation key is required.

It is possible to install MATLAB either with the [MATLAB Package Manager](https://github.com/mathworks-ref-arch/matlab-dockerfile/blob/main/MPM.md) ([matlab-mpm](https://aur.archlinux.org/packages/matlab-mpm/) (AUR)), [matlab](https://aur.archlinux.org/packages/matlab/) (AUR), or from the MATLAB installation software directly. The recommended and most robust method is by using the MATLAB Package Manager, as it automates the installation of both MATLAB and toolboxes. Since the standard MATLAB installer does not support [Wayland](Wayland.md), the MPM is the only way to install MATLAB if running Wayland. Please note that MATLAB itself will require [xorg-xwayland](https://archlinux.org/packages/?name=xorg-xwayland).

### Installing with MATLAB Package Manager (MPM)

[MATLAB Package Manager](https://github.com/mathworks-ref-arch/matlab-dockerfile/blob/main/MPM.md) (MPM) offers a streamlined method to install MATLAB and accompanying MathWorks products on Linux systems, directly from the command line. This utility facilitates programmatic installation without necessitating user sign-in, a File Installation Key, or a pre-acquired license file, deferring activation and licensing to post-installation.

MPM permits specification of MATLAB release version, additional toolboxes, and installation directory. Additionally, it serves well for constructing MATLAB Docker containers. As of 2023, the MATLAB installer does not support [Wayland](Wayland.md), and this is an easy way to install MATLAB via the command line.

Download [matlab-mpm](https://aur.archlinux.org/packages/matlab-mpm/) (AUR) from the AUR (alternatively download it from <https://www.mathworks.com/mpm/glnxa64/mpm>), make it [executable](Help/Reading.md#make-executable) and add it to the `PATH` environment variable, see [Environment variables#Examples](Environment_variables.md#examples).

To install MATLAB R2026a along with select toolboxes to a specified directory, the command could be for example:

```
$ matlab-mpm install --release=R2026a --destination=~/matlab MATLAB Simulink Deep_Learning_Toolbox Parallel_Computing_Toolbox
```

> **Note:** Starting with `1:2026.4+r147.g87963d3-1`, [matlab-mpm](https://aur.archlinux.org/packages/matlab-mpm/) (AUR) no longer provides the `/usr/bin/mpm` symlink to not conflict with [meta-package-manager](https://aur.archlinux.org/packages/meta-package-manager/) (AUR). Use `/usr/bin/matlab-mpm` instead.

The full list of correctly formatted product names can be found within the [template input files](https://github.com/mathworks-ref-arch/matlab-dockerfile/tree/main/mpm-input-files). You can download each one individually with the following command:

```
$ curl -fL https://www.mathworks.com/content/dam/mathworks/mathworks-dot-com/products/mpm/mpm-input-r2026b.txt -o /tmp/mpm-input-r2026b.txt
```

> **Tip:** [matlab-mpm-input](https://aur.archlinux.org/packages/matlab-mpm-input/) (AUR) provides the template input files for all MATLAB versions since 2017. They contain information about the update level of MATLAB that will be installed (e.g. R2026b Update 1, 2, 3, ...), the installation path to be used by `matlab-mpm` and everything that you can install, like products, support packages and optional features.
>
> You can download and extract the package's contents to e.g. `/tmp/matlab-mpm-input`, edit the file relevant to the version you wish to install and then parse it as a argument to `matlab-mpm` (must be a full path):
> ```
> $ matlab-mpm install --inputfile="/tmp/matlab-mpm-input/R2026b.txt"
> ```

After installation is complete, MATLAB must be activated separately. The activation client depends on the MATLAB release.

For MATLAB R2022a and earlier, run:

```
$ ~/matlab/bin/activate_matlab.sh
```

For MATLAB R2022b and later, run:

```
$ ~/matlab/bin/glnxa64/MathWorksProductAuthorizer.sh
```

The activation client will guide you through signing in to your MathWorks Account and selecting the license to activate.

### Installing from the MATLAB installation software

The MATLAB installation software is self contained and does not require any additional packages to install in silent mode. To install with the GUI a working [Xorg](Xorg.md) graphical display is necessary. [Wayland](Wayland.md) is not officially supported yet, so it will run in a [Xwayland](Wayland.md#xwayland) session. The installation is handled by the `install` script. You can run the script as root to install MATLAB system-wide or your user to install it only for you.

During the installation, you are asked if you want symlinks to be created. If you did not choose to do so, you can now manually create a symlink in `/usr/local/bin` to make it easier to launch in terminal:

```
# ln -vs {MATLABROOT}/bin/matlab /usr/local/bin
```

Or you could add the MATLAB install path to the `PATH` environment variable.

> **Note:** If the installation crashes with `Failed to launch web window with error: Unable to launch the MATLABWindow application.`, see [#Unable to launch the MATLABWindow application](MATLAB.md#unable-to-launch-the-matlabwindow-application) for a workaround.

### Installing from the AUR package

The [matlab](https://aur.archlinux.org/packages/matlab/) (AUR) package is designed to allow MATLAB to be integrated into and managed by Arch. The advantage of the [matlab](https://aur.archlinux.org/packages/matlab/) (AUR) package is that it manages dependencies and some of the nuances of the installation process. Note however, that the package does not contain the installation files, and you are expected to place them in the cloned package folder yourself. It can be problematic to build the package using [AUR helpers](https://wiki.archlinux.org/title/AUR_helpers), so you are expected to do so manually. You can obtain the actual MATLAB software using the installer from [the MathWorks website](https://www.mathworks.com).

> **Warning:** The EULA for the proprietary MATLAB software is restrictive and it prohibits distribution and modification of the installation files. The installation method described in this section should only be performed on the system on which the software is going to be installed and the package should be deleted from the installation location and the [pacman](https://wiki.archlinux.org/title/Pacman) cache following installation. Redistributing the built package is a violation of the MATLAB EULA.

- Clone the [matlab](https://aur.archlinux.org/packages/matlab/) (AUR) package and `cd` into it.
- Download the zip file containing the MATLAB installer from MathWorks into the current directory.
- Run the extracted installer with:

```
$ ./matlab/install
```

- The installer gives you a choice of either installing the software now or only downloading selected modules. Choose the second option. This option may also be under the "Advanced Options" dropdown menu.
- The installer will give you an option to change the download path. You might want to change it to something temporary (like `/tmp` if you have big enough ram disk) as you will soon move the contents to a different location.
- Wait for the download to finish and close the installer. Merge the downloaded archives into the extracted `matlab` subdirectory:

```
$ rsync -a /selected/download/folder/YYYY_MM_DD_HH_MM_SS/ matlab
```

- Then package the directory into a tarball:

```
$ tar -cvf matlab.tar matlab
```

- Download your licence:Go to [your MathWorks account](https://mathworks.com/mwaccount/) and click on the licence number you want to use. Then, go to the *Install and activate* tab and select *Activate to retrieve licence File*. Follow the instructions and download the licence file needed for the installation. Name the file `matlab.lic` and place it in the AUR package directory. There will also be a File Installation Key (FIK) visible on the MathWorks website. Copy-paste it in a new file named `matlab.fik` and save it next to `PKGBUILD` just like you did with the `matlab.lic`.
- Now, you will create a pacman package. You can customize the modules you want the package to contain by modifying the `PKGBUILD` or leave it at default:

`PKGBUILD`
```
...
# Limit products to lower size, set this to true to do a partial install
partialinstall=false
# Example list of products for a partial install; check README.md for details
products=(
  "MATLAB"
  #---MATLAB Product Family---#
  "Curve_Fitting_Toolbox"           # Math and Optimization
  "Database_Toolbox"              # Database Access and Reporting
  "Deep_Learning_HDL_Toolbox"
  "Deep_Learning_Toolbox"
  "DSP_System_Toolbox"
  "Global_Optimization_Toolbox"
  "GPU_Coder"
  "MATLAB_Coder"                # Code Generation
  "MATLAB_Compiler"               # Application Deployement
  "MATLAB_Compiler_SDK"
  "Optimization_Toolbox"
  "Parallel_Computing_Toolbox"        # Parallel computing
  "Partial_Differential_Equation_Toolbox"
  "Reinforcement_Learning_Toolbox"
  "Statistics_and_Machine_Learning_Toolbox"   # AI, Data Science, Statistics
  "Symbolic_Math_Toolbox"
  "Text_Analytics_Toolbox"
  #---Application Products---#
  "Audio_Toolbox"
  "Bioinformatics_Toolbox"          # Computational Biology
  "Computer_Vision_Toolbox"
  "Image_Processing_Toolbox"          # Image Processing and Computer Vision
  "Signal_Processing_Toolbox"         # Signal Processing
  "Wavelet_Toolbox"
)
...
```

- Finally, use `makepkg` command to build and install the package:

```
$ makepkg -sir
```

### Installing offline documentation

[Since R2023a](https://www.mathworks.com/matlabcentral/answers/1886612-how-do-i-download-and-install-documentation-on-offline-machines), MATLAB documentation is accessed online by default and must be installed separately for offline use.

> **Note:** Documentation is installed for the products available in the specified MATLAB release. The complete documentation set for a given release requires well over 10 GB. Repeat the installation for each MATLAB release as necessary. For R2022b and earlier, [the installation procedure differs](https://www.mathworks.com/matlabcentral/answers/1886612-how-do-i-download-and-install-documentation-on-offline-machines) from what is described below.

#### Installation via MATLAB

While connected to the internet, open MATLAB and navigate to Home → Settings → MATLAB → Help (called Preferences before R2025a). Set Documentation Location to Installed locally, click Install Documentation, and restart MATLAB.

#### Installation via MPM

Alternatively, download the documentation ISO corresponding to your MATLAB release from [MathWorks](https://www.mathworks.com/help/install/ug/install-documentation-on-offline-machines.html), then [mount](File_systems.md#mount-a-file-system) it to e.g. `~/matlab-doc-iso`:

```
$ mkdir -vp ~/matlab-doc-iso
# mount -o ro,loop /path/to/documentation.iso ~/matlab-doc-iso
```

Then, use either `matlab-mpm` provided by [the AUR package](MATLAB.md#installing-with-matlab-package-manager-mpm) or the `mpm` binary that comes with the ISO ([recommended by MathWorks](https://www.mathworks.com/help/install/ug/install-documentation-on-offline-machines.html)) to install the offline documentation:

```
$ ~/matlab-doc-iso/bin/glnxa64/mpm install-doc --matlabroot=~/matlab --source=~/matlab-doc-iso/archives --destination=~/matlab/SupportPackages/RXXXXy
```

The `--destination` parameter can be used to specify the installation path for the documentation.

> **Note:** The `--source` parameter is optional if using the `mpm` binary provided with the ISO file, otherwise it is mandatory. It is also [not recommended](https://www.mathworks.com/matlabcentral/answers/1886612-how-do-i-download-and-install-documentation-on-offline-machines) to install documentation as root, because then it would only be available to the root user.

After the installation finishes, [unmount](File_systems.md#unmount-a-file-system) the ISO file as it is no longer needed.

#### Configure MATLAB to use the offline documentation

Execute [the following command](https://www.mathworks.com/help/install/ug/install-documentation-on-offline-machines.html) in the MATLAB Command Window:

```
>> settings().matlab.help.DocLocation.PersonalValue='INSTALLED';
```

If you chose a custom installation path, you must tell MATLAB with the following command:

```
>> docroot('<custom/doc/install/folder>/help')
```

In order to [verify if the offline documentation is available](https://www.mathworks.com/help/install/ug/install-documentation-on-offline-machines.html), restart MATLAB and run `doc` on the Command Window. The documentation should open in your default browser from a local address, e.g. `http://127.0.0.1:12345`. If the browser does not launch, see [#System web browser does not launch](MATLAB.md#system-web-browser-does-not-launch).

#### Remove documentation for older releases

Since you have to install the documentation separately for each MATLAB release, it probably is a good idea to remove the documentation for older releases, saving up storage space.

For MATLAB R2023a and later, offline documentation is installed by default in the `help` subdirectory of the support package root, which can be determined using the following command in the Command Window:

```
>> matlabshared.supportpkg.getSupportPackageRoot
```

To remove the offline documentation for an older release, [delete its corresponding `help` directory](https://www.mathworks.com/help/install/ug/uninstall-matlab-toolboxes-and-support-packages.html). If a custom installation directory was specified using `mpm install-doc --destination`, remove the `help` subdirectory from that location instead.

Be careful not to delete the entire support package root unless you also intend to remove its support packages and optional features.

### Desktop entry

Optionally create a [desktop entry](Desktop_entries.md). The MIME type of MATLAB files is `text/x-matlab`.

Start `matlab` with:

- `-desktop` to run Matlab without a terminal.
- `-nosplash` to prevent the splash screen from showing up (unsupported and ignored since R2025a [\[1\]](https://www.mathworks.com/help/matlab/ref/matlablinux.html)).
- `-useStartupFolderPref` to use the folder specified by the **Initial working folder** preference [\[2\]](https://it.mathworks.com/help/matlab/matlab_env/matlab-startup-folder.html)

In order for icons to appear correctly `StartupWMClass` needs to be set in the desktop entry. To find it out start MATLAB, run `xprop | grep WM_CLASS` and select the MATLAB window.

Example desktop entry:

`/usr/share/applications/matlab.desktop`
```
[Desktop Entry]
Type=Application
Terminal=false
MimeType=text/x-matlab
Exec=/usr/local/MATLAB/R20xyz/bin/matlab -desktop -useStartupFolderPref
Name=MATLAB
Icon=matlab
Categories=Development;Math;Science
Comment=Scientific computing environment
StartupNotify=true
```

If one need to set environment variable, one could prepend `env` in `Exec`, for example, to system's libfreetype:

```
Exec=env LD_PRELOAD=/usr/lib/libfreetype.so.6 matlab
```

One might want to use the system's `libstdc++`.

## Configuration

### Running on Wayland

To make MATLAB run on Wayland, set the [environment variable](Environment_variables.md) `QT_QPA_PLATFORM=xcb`.

### Java

The MATLAB software is bundled with a JVM and therefore it is not necessary to install [Java](Java.md). The JVM version supported by MATLAB is listed in [Versions of OpenJDK Compatible with MATLAB by Release](https://www.mathworks.com/support/requirements/openjdk.html) or simply type `version -java` in MATLAB. One could set the `MATLAB_JAVA` environment variable to use custom JVM, for example, to specify the [jre8-openjdk](https://archlinux.org/packages/?name=jre8-openjdk) JRE, launch MATLAB with:

```
$ env MATLAB_JAVA=/usr/lib/jvm/java-8-openjdk/jre matlab
```

### OpenGL acceleration

> **This article or section is out of date.** **Reason:** Since R2025a, [MATLAB now uses WebGL rendering](https://blogs.mathworks.com/graphics-and-apps/2025/10/20/webgl-matlabs-new-graphics-rendering-system/) and the `opengl` command has been removed. (Discuss in [Talk:MATLAB#OpenGL acceleration section is outdated since R2025a](https://wiki.archlinux.org/title/Talk:MATLAB#OpenGL_acceleration_section_is_outdated_since_R2025a))

MATLAB can take advantage of hardware based 2D and 3D OpenGL acceleration. Support for hardware acceleration needs to be configured outside of MATLAB. Appropriate [video drivers](https://wiki.archlinux.org/title/Video_driver) need to be installed along with the OpenGL utility library [glu](https://archlinux.org/packages/?name=glu) package. If X11 forwarding is being used, the video drivers need to be installed on both the client and server. To check if MATLAB is making use of hardware based OpenGL acceleration run:

```
$ matlab -nodesktop -nosplash -r "opengl info; exit" | grep Software
```

If "software rendering" is not "false", then there is a problem with your hardware acceleration. If this is the case make sure OpenGL is configured correctly on the system. This can be done with the `glxinfo` program from the [mesa-utils](https://archlinux.org/packages/?name=mesa-utils) package:

```
$ glxinfo | grep "direct rendering"
```

If "direct rendering" is not "yes", then there is likely a problem with your system configuration.

If glxinfo works but not matlab, you can try to run:

```
$ export LD_PRELOAD=/usr/lib/libstdc++.so; export LD_LIBRARY_PATH=/usr/lib/xorg/modules/dri/; matlab -nodesktop -nosplash -r "opengl info; exit" | grep Software
```

If it works, you can edit Matlab launcher script to add:

```
export LD_PRELOAD=/usr/lib/libstdc++.so
export LD_LIBRARY_PATH=/usr/lib/dri/
```

After these changes, you may see low-level graphics errors in the MATLAB console such as:

```
com.jogamp.opengl.GLException: X11GLXDrawableFactory - Could not initialize shared resources for X11GraphicsDevice[type .x11, connection :0, unitID 0, handle 0x0, owner false, ResourceToolkitLock[obj 0x76ddc7cd, isOwner false, <6876ff80, 5d5c50dc>[count 0, qsz 0, owner <NULL>]]]
    at jogamp.opengl.x11.glx.X11GLXDrawableFactory$SharedResourceImplementation.createSharedResource(X11GLXDrawableFactory.java:326)
    at jogamp.opengl.SharedResourceRunner.run(SharedResourceRunner.java:297)
    at java.lang.Thread.run(Thread.java:748)
Caused by: java.lang.NullPointerException
    at jogamp.opengl.GLContextImpl.makeCurrent(GLContextImpl.java:688)
    at jogamp.opengl.GLContextImpl.makeCurrent(GLContextImpl.java:580)
    at jogamp.opengl.x11.glx.X11GLXDrawableFactory$SharedResourceImplementation.createSharedResource(X11GLXDrawableFactory.java:297)
    ... 2 more
```

In that case, create a file with the name 'java.opts' in the directory where MATLAB is executed (for example `/usr/local/MATLAB/R2020a/bin/glnxa64`) with the following line:

`java.opts`
```
-Djogl.disable.openglarbcontext=1
```

### Sound

To confirm that MATLAB is able to use the default soundcard to present sounds run:

```
$ matlab -nodesktop -nosplash -r "load handel; sound(y, Fs); pause(length(y)/Fs); exit" > /dev/null
```

This should play an except from Handel's "Hallelujah Chorus." If this fails make sure [ALSA](Advanced_Linux_Sound_Architecture.md) is properly configured. This can be done with the `speaker-test` program from the [alsa-utils](https://archlinux.org/packages/?name=alsa-utils) package:

```
$ speaker-test
```

If you do not hear anything, then there is likely a problem with your system configuration.

### GPU computing

MATLAB can take advantage of [CUDA enabled GPUs](https://www.mathworks.co.uk/discovery/matlab-gpu.html) to speed up applications. In order to take advantage of a supported GPU install the [nvidia-utils](https://archlinux.org/packages/?name=nvidia-utils), [ocl-icd](https://archlinux.org/packages/?name=ocl-icd), [opencl-nvidia](https://archlinux.org/packages/?name=opencl-nvidia), and [cuda](https://archlinux.org/packages/?name=cuda) packages. To check if MATLAB is able to utilize the GPU run:

```
$ matlab -nodesktop -nosplash -r "x=rand(10, 'single'); g=gpuArray(x); Success=isequal(gather(g), x), exit"  | sed -ne '/Success =/,$p'
```

### Install supported compilers

In order to access the full functionality of MATLAB (e.g., to use Simulink, Builder JA, and MEX-file compilation), supported versions of the `gcc`, `g++`, `gfortran`, and `jdk` compilers must be installed. Details about the supported compilers for the [current release](https://www.mathworks.com/support/compilers.html) and [previous releases](https://www.mathworks.com/support/sysreq/previous_releases.html) are available online. Many of the supported `gcc`, `g++`, `jdk` compiler versions for past MATLAB releases are available from the [AUR](https://wiki.archlinux.org/title/Arch_User_Repository) (e.g., [gcc43](https://aur.archlinux.org/packages/gcc43/) (AUR), [gcc44](https://aur.archlinux.org/packages/gcc44/) (AUR), [gcc47](https://aur.archlinux.org/packages/gcc47/) (AUR), [gcc49](https://aur.archlinux.org/packages/gcc49/) (AUR)and [jdk7](https://aur.archlinux.org/packages/jdk7/) (AUR)), while past versions of the `gfortran` compilers are not packaged.

To use previous versions of the `gcc`, `g++`, and `gfortran` compilers with MEX files, edit `${MATLAB}/bin/mexopts.sh` and replace all occurrences of `CC='gcc'` with `CC='gcc-4.X'`, `CXX='g++'` with `CXX='g++-4.X'`, and `FC='gfortran'` with `FC='gfortran-4.X'`, where `X` is the compiler version appropriate for the particular MATLAB release.

> **Note:**
> - Newer versions of Matlab (at least 2017a) does not seem to respect the `${MATLAB}/bin/mexopts.sh` customization. Instead it uses `${MATLAB}/bin/glnxa64/mexopts/LANG_glnxa64.xml` file.
> - Though, it is not officially supported, one could still use higher version of compiler, and ignore the warnings.

### Help browser

The help browser uses valuable slots in the dynamic thread vector and causes competition with core functionality provided by libraries like the BLAS that also depend on the dynamic thread vector. The help browser can be configured to use fewer slots in the dynamic thread vector with

```
>> webutils.htmlrenderer('basic');
```

This is a persistent change and to reverse it use

```
>> webutils.htmlrenderer('default');
```

### Serial port access

To successfully connect to any serial port, MATLAB expects to have write access directly to `/var/lock` which is not allowed on Arch Linux for security reasons. Instead of allowing this access just for MATLAB, you can work around this problem by redirecting device locking using [lockdev-redirect](https://aur.archlinux.org/packages/lockdev-redirect/) (AUR). All you have to do is executing MATLAB like this:

```
# lockdev-redirect /{MATLAB}/bin/matlab
```

If you have created a .desktop file as shortcut to MATLAB, then add "lockdev-redirect" as a prefix to your "Exec=" entry.

### HiDPI and 4k

See [HiDPI#MATLAB](HiDPI.md#matlab).

## Troubleshooting

### Warning: Initializing MATLAB Graphics failed

This error seems to happen on multi-monitor setups, see [this forum post](https://www.mathworks.com/matlabcentral/answers/611786-warning-initializing-matlab-graphics-failed#comment_1131148).

### X11GLXDrawableFactory - Could not initialize shared resources for X11GraphicsDevice

Create a file java.opts in the folder where the matlab executable is:

`java.opts`
```
-Djogl.disable.openglarbcontext=1
```

or look at [this forum post](https://www.mathworks.com/matlabcentral/answers/392743-r2018a-glexception-error-on-linux) for other solutions

or disable hardware acceleration:

```
>> opengl('save','software')
```

### Black screen in help browser and livescripts

In order to use help browser and livescripts install [libselinux](https://aur.archlinux.org/packages/libselinux/) (AUR).

### Static TLS errors

MATLAB has a number of libraries that have been compiled with static thread local storage (TLS) including the help browser `doc` and the BLAS libraries. For example,

```
>> doc('help');
>> ones(10)*randn(10);
Error using  *
BLAS loading error:
dlopen: cannot load any more object with static TLS
```

is related to the bugs:

- [961964](https://www.mathworks.de/support/bugreports/961964) for which patched libraries are available from [MathWorks](http://www.mathworks.de/support/bugreports/license/accept_license/5730?fname=attachment_961964_12b_13a_13b_14a_glnxa64_2014-01-30.zip&geck_id=961964) \[[dead link](https://en.wikipedia.org/wiki/Wikipedia:Link_rot) 2020-03-30—HTTP 404\]
- [1003952](https://www.mathworks.com/support/bugreports/1003952) for which workarounds exist

A more general solution of recompiling `glibc` has also been suggested. [\[3\]](https://stackoverflow.com/a/19468365)

### Blank/grey UI when using WM (non-reparenting window manager)

See [Java#Gray window, applications not resizing with WM, menus immediately closing](Java.md#gray-window-applications-not-resizing-with-wm-menus-immediately-closing).

### Corrupted text and fonts in menus and fields

If you notice that the menus or the input fields are corrupted or not appearing correctly then you can try to activate the *"Use antialiasing to smooth desktop fonts"* option in Matlab preferences, it seems to solve the problem. Go to *Preferences > Matlab > Fonts* and activate it. You will need to restart Matlab in order to take effect.

### Installation dependencies missing

Matlab might complain that it cannot find a package. Look at the package name and install it with [Pacman](https://wiki.archlinux.org/title/Pacman), or in the case of x86_64 there are some libraries only in [AUR](https://wiki.archlinux.org/title/Arch_User_Repository). [matlab](https://aur.archlinux.org/packages/matlab/) (AUR) contains a list of up-to-date dependencies for the newest Matlab version.

See also [#Unable to launch the MATLABWindow application](MATLAB.md#unable-to-launch-the-matlabwindow-application).

### Installation error: archive is not a ZIP archive

During the installation you can get:

```
The following error was detected while installing package_name: archive is not a ZIP archive
Would you like to retry installing package_name? If you press No, the installer will exit without completing the installation. More information can be found at /tmp/mathworks_root.log
```

Matlab downloads all packages to `/tmp/` directory which resides in RAM and is maximum size of half of available memory. In this case it is not enough for installation files and Matlab 2019a installer will warn you about this. If it did not, or if you ignored the warning, you will have got the above error.

You can either [resize tmpfs](Tmpfs.md#examples) (3,5 GB is not enough, 6 GB works), or remove packages from base install and add them later with built-in Matlab add-on installer.

### Install-time library errors

- Make sure that the symlink `bin/glnx64/libstdc++.so.6` is pointing to the correct version of `libstdc++.so.xx` (which is also in the same directory and has numbers where 'xx' is). By default, it may be pointing to an older (and nonexistent) version (different value for 'xx').

- Make sure the device you are installing from is not mounted as `noexec`

- If you downloaded the files from Mathworks' website, make sure they are not on an NTFS or FAT partition, because that can mess up the symlinks. Ext4 or Ext3 should work.

### Hangs on rendering or exiting with Intel graphics

Some users have reported issues with DRI3 enabled on Intel Graphics chips. A possible workaround is to disable DRI3 and run MATLAB with hardware rendering on DRI2; to do so, launch MATLAB with the environment variable LIBGL_DRI3_DISABLE set to 1:

```
LIBGL_DRI3_DISABLE=1 /{MATLAB}/bin/matlab
```

If the previous workaround does not work, the issue can be circumvented by selecting software rendering with the MATLAB command (beware, performance may be very poor when doing e.g. big or complex 3D plots):

```
opengl('save','software')
```

See [\[4\]](https://bugzilla.redhat.com/show_bug.cgi?id=1357571) and [\[5\]](https://bugs.freedesktop.org/show_bug.cgi?id=96671) for more.

### LiveScript errors

If you get the error when attempting to load or create a LiveScript:

```
 Viewing matlab live script files is not currently supported by this operating system configuration
```

- It could be because of broken symlinks of [libgcrypt](https://archlinux.org/packages/?name=libgcrypt) and other dependencies, after system updates. On the first start of the Live Editor the components are extracted and these libary symlinks are created (if not existing).
  A solution is to simply delete the whole folder containing the broken symlinks and the extracted components, which are in the installation directory:

```
matlab_root/sys/jxbrowser-chromium
```

Or, if the installation directory is not user writable, then in:

```
~/.matlab/R2017b/HtmlPanel
```

Matlab will then regenerate the contents on the next Live Editor start.

A better option is to replace libgcrypt symlink in this extraction directory with a less precise one. For example, after extraction, this link to /lib64/libgcrypt.so.20.2.4 is created. Replace it with e.g. /lib64/libgcrypt.so.20.

Matlab R2020 does not contain a chromium directory anymore. Relinking the library file libcrypto.so.1.1 with the system file can resolve the issue. It is located in:

```
matlab_root/bin/glnxa64
```

- Also the steps in [#Unable to launch the MATLABWindow application](MATLAB.md#unable-to-launch-the-matlabwindow-application) may resolve the issue.
- It can also happen due to missing gconf package. Make sure [gconf](https://aur.archlinux.org/packages/gconf/) (AUR) is installed.
- If the above does not help, execute in the command window

```
>> com.mathworks.mde.liveeditor.widget.rtc.CachedLightweightBrowserFactory.createLightweightBrowser()
```

to get a more detailed error message.

- A debugging console can be opened with

```
>> com.mathworks.mde.webbrowser.HtmlPanelDebugConsole.invoke;
```

### Using webcam/video device

Make sure the correct support package add-ons are installed (webcam or OS Generic Video Interface for example). If running matlab as a user, make sure your user has write permissions to wherever the support packages are being downloaded and installed.

Since MATLAB R2017a, Image Acqusition Toolbox is using GStreamer library version 1.0. It previously used version 0.10.

In general, USB Webcam Support Package does a better job working with UVC and built-in cameras than OS Generic Video Interface Support Package.

### MATLAB hangs for several minutes when closing Help Browser

Since upgrade of glibc from 2.24 to 2.25, MATLAB (at least R2017a) hangs when closing Help Browser. The issue is related to the particular version of jxbrowser-chromium shipped with MATLAB. This issue is still present with glibc 2.26 and MATLAB R2017b and R2018a.

To fix this issue, download the [latest jxbrowser](https://www.teamdev.com/jxbrowser) and replace the following jars from MATLAB:

```
matlab_root/java/jarext/jxbrowser-chromium/jxbrowser-chromium.jar
matlab_root/java/jarext/jxbrowser-chromium/jxbrowser-linux64.jar
```

MATLAB should automatically unpack those jars into `matlab_root/sys/jxbrowser-chromium/glnxa64/chromium` when first opening Help Browser. Remove `matlab_root/sys/jxbrowser-chromium/glnxa64/chromium` directory to make sure MATLAB uses the latest jxbrowser.

Unfortunately, this workaround does not work in R2017b anymore. Going deeper into investigation of this issue, it is related to a crash of one of jxbrowser-chromium processes. The parent process of jxbrowser-chromium then sits there and waits for response from a process that is already dead. This causes MATLAB main window to freeze. You can easily unfreeze MATLAB by manually killing all leftover jxbrowser-chromium processes.

I have come up with this simple script that uses inotify and waits for user to close Help browser in MATLAB. It triggers when user closes Help browser and sends kill signal to all leftover jxbrowser-chromium processes:

```
#!/bin/sh

if [ -z "$1" ]; then
	REL=R2017b
else
	REL=$1
fi

JXPATH="/path/to/MATLAB/$REL/sys/jxbrowser-chromium/glnxa64/chromium"
CMD="inotifywait -m -e CLOSE $JXPATH/resources.pak"

#Exit if the daemon is already active
if ! pgrep -f "$CMD" > /dev/null; then
	#Wait for user to close Help Browser, then killall leftover jxbrowser processes
	$CMD |
	while read line
	do
		killall "$JXPATH/jxbrowser-chromium"
	done
else
	exit
fi
```

I run this script as part of my MATLAB start script like that:

```
~/bin/unfreeze_matlab.sh R2017b &
```

To make sure that this background job is killed when I exit MATLAB, I use this in the beginning of MATLAB start script:

```
trap "trap - SIGTERM && kill -- -$$" SIGINT SIGTERM EXIT
```

### Some dropdown menus cannot be selected

In some interfaces - such as Simulation Data Inspector or Simulink Test Manager - nothing happens when choosing an item in dropdown menu (for example, when trying to change a number of subplots in Simulation Data Inspector). To work around this issue, hold down the Shift key while clicking the item in dropdown menu.

### Not starting - licensing error

In case MATLAB will not start from a [desktop environment](Desktop_environment.md) by the call of its [desktop file](Desktop_entries.md) one should see the output as you start it from the terminal.

For a *Licensing error* such as:

`# matlab`
```
MATLAB is selecting SOFTWARE OPENGL rendering.
License checkout failed.
License Manager Error -9
This error may occur when:
-The hostid of this computer does not match the hostid in the license file.
-A Designated Computer installation is in use by another user.
If no other user is currently running MATLAB, you may need to activate.

Troubleshoot this issue by visiting:
https://www.mathworks.com/support/lme/R2017a/9

Diagnostic Information:
Feature: MATLAB
License path: /home/<USER>/.matlab/R2017a_licenses/license_<NUM>_R2017a.lic:/home/<USER>/.matlab/R2017a_licenses/lice
nse_Darkness_<NUM>_R2017a.lic:/opt/MATLAB/R2017a/licenses/license.dat:/opt/MATLAB/R2017a/licenses/*
.lic
Licensing error: -9,57.
```

A re-activation might solve the problem.

```
/usr/local/MATLAB/R2017a/bin/activate_matlab.sh -javadir /usr/lib/jvm/java-8-openjdk/jre/
```

### MATLAB fails to run with "Unable to access services required to run MATLAB (error 5201)" on startup

If launching MATLAB from the desktop entry does nothing, and running it from a terminal results in the error:

`# matlab`
```
Unable to access services required to run MATLAB (error 5201).
```

this may be caused by a problem with the **MathWorks Service Host**. Reinstalling the service typically resolves the issue.

One solution is to use the reinstallation utility provided by MathWorks. See the following forum thread for download links and manual reinstallation instructions:

[Reinstalling the MathWorks Service Host – MATLAB Central Answers](https://es.mathworks.com/matlabcentral/answers/1815365-how-do-i-uninstall-and-reinstall-the-mathworks-service-host#answer_1064420)

On Linux, simply downloading and running the installer executable was sufficient to restore functionality.

You could face this error trying to launch the installer:

`# ./ReinstallMathWorksServiceHost`
```
/tmp/mwse_930365071/bin/glnxa64/InstallMathWorksServiceHost: error while loading shared libraries: libgtk-x11-2.0.so.0: cannot open shared object file: No such file or directory
```

This happens as the tool depends on GTK2, so install [gtk2](https://aur.archlinux.org/packages/gtk2/) (AUR) it to make it work normally.

### MATLAB crashes with "Failure loading desktop class" on startup

In case MATLAB will not start and starting it from command line gives you the following error:

`$ matlab`
```
Fatal Internal Error: Internal Error: Failure occurs during desktop startup. Details: Failure loading desktop class.
```

and you have the option [-Dswing.defaultlaf=com.sun.java.swing.plaf.gtk.GTKLookAndFeel](Java.md#gtk-lookandfeel) set in your `_JAVA_OPTIONS` environment variable, start MATLAB with

```
$ _JAVA_OPTIONS= matlab
```

If this works, add the line

```
export _JAVA_OPTIONS=
```

to your MATLAB launcher script. Optionally re-add other Java options.

### Unable to type in text fields of interfaces based on MATLABWindow

Since R2018a, it is not possible to type text in interfaces based on MATLABWindow - like Signal Editor, Add-Ons Explorer and others. MATLABWindow and MATLAB's webwindow infrastructure is based on Chromium Embedded Framework, and it looks like a known and long standing bug: <https://bitbucket.org/chromiumembedded/cef/issues/2026/multiple-major-keyboard-focus-issues-on>

One possible workaround is to switch focus from the MATLABWindow to another window and then switch back - so that you can type.

To elaborate more on this workaround (since the problem is still there in R2018b), here is what i did in my Openbox config (note that the A-Middle keybinding already exist in default config):

```
   <mousebind button="A-Middle" action="Press">
       <action name="Unfocus"/>
       <action name="Focus"/>
   </mousebind>
```

Now, whenever it is not possible to type in a text field, I press Alt+Mouse middle mouse and then I can type again.

This problem is critical during installation. After one clicks some elements in the installation window, he will not be able to type into any textbox anymore and switching between windows does not always work. To circumvent the issue, one shall only use key-press, instead of mouse click during installation. MATLAB installer has a poor support on Wayland, one may also consider using other WM instead during installation.

### Unable to launch the MATLABWindow application

In MATLAB versions R2018b until R2022b, the installer crashes as follows:

`$ ./install`
```
terminate called after throwing an instance of 'std::runtime_error'
  what():  Failed to launch web window with error: Unable to launch the MATLABWindow application. The exit code was: 127
[1]    1409378 IOT instruction (core dumped)  ./install
```

To find out why `MATLABWindow` is crashing, run it manually to get detailed information.

`$ ./bin/glnxa64/MATLABWindow`
```
bin/glnxa64/MATLABWindow: symbol lookup error: /usr/lib/libcairo.so.2: undefined symbol: FT_Get_Color_Glyph_Layer
```

`FT_Get_Color_Glyph_Layer` is a symbol of [freetype2](https://archlinux.org/packages/?name=freetype2), which indicates a library incompatibility between the MATLAB application and the Arch Linux packages. [\[6\]](https://ww2.mathworks.cn/matlabcentral/answers/364551-why-is-matlab-unable-to-run-the-matlabwindow-application-on-linux)

To fix this, put aside MATLAB's `libfreetype.so*`.

```
$ rm ./bin/glnxa64/libfreetype.so*
```

You can also use `LD_PRELOAD` environment variable to force MATLAB use Arch Linux's libfreetype without removing the lib file.

```
$ export LD_PRELOAD=/lib64/libfreetype.so
$ ./install
```

Similarly, if the error is caused by `undefined symbol: g_log_structured...`, put aside MATLAB's `libglib-2.0.so*`. If the error is caused by ``path to/libstdc++.so.6: version `CXXABI_1.3.9' not found (required by _somelibrary_)``, put aside MATLAB's `libstdc++.so.6`.

### Cannot verify university login during installation

For total headcount license users, MATLAB will pop-up a window asking the user to login with their credentials in a web browser. However, if run with `sudo`, most browsers (especially chromium) will not run. To circumvent this problem, one shall 'active the computer' through MATLAB's website using a browser by a normal user. [See this issue](https://www.mathworks.com/matlabcentral/answers/326647-verify-university-login-not-open-browser)

### Missing libcrypt.so.1

If you get this error when launching or installing MATLAB (R2020a and later), install [libxcrypt-compat](https://archlinux.org/packages/?name=libxcrypt-compat).

### Running installer as root does not launch the GUI

If you run the installer as root and the GUI does not appear (but does appear without launching as root), try temporarily allowing the root user to access the X Server by running the following commands in order (where `./install` is the command to run the installer as root):

```
$ xhost +SI:localuser:root
# ./install
$ xhost -SI:localuser:root
```

Note that the last command should be executed upon finishing the installation process, and `localuser` is a string literal. See [this support answer](https://au.mathworks.com/matlabcentral/answers/1461039-on-ubuntu-sudo-won-t-run-the-install-file#comment_1782671), and [xhost(1)](https://man.archlinux.org/man/xhost.1).

In addition, verify that the `DISPLAY` environment variable is set.

An alternative is to install MATLAB as a local user.

### GUI installer is unable to create the target folder when installing as user

Make the folder manually (as root), and take ownership. The path is typically /usr/local/MATLAB

```
# mkdir -p /path/to/MATLAB/R20XXx
# chown -R $LOGNAME: /path/to/MATLAB/R20XXx
```

### MATLAB crashes when opening Simulink

When running from terminal the error message is:

```
Inconsistency detected by ld.so: ../elf/dl-tls.c: 597: _dl_allocate_tls_init: Assertion `listp != NULL' failed!
```

See upstream bug report here: <https://www.mathworks.com/support/bugreports/details/2632298>

### MATLAB cannot open or create script files

See [#Unable to launch the MATLABWindow application](MATLAB.md#unable-to-launch-the-matlabwindow-application).

### Calls to mex fail

If calls from MATLAB or Simulink to mex (e.g. rapid accelerator) fail with the error `*.mexa64 is not a MEX file`, even though the resulting file is usable, it may help to edit in either `matlab/bin/` or `~/.matlab7rc.sh` by changing the `LDPATH_PREFIX` variable from its empty default: [\[7\]](https://github.com/alecjacobson/matlab/blob/883d417a99fcb8ead89387cee243e51a92864019/bin/.matlab7rc.sh#L170)

`matlab/bin/.matlab7rc.sh (or ~/.matlab7rc.sh)`
```
...
    case "$ARCH" in
	glnx*) #  Make sure you are modifying case glnx*
	    AUTOMOUNT_MAP=''
	    DISPLAY="$DISPLAY"
	    ARCH="$ARCH"
	    TOOLBOX="$TOOLBOX"
	    MATLABPATH="$MATLABPATH"
	    SHELL="$SHELL"
	    LDPATH_PREFIX='/usr/lib' 
...
```

### Incompatibilities with some python libraries using MKL

Some python code running inside matlab may fail with an error mentioning `Parameter * was incorrect on entry to` . This can be avoided by calling

```
py.sys.setdlopenflags(int32(bitor(int64(py.os.RTLD_NOW), int64(py.os.RTLD_DEEPBIND))));
```

or

```
py.sys.setdlopenflags(int32(bitor(int64(py.os.RTLD_LAZY), int64(py.os.RTLD_DEEPBIND))));
```

directly before any calls to `py` and after calls to `pyenv`. See [this support answer](https://www.mathworks.com/matlabcentral/answers/358233-matlab-python-interface-broken?s_tid=email_ans_new_ans_ans_h#answer_283353).

### Settings not persisting between MATLAB restarts

In some cases on recent Arch systems matlab is unable to export `.mlsettings` files, preventing toolbox and some matlab settings from being saved to disk and persisted. These cases come from matlab trying to hard link new files from `/tmp` directly to the preferences directory (usually `~/.matlab/release` where `release` is the matlab version, e.g. `R2021b`). As a workaround, run matlab with the `$TMPDIR` environment variable set to a folder on the same file system as the preferences directory. [\[8\]](https://www.mathworks.com/matlabcentral/answers/1777865-matlab-preferences-not-being-saved-across-sessions)

### "Unable to open this file in the current system configuration"

The error can be fixed by setting aside the l`ibfreetype.so.6` in `matlab_root/bin/glnxa64/`. You may run the following command:

```
cd matlab_root/bin/glnxa64/
mv libfreetype.so.6 libfreetype.so.6.old
```

### Symbols in toolstrip menus are not diplayed properly

> **This article or section needs expansion.** **Reason:** Explain which symbols are needed, so that users can choose any font providing them. (Discuss in [Talk:MATLAB](https://wiki.archlinux.org/title/Talk:MATLAB))

This issue can be fixed by [installing](Help/Reading.md#installation-of-packages) [noto-fonts](https://archlinux.org/packages/?name=noto-fonts).

### Blank screen on Xwayland

As suggested in [Wayland#Java](Wayland.md#java), this issue can be fixed by adding in the Matlab launcher script:

```
export _JAVA_AWT_WM_NONREPARENTING=1
```

### Desktop Error with text not rendering

Launching MATLAB you get an error dialog with a message of "desktop error" and the text does not render. The error log looks like this:

`ERROR`
```
Crash report:
Ajava.lang.ExceptionInInitializerError
at com.mathworks.mde.cmdwin.CmdWin.<init>(CmdWin.java:111)
at com.mathworks.mde.cmdwin.CmdWin.<clinit>(CmdWin.java:107)
at java.lang.Class.forName0(Native Method)
at java.lang.Class.forName(Class.java:264)
at com.mathworks.jmi.ClassLoaderManager.loadClass(ClassLoaderManager.java:442)
at com.mathworks.jmi.ClassLoaderManager.findClass(ClassLoaderManager.java:422)
at com.mathworks.jmi.Matlab$2.findClass(Matlab.java:517)
at com.mathworks.util.ClassLoaderBridge.findClass(ClassLoaderBridge.java:23)
at com.mathworks.widgets.desk.DTClient.createComponent(DTClient.java:275)
at com.mathworks.widgets.desk.Desktop.createClientComponent(Desktop.java:6468)
at com.mathworks.mde.desk.MLDesktop.createClientComponent(MLDesktop.java:1040)
at com.mathworks.widgets.desk.Desktop.createClientComponentWrapper(Desktop.java:6482)
at com.mathworks.widgets.desk.Desktop.setClientShowing(Desktop.java:7181)
at com.mathworks.widgets.desk.Desktop.setClientShowing(Desktop.java:7168)
at com.mathworks.widgets.desk.DTNestingContainer$ViewState.restore(DTNestingContainer.java:2910)
at com.mathworks.widgets.desk.DTNestingContainer$SplitState.restore(DTNestingContainer.java:2536)
at com.mathworks.widgets.desk.DTNestingContainer$SplitState.restore(DTNestingContainer.java:2537)
at com.mathworks.widgets.desk.DTNestingContainer$RootState.restore(DTNestingContainer.java:2422)
at com.mathworks.widgets.desk.DTNestingContainer$RootState.restore(DTNestingContainer.java:2417)
at com.mathworks.widgets.desk.DTNestingContainer.restoreState(DTNestingContainer.java:2291)
at com.mathworks.widgets.desk.DTMultipleClientFrame.restoreState(DTMultipleClientFrame.java:2791)
at com.mathworks.widgets.desk.Desktop.restoreLayout(Desktop.java:5947)
at com.mathworks.mde.desk.MLDesktop.restoreLayout(MLDesktop.java:1652)
at com.mathworks.widgets.desk.Desktop.restoreLayout(Desktop.java:5706)
at com.mathworks.mde.desk.MLDesktop.setDefaultDesktop(MLDesktop.java:1539)
at com.mathworks.widgets.desk.Desktop.initMainFrame(Desktop.java:296)
at com.mathworks.mde.desk.MLDesktop.initMainFrameFromThread(MLDesktop.java:844)
at com.mathworks.mde.desk.MLDesktop.access$600(MLDesktop.java:224)
at com.mathworks.mde.desk.MLDesktop$Initializer.run(MLDesktop.java:1215)
at java.awt.event.InvocationEvent.dispatch(InvocationEvent.java:311)
at java.awt.EventQueue.dispatchEventImpl(EventQueue.java:758)
at java.awt.EventQueue.access$500(EventQueue.java:97)
at java.awt.EventQueue$3.run(EventQueue.java:709)
at java.awt.EventQueue$3.run(EventQueue.java:703)
at java.security.AccessController.doPrivileged(Native Method)
at java.security.ProtectionDomain$JavaSecurityAccessImpl.doIntersectionPrivilege(ProtectionDomain.java:74)
at java.awt.EventQueue.dispatchEvent(EventQueue.java:728)
at java.awt.EventDispatchThread.pumpOneEventForFilters(EventDispatchThread.java:205)
at java.awt.EventDispatchThread.pumpEventsForFilter(EventDispatchThread.java:116)
at java.awt.EventDispatchThread.pumpEventsForHierarchy(EventDispatchThread.java:105)
at java.awt.EventDispatchThread.pumpEvents(EventDispatchThread.java:101)
at java.awt.EventDispatchThread.pumpEvents(EventDispatchThread.java:93)
at java.awt.EventDispatchThread.run(EventDispatchThread.java:82)
Caused by: java.lang.ArithmeticException: / by zero
at com.mathworks.mde.cmdwin.XCmdWndView.getPotentialColumns(XCmdWndView.java:1072)
at com.mathworks.mde.cmdwin.XCmdWndView.setCWFont(XCmdWndView.java:1651)
at com.mathworks.mde.cmdwin.XCmdWndView.initPrefs(XCmdWndView.java:907)
at com.mathworks.mde.cmdwin.XCmdWndView.<init>(XCmdWndView.java:401)
at com.mathworks.mde.cmdwin.XCmdWndView.<clinit>(XCmdWndView.java:329)
... 43 more
```

The error is related to missing fonts and can be fixed installing from the AUR the package ttf-ms-fonts

### Simulink on KDE Dark Theme has inappriopriate color scheme

When running Simulink module, the workspace window may render some dark border causing text and icons in corners not visible at all in some scenarios. According to [the potential solution](https://www.mathworks.com/matlabcentral/answers/1811255-r2022b-simulink-is-unusable-on-dark-themed-kde) it can be fixed by setting `XDG_CURRENT_DESKTOP` and `GTK_THEME` environment variables with

```
export XDG_CURRENT_DESKTOP=GNOME
export GTK_THEME=Adwaita:light
```

### canberra message in terminal

Starting matlab from a terminal, one may receive a line like the following

```
Gtk-Message: 20:01:53.344: Failed to load module "canberra-gtk-module"
```

According to [\[9\]](https://de.mathworks.com/help/matlab/matlab_env/remove-canberra-gtk-module-and-pk-gtk-module-messages.html) this can be fixed by setting the environment variable `GTK_PATH`. The packages [gtk2](https://aur.archlinux.org/packages/gtk2/) (AUR) and [libcanberra](https://archlinux.org/packages/?name=libcanberra) need to be installed of course.

```
env GTK_PATH=/usr/lib/gtk-2.0
```

### executable stack error with MATLAB versions at or before R2024b

The recent release of [glibc 2.41](https://archlinux.org/news/glibc-241-corrupting-discord-installation/) also causes issues with MATLAB. MATLAB will throw an error similiar to the following:

`$ bin/matlab`
```
Command `service` threw an exception
Error loading /home/user/.MathWorks/ServiceHost/-mw_shared_installs/$version/bin/glnxa64/mathworksservicehost/rcf/matlabconnector/serviceprocess/rcf/service/libmwmshrcfservice.so. libmwfoundation_crash_handling.so: cannot enable executable stack as shared object requires: Invalid argument: Success: Success
```

Stricter security settings now require that executable stack permissions are disabled for the `libmwfoundation_crash_handling.so` shared object file. This can be done with [execstack](https://aur.archlinux.org/packages/execstack/) (AUR).

```
$ execstack -c ~/.MathWorks/ServiceHost/-mw_shared_installs/$version/bin/glnxa64/libmwfoundation_crash_handling.so
```

### Segmentation fault after MATLAB window appears, or silent segmentation fault when attempting to start installer

If the disk installer fails silently, run `./bin/glnxa64/MATLABWindow` to show some more information about the crash. If the window starts and shows normally, then it may be a library version mismatch. Use a debugger to trap on fault and show the stack trace. If you do manage to run the executable itself, you'll see a stack trace similar to this:

```
Stack Trace (from fault):
[  0] 0x00007ff640a41c68 /usr/local/MATLAB/R2025a/bin/glnxa64/matlab_startup_plugins/lmgrimpl/libmwlmgrimpl.so+02366568 lc_new_job+00000216
[  1] 0x00007ff64095ccaf /usr/local/MATLAB/R2025a/bin/glnxa64/matlab_startup_plugins/lmgrimpl/libmwlmgrimpl.so+01428655
[  2] 0x00007ff64095d735 /usr/local/MATLAB/R2025a/bin/glnxa64/matlab_startup_plugins/lmgrimpl/libmwlmgrimpl.so+01431349
[  3] 0x00007ff6409c7274 /usr/local/MATLAB/R2025a/bin/glnxa64/matlab_startup_plugins/lmgrimpl/libmwlmgrimpl.so+01864308
[  4] 0x00007ff64095fb56 /usr/local/MATLAB/R2025a/bin/glnxa64/matlab_startup_plugins/lmgrimpl/libmwlmgrimpl.so+01440598
[  5] 0x00007ff64095e57d /usr/local/MATLAB/R2025a/bin/glnxa64/matlab_startup_plugins/lmgrimpl/libmwlmgrimpl.so+01435005
[  6] 0x00007ff64098ef40 /usr/local/MATLAB/R2025a/bin/glnxa64/matlab_startup_plugins/lmgrimpl/libmwlmgrimpl.so+01634112
[  7] 0x00007ff640c41437 /usr/local/MATLAB/R2025a/bin/glnxa64/authz/licensing/product/matlab_impl/mwlicensingproductmatlab.so+00160823
[  8] 0x00007ff743d3a656 /usr/local/MATLAB/R2025a/bin/glnxa64/factory_settings/compute/project/settings/../../../../../../bin/glnxa64/libmwservices.so+03384918 _ZN15MatlabLicensing11getInstanceEPKN4lmgr6config17LmStartPropertiesE+00002454
[  9] 0x00007ff741f52741   /usr/local/MATLAB/R2025a/bin/glnxa64/libmwmcr.so+00841537
[ 10] 0x00007ff741f64d3d   /usr/local/MATLAB/R2025a/bin/glnxa64/libmwmcr.so+00916797
[ 11] 0x00007ff741f411da   /usr/local/MATLAB/R2025a/bin/glnxa64/libmwmcr.so+00770522
[ 12] 0x00007ff741f4169d   /usr/local/MATLAB/R2025a/bin/glnxa64/libmwmcr.so+00771741
[ 13] 0x00007ff7506cbb17 /usr/local/MATLAB/R2025a/bin/glnxa64/libmwboost_thread.so.1.81.0+00043799
[ 14] 0x00007ff7512a598b                                 /usr/lib/libc.so.6+00616843
[ 15] 0x00007ff751329a0c                                 /usr/lib/libc.so.6+01157644
```

This can be fixed by installing an older version of gnutls into the library search location [\[10\]](https://bbs.archlinux.org/viewtopic.php?pid=2254979#p2254979). For R2025a install gnutls 3.8.8-1 and copy the libraries to the directory where the MATLAB binary searches for libraries:

```
$ export MATLABPATH=/usr/local/MATLAB/R2025a/bin/glnxa64
$ export GNUTLSPATH=/tmp/gnutls-3.8.8-1-x86_64.pkg

# Download gnutls
$ mkdir -vp "${GNUTLSPATH}"
$ wget -cP /tmp/ https://archive.archlinux.org/packages/g/gnutls/gnutls-3.8.8-1-x86_64.pkg.tar.zst
$ tar -xvaf /tmp/gnutls-3.8.8-1-x86_64.pkg.tar.zst -C "${GNUTLSPATH}"

# Copy over to installation
$ mkdir -vp "${MATLABPATH}"/gnutls
$ cp -va "${GNUTLSPATH}"/usr/lib/* "${MATLABPATH}"/gnutls/

# -f to overwrite files
$ ln -svfb "${MATLABPATH}"/gnutls/* "${MATLABPATH}"/
```

If you have nettle 4 installed, you may encounter a shared library error because the `libhogweed.so.6` file does not exist. For R2025b, install nettle 3.10.2-1 in the same manner as described in this section: <https://archive.archlinux.org/packages/n/nettle/nettle-3.10.2-1-x86_64.pkg.tar.zst>

### Error: The following products are not supported on the specified platforms

This error might happen when installing some MATLAB components via [MPM](MATLAB.md#installing-with-matlab-package-manager-mpm). In this case, simply omit the reportedly incompatible products from your list and re-run the installation command.

### System web browser does not launch

On Linux, MATLAB uses [Firefox](Firefox.md) as its default system web browser, regardless of the browser configured as the default in the desktop environment [\[11\]](https://www.mathworks.com/help/matlab/matlab_env/web-browsers-and-matlab.html). This can cause commands such as `doc` and `web` to fail to launch the browser (e.g. if you don't have Firefox installed).

To use the system's default browser instead, navigate to Home → Settings → MATLAB → Web → System Web browser and change the Command field from `firefox` to either [xdg-open](Xdg-utils.md#xdg-open) or whatever browser you use.

### Installer or MATLAB crashes immediately with segmentation fault on Intel CPUs (R2026+)

Starting from R2026a, the MATLAB installer and MATLAB itself may crash immediately with a segmentation fault on Arch Linux. The cause is a bug in the bundled FLEXlm licensing library (`libmwinstall_activationwsclientimpl.so`): it runs the `CPUID` instruction to fingerprint the CPU and then erroneously uses the raw register values of the vendor string `"GenuineIntel"` as 64-bit memory pointers, accessing unmapped addresses such as `0x6c65746e` ("ntel").

The fix is an `LD_PRELOAD` shim that maps zero pages at those addresses and installs a `SIGSEGV` handler for downstream null-pointer faults. Pre-compiled binary and source are available at [GitHub](https://github.com/stefanoconiglio/MatlabR2026a-fix).

Build from source (requires [gcc](https://archlinux.org/packages/?name=gcc), no other dependencies):

```
$ gcc -shared -fPIC -o matlab_fix.so matlab_fix.c -nostartfiles
```

Apply to the installer:

```
$ LD_PRELOAD=/path/to/matlab_fix.so ./install
```

Apply to MATLAB itself:

```
$ LD_PRELOAD=/path/to/matlab_fix.so /opt/MATLAB/R2026a/bin/matlab
```

To avoid specifying `LD_PRELOAD` every time, place the library in a directory within the `PATH` [environment variable](Environment_variables.md) and create a wrapper script:

```
# cp -v matlab_fix.so /usr/local/lib/
# ldconfig
```

Then in `/usr/local/bin/matlab`:

```
#!/bin/env sh
exec env LD_PRELOAD=matlab_fix.so /opt/MATLAB/R2026a/bin/matlab "$@"
```

> **Note:** This affects Intel CPUs only. AMD CPUs use the vendor string `"AuthenticAMD"` whose register values map to different addresses; the fix would need recompiling with adjusted mmap targets.

## MATLAB in a systemd-nspawn

MATLAB can be run within a systemd-nspawn container to maintain a static system and avoid the library issues that often plague matlab installs after significant updates to libraries in Arch. Refer to [Systemd-nspawn](Systemd-nspawn.md) for detailed information on setting up such containers.

The following instruction is to get a MATLAB R2021b installation running in a minimal Debian 11 environment. It assumes MATLAB is already installed as normal in "/usr/local/MATLAB/R2021b".

Use [Xhost](Xhost.md) to allow the nspawn environment to use the existing X server instance, see also [Systemd-nspawn#Use an X environment](Systemd-nspawn.md#use-an-x-environment).

Create a minimal Debian environment in a directory ("deb11" here) with:

```
$ debootstrap --include=<some,dependencies> --components=main,contrib bullseye deb11
```

Some dependencies might be:

- systemd-container
- matlab-support\`: in the environment for some convenient integration.
- \`mesa-utils\`: support graphics acceleration; please add other drivers if necessary
- \`usbutils\` support usb interfaces for I/O with MATLAB.
- Install the following packages to have the required libraries in the nspawn environment for MATLAB: <https://github.com/mathworks-ref-arch/container-images/raw/refs/heads/main/matlab-deps/r2021b/ubuntu24.04/base-dependencies.txt>

Set a password for the root user and create regular user:

```
# systemd-nspawn -D deb11
passwd
useradd -m username
logout
```

and then boot the environment with:

```
# systemd-nspawn --bind-ro=/dev/dri --bind-ro=/tmp/.X11-unix --bind=/dev/shm --bind=my/matlab/folder:/usr/local/MATLAB --setenv=DISPLAY=:N --bind=$XDG_RUNTIME_DIR/$WAYLAND_DISPLAY:/tmp/wayland.sock -b -D deb11
```

Where `N` is your display server.

MATLAB can be launched from within the environment normally by using the binary at `/usr/local/MATLAB/bin/matlab`.

Another way is to add something like:

```
-u username -a /usr/local/MATLAB/bin/matlab -nosoftwareopengl -useStartupFolderPref
```

to the systemd-nspawn command above.
