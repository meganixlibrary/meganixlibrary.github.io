---
title: "R"
source: "arch-wiki"
url: "https://wiki.archlinux.org/title/R"
license: "GFDL-1.3-or-later"
categories: ["Science", "Programming languages"]
revision: 889255
updated: "2026-11-01"
---

# R

**Related articles**

- [List of programming languages](List_of_programming_languages.md)
- [R package guidelines](https://wiki.archlinux.org/title/R_package_guidelines)

From "[What is R?](https://cran.r-project.org/doc/FAQ/R-FAQ.html#What-is-R_003f)" in the R FAQ:

R is a system for statistical computation and graphics. It consists of a language plus a run-time environment with graphics, a debugger, access to certain system functions, and the ability to run programs stored in script files.

## Installation

[Install](Help/Reading.md#installation-of-packages) the [r](https://archlinux.org/packages/?name=r) package. The installation of external packages within the R environment may require [gcc-fortran](https://archlinux.org/packages/?name=gcc-fortran).

## Usage

To start an R session, open your terminal and type this command:

```
$ R
```

> **Note:**
> - Make sure to use a capital "R" for the command. Note that some shells use the lowercase `r` command to repeat the last entered command. Once in your R session, the prompt will change to `>`
> - **site** refers to **system-wide** in R Documentation

Run `?Startup` to read the documentation about system file configuration, `help()` for the on-line help, `help.start()` for the HTML browser interface to help, `demo()` for some demos and `q()` to close the session and quit.

When closing the session, you will be prompted as follows:

```
Save workspace image? [y/n/c]:
```

The *workspace* is your current working environment and include any user-defined objects, functions. The saved image is stored in `.RData` format and will be automatically reloaded the next time `R` is started. You can manually save the workspace at any time in the session with the `save.image(image.RData)` command, save as many images as you want (eg: *image1.RData*, *image2.RData*). You can load image with the `load.image(image.RData)` command at any time of your session.

> **Tip:**
> - The `--quiet` option can be used to start R without a verbose startup message. Add `alias R="R --quiet"` to a [startup file](Autostarting.md) to use this behaviour by default.
> - Running R from the command line will set R's working directory to the current directory. Opening the R GUI will set R's working directory to $HOME, unless explicitly defined in your configuration files (`.Renviron` or `.Rprofile`).

## Configuration

Whenever R starts, its configuration is controlled by several files. Please refer to [Initialization at Start of an R Session](https://stat.ethz.ch/R-manual/R-devel/library/base/html/Startup.html) to get a detailed understanding of startup process.

### Environment

R first loads **site** and **user** [environment variable](Environment_variables.md) files. The name of the site file is controlled by the environment variable `R_ENVIRON` if it exists, and defaults to `/etc/R/Renviron.site`. The name of the user file is specified by `R_ENVIRON_USER`. If that is unset, it defaults to `.Renviron` in the current working directory if it exists, or `~/.Renviron` otherwise.

The most important variables can be found on [Environment Variables R Documentation](https://stat.ethz.ch/R-manual/R-devel/library/base/html/EnvVar.html).

You may disable loading environment files with `--no-environ`

Lines in the `Renviron` file should be either comment lines starting with `#` or lines of the form `name=value`. Here is a very basic `.Renviron`:

`.Renviron`
```
R_HOME_USER = /path/to/your/r/directory
R_PROFILE_USER = ${HOME}/.config/r/.Rprofile
R_LIBS_USER = /path/to/your/r/library
R_HISTFILE = /path/to/your/filename.Rhistory
MYSQL_HOME = /var/lib/mysql
```

Alternatively, environment variables may be set from within your R session via the `Sys.setenv()` function. For instance, to set the time zone (`TZ`) environment variable to `"Europe/London"`:

```
> Sys.setenv(TZ="Europe/London")
```

> **Tip:** Typically, R will throw 'out of memory' errors once it has exhausted your system's physical memory. Set the "maximal vector heap size" (`R_MAX_VSIZE`) environment variable in your `.Renviron` file to enable R to use more of your system's total (physical + virtual) available memory. The value set may either be a numerical value providing the number of bytes, e.g. `16000000000`, or a numerical value suffixed by ISO units, e.g. `16GB`.

### Profile

R then loads a `.Rprofile` file, which contains R code that is executed. These files are read in the following order of preference (only one file is loaded):

1. A file specified by the environment variable `R_PROFILE_USER`.
2. A `.Rprofile` file in the current working directory.
3. `$HOME/.Rprofile`.

A `.Rprofile` file can contain arbitrary R code, though best practice suggests that one should not load packages at startup, or execute any code that would hinder package upgrades and reproducibility.

`~/.Rprofile`
```
# The .First function is called after everything else in .Rprofile is executed
.First <- function() {
  # Print a welcome message
  message("Welcome back ", Sys.getenv("USER"),"!\n","Working directory is: ", getwd())
}

# Set default browser
options(browser = "firefox")
# Number of digits to print. Default is 7, max is 15
options(digits = 12)
# Penalty applied to inhibit the use of scientific notation
options(scipen = 2)
# Do not show stars indicating statistical significance in model outputs
options(show.signif.stars = FALSE)
local({
    # Detect the number of cores available for use in parallelisation
    n <- max(parallel::detectCores() - 2L, 1L)
    # Compile the different sources of a single package in parallel
    Sys.setenv(MAKEFLAGS = paste0("-j",n))
    # Install different packages passed to a single install.packages() call in parallel
    options(Ncpus = n)
    # Parallel apply-type functions via 'parallel' package
    options(mc.cores =  n)
})
# Post-mortem debugging facilities
error <- quote(dump.frames("${R_HOME_USER}/testdump", TRUE))
```

You can add more [global options](https://stat.ethz.ch/R-manual/R-devel/library/base/html/options.html) to customize your R environment. See this [post](https://stackoverflow.com/questions/1189759/expert-r-users-whats-in-your-rprofile) for more examples of user configurations.

### Locale

Aspects of the [Locale](Locale.md) are accessed by the functions `Sys.getlocale` and `Sys.localeconv` within the R session. Locales will be the one defined in your system.

## Managing R packages

There are many add-on R packages which can be browsed on [CRAN package repository](https://cran.r-project.org/web/packages).

### With pacman

There are some packages available on the [AUR](https://wiki.archlinux.org/title/Arch_User_Repository) with the prefix *r-*.

> **Note:** Some R packages link to files provided by system packages. These packages will need to be reinstalled when these files are updated.

You can mix and match installing R packages with *pacman* and through R (see below), but if you do so, you should let *pacman* manage system packages (those that reside at `/usr/lib/R/library`) and let R manage user-installed packages elsewhere (e.g. `~/R/library`).

The [desolve](https://wiki.archlinux.org/title/Unofficial_user_repositories#desolve) (deprecated, use BioArchLinux) repository also provides a set of pre-built R packages. For requests, please see the [repository's Git repository](https://github.com/dvdesolve/ArchRPkgs#reporting-bugs-problems-requests).

[BioArchLinux](https://wiki.archlinux.org/title/Unofficial_user_repositories#bioarchlinux) setup at: <https://wiki.bioarchlinux.org/index.php?title=Usage>, integrate install.package and BioArchLinux with pacman using bspm with suppressMessages(bspm::enable()). Set it by default adding the line to ~/.Rprofile or /etc/R/Rprofile.site for systemwide. example: install.packages("tidyverse") will pull r-tidyverse from pacman

### With R

Packages can be installed from within R using the `install.packages(c("pkgname"))` command.

By default, packages will be installed in the directory corresponding to the first element returned by `.libPaths()`, which in turn defaults to the value of the environment variable `R_LIBS_USER`.

You can change the directory in which packages will be installed with the \`lib\` argument of `install.packages`.

While this approach maximizes the number of available packages (i.e. you can get everything from CRAN and other repositories), a potential downside is long compilation time for some packages. This can be ameliorated by using a source with prebuilt packages.

You should use a local library and let *pacman* manage files that reside under `/usr/lib/R/library`.

> **Note:** You can disable graphical pop-ups like this by running:
> ```
> > options(menu.graphics=FALSE)
> ```
>
> To make this change permanent, add the above command to your Rprofile.

Within your R session, run this command to check that your user library exists and is set correctly:

`> Sys.getenv("R_LIBS_USER")`
```
[1] "/path/to/directory/R/packages"
```

Alternatively, you may install from the command line like so:

```
$ R CMD INSTALL -l $R_LIBS_USER pkg1 pkg2 ...
```

### With Guix and `guix.install`

While compiled binaries of some R packages are available through Arch repositories and the AUR, there are many which are not packaged. This can mean long compilation times (which need to be repeated when R is updated).

One way to get access to prebuilt R packages is by using the [Guix](Guix.md) package manager which provides a way to get fully reproducible builds of packages through "substitutes". See the Guix page and manual for how to set up Guix.

After you have a working installation of Guix, you can install R packages that will be used.

To emulate the `install.packages(...)` workflow with Guix one can use the `guix.install` function from the [guix.install](https://search.r-project.org/CRAN/refmans/guix.install/html/guix.install.html) package.

#### Upgrading R packages

##### Within an R session

```
> update.packages(ask=FALSE)
```

Or when you also need to rebuild packages which were built for an older version:

```
> update.packages(ask=FALSE, checkBuilt=TRUE)
```

Or when you also need to select a specific mirror (<https://cran.r-project.org/mirrors.html>) to download the packages from (changing the URL as needed):

```
> update.packages(ask=FALSE, checkBuilt=TRUE, repos="https://cran.ma.imperial.ac.uk/")
```

> **Tip:** Upgrading packages from your R session can quickly be a pain if you have too many loaded packages at start up. For packages to be upgraded, they cannot be loaded, so do not load packages from your Rprofile.

##### Within a shell

You can use `Rscript`, which comes with *r* to update packages from a shell:

```
$ Rscript -e "update.packages()"
```

### Makevars

The Makevars file can be used to set the default make options when installing packages. An example optimized Makevars file is as follow:

`~/.R/Makevars`
```
CFLAGS=-O3 -Wall -pedantic -march=native -mtune=native -pipe
CXXFLAGS=-O3 -Wall -pedantic -march=native -mtune=native -pipe
```

## Alternative shells

As an alternative to the default R program, the following shell is also available:

- **radian** — An alternative console for the R program with multiline editing and rich syntax highlight.
  <https://github.com/randy3k/radian> || [radian](https://aur.archlinux.org/packages/radian/) (AUR)

## Adding a graphical frontend to R

R does not include a point-and-click graphical user interface for statistics or data manipulation. However, third-party user interfaces for R are available, such as R Commander and Rattle.

### R Commander frontend

[R Commander](https://github.com/RCmdr-Project/rcmdr)([CRAN repo](https://cran.r-project.org/web/packages/Rcmdr/index.html)) is a popular user interface to R. There is no Arch Linux package available to install R Commander, but it is an R package so it can be installed easily from within R. R Commander requires [tk](https://archlinux.org/packages/?name=tk) and [gcc-fortran](https://archlinux.org/packages/?name=gcc-fortran) to be [installed](Help/Reading.md#installation-of-packages).

To install R Commander, run `R` from the command line. Then type:

```
> install.packages("Rcmdr", dependencies=TRUE)
```

This can take some time.

You can then start R Commander from within R using the library command:

```
> library("Rcmdr")
```

### Rattle frontend

[Rattle](https://rattle.togaware.com/) is a popular user interface to R with focus on data mining. There is no Arch Linux package available but it can be installed easily from within R.

To install Rattle, run `R` from the command line. Then type:

```
> install.packages("rattle", dependencies=TRUE)
```

This can take some time.

You can then start Rattle from within R using the library command:

```
> library("rattle")
> rattle()
```

### JASP

[jasp-desktop](https://github.com/jasp-stats/jasp-desktop) provides a menu-driven interface for common statistical analysis using R as the backend. A [Flatpak](Flatpak.md) [package is also available](https://flathub.org/apps/details/org.jaspstats.JASP).

### jamovi

[jamovi](https://www.jamovi.org/) provides a menu-driven interface for common statistical analysis using R as the back-end. A [Flatpak](Flatpak.md) [is available](https://flathub.org/apps/details/org.jamovi.jamovi).

## Editors, IDEs, and notebooks with R support

### RKWard IDE

[RKWard](https://rkward.kde.org/) is an IDE developed by KDE, which allows for data import and browsing as well as running common statistical tests and plots. You can install [rkward](https://archlinux.org/packages/?name=rkward) from the official Arch repositories.

### RStudio IDE

[RStudio](https://posit.co/products/open-source/rstudio/) is an open-source R IDE. It includes many modern conveniences such as parentheses matching, tab-completion, tool-tip help popups, and a spreadsheet-like data viewer.

Install [rstudio-desktop-bin](https://aur.archlinux.org/packages/rstudio-desktop-bin/) (AUR).

The R library path is often configured with the `R_LIBS` environment variable. RStudio ignores this, so the user must set `R_LIBS_USER` in `~/.Renviron`, as documented above.

RStudio uses a four-pane layout by default. However, if only the taskbar and toolbar located at the vertical top of an otherwise blank screen are visible, create with elevated privileges the following file and populate it with contents as shown below:

`/usr/lib/qt/libexec/qt.conf`
```
[Paths]
Prefix = /usr/lib/qt
Data = /usr/share/qt
Translations = /usr/share/qt/translations
```

Restart RStudio and observe the expected split-screen layout with four panes. See [RStudio does not show any pane](https://stackoverflow.com/questions/59551713/rstudio-does-not-show-any-pane/59624249#59624249) on Stack Overflow and <https://github.com/rstudio/rstudio/issues/5961> for more information.

If, at startup, RStudio throws at you the following error:

```
/usr/lib/rstudio/resources/app/bin/rsession: error while loading shared libraries: libssl.so.1.1: cannot open shared object file: No such file or directory
```

you need to install the [openssl-1.1](https://aur.archlinux.org/packages/openssl-1.1/) (AUR) package.

### RStudio server

[RStudio Server](https://posit.co/products/open-source/rstudio-server/) enables you to provide a browser based interface to a version of R running on a remote Linux server.

Install [rstudio-server-git](https://aur.archlinux.org/packages/rstudio-server-git/) (AUR). The two main configuration files are `/etc/rstudio/rserver.conf` and `/etc/rstudio/rsession.conf`. They are not created during the install, so you will need to *create* and *edit* them.

To start the server, please [enable and start](Systemd.md#using-units) the `rstudio-server.service` unit file provided with the package.

### Emacs Speaks Statistics

[Emacs](Emacs.md) users can interact with R via the [emacs-ess](https://aur.archlinux.org/packages/emacs-ess/) (AUR) package.

### Nvim-R and R.nvim

The [vim-r](https://aur.archlinux.org/packages/vim-r/) (AUR) package helps [vim](https://archlinux.org/packages/?name=vim) users to code in R, by including editing and rendering of R markdown (*.Rmd*) files, execution of R code in a separate pane, inspection of variables, and integrated help panes.

[neovim](https://archlinux.org/packages/?name=neovim) users should use [R.nvim](https://github.com/R-nvim/R.nvim) instead.

### Cantor

[cantor](https://archlinux.org/packages/?name=cantor) is a notebook application developed by KDE that includes support for R.

### Visual Studio Code

The Visual Studio Code ([code](https://archlinux.org/packages/?name=code)) editor has [plugin support for R](https://marketplace.visualstudio.com/items?itemName=Ikuyadeu.r).

### Positron

[Positron](https://positron.posit.co/) is a Data Science IDE built by Posit PBC (formerly known as RStudio, the company behind the respectively named IDE) based on Visual Studio Code. It is configured out of the box with options and plugins suited for a Data Science workflow, and maintains compatibility with VS Code plugins.

Install [positron-ide-devel-bin](https://aur.archlinux.org/packages/positron-ide-devel-bin/) (AUR).

### Jupyter notebook

[Jupyter](Jupyter.md) is a browser based notebook with support for many programming languages. R support can be added by installing the [IRkernel](https://github.com/IRkernel/IRkernel).

### Architect

[Architect](https://www.getarchitect.io/) is an integrated development environment (IDE) that focuses specifically on the needs of the data scientist. Install [architect](https://aur.archlinux.org/packages/architect/) (AUR).

### Radiant

[Radiant](https://radiant-rstats.github.io/docs/install.html) is a platform-independent browser-based interface for business analytics in R, based on the Shiny package.

Install [r-radiant.data](https://aur.archlinux.org/packages/r-radiant.data/) (AUR).

## Tips and tricks

### Optimized packages

The numerical libraries that come with the *r* package ([lapack](https://archlinux.org/packages/?name=lapack) and consequently [blas](https://archlinux.org/packages/?name=blas)) do not have multithreading capabilities. Replacing the reference [blas](https://archlinux.org/packages/?name=blas) package with an optimized BLAS can produce dramatic speed increases for many common computations in R. See these threads for an overview of the potential speed increases:

- <https://github.com/tmolteno/necpp/issues/18>
- <http://blog.nguyenvq.com/blog/2014/11/10/optimized-r-and-python-standard-blas-vs-atlas-vs-openblas-vs-mkl/>
- <https://freddie.witherden.org/pages/blas-gemm-bench/>
- <https://nghiaho.com/?p=1726>

To find out which numerical libraries R is using, call `sessionInfo()` or `extSoftVersion()` within an R session.

#### OpenBLAS

[blas-openblas](https://archlinux.org/packages/?name=blas-openblas) can replace the reference [blas](https://archlinux.org/packages/?name=blas).

If you are using the regular *r* package from the [extra](https://wiki.archlinux.org/title/Official_repositories#extra) repository, no further configuration is needed; R is configured to use the system BLAS and will use OpenBLAS once it is installed. You can verify this with `sessionInfo()`.

```
> sessionInfo()
...
Matrix products: default
BLAS/LAPACK: /usr/lib/libopenblas.so.0.3;  LAPACK version 3.12.0
...
```

If that does not work, use the [ropenblas](https://prdm0.github.io/ropenblas/) package to compile, install and use the latest version of openblas:

```
install.packages("ropenblas")
ropenblas::ropenblas()
```

#### Intel MKL

If your processors are Intel, you can use the [Intel Math Kernel Library](https://software.intel.com/en-us/intel-mkl). The MKL, beyond the capabilities of multithreading, also has specific optimizations for Intel processors.

> **Warning:** Usage of Intel MKL can [potentially interfere with the standard R functionality for parallel processing](https://blog.revolutionanalytics.com/2015/10/edge-cases-in-using-the-intel-mkl-and-parallel-programming.html).

> **Warning:** Previous versions of Intel MKL were bugged and [could lead to numerical instability and wrong results](https://stackoverflow.com/questions/56305452/increasing-the-number-of-observations-have-r-throw-random-coefficients-numeric).

Please first install the [intel-oneapi-mkl](https://archlinux.org/packages/?name=intel-oneapi-mkl), then the [r-mkl](https://aur.archlinux.org/packages/r-mkl/) (AUR) package.

> **Note:**
> - If you install the *r-mkl* package with **R** already installed, you will be prompted to remove **R**. Once *r-mkl* is installed, please run on **R** console the following command:
>   ```
>   > update.packages(checkBuilt=TRUE)
>   ```
> - Here are elapsed time in seconds from computing 15 tests with default GCC build and icc/MKL build: *274.93 sec* for GCC build, *21.01 sec* for icc/MKL build. See [this post](https://stat.ethz.ch/pipermail/r-help/2014-September/421574.html) for more information.

#### Intel Advisor

[Intel Advisor](https://software.intel.com/content/www/us/en/develop/tools/advisor.html) delivers top application performance with C, C++ and Fortran compilers, libraries and analysis tools.

Install the [intel-advisor-standalone](https://aur.archlinux.org/packages/intel-advisor-standalone/) (AUR) package.

#### AMD AOCL

[AMD Optimizing CPU Libraries](https://www.amd.com/en/developer/aocl.html) are a set of numerical libraries optimized for AMD processors, and is essentially AMD's counterpart to Intel's Math Kernel Library.

Install the [blas-aocl-aocc](https://aur.archlinux.org/packages/blas-aocl-aocc/) (AUR) or [blas-aocl-gcc](https://aur.archlinux.org/packages/blas-aocl-gcc/) (AUR) package (requires downloading AOCL tarballs from [upstream](https://www.amd.com/en/developer/aocl.html)), and enable the libraries systemwide using either [env-modules](https://aur.archlinux.org/packages/env-modules/) (AUR) \[[broken link](https://wiki.archlinux.org/title/Help:Procedures#Fix_broken_package_links): package not found\], or manually.

### Set CRAN mirror across R sessions

Instead of having R ask which CRAN mirror to use every time you install or update a package, you can set the mirror in the `.Rprofile` file. <https://cloud.r-project.org/> should be a good default for everywhere as it redirects to your closest CRAN mirror:

`~/.Rprofile`
```
## Set CRAN Mirror:
local({
  r <- getOption("repos")
  r["CRAN"] <- "https://cloud.r-project.org/"
  options(repos = r)
})
```

### Inhibit "Save workspace image?" prompt

Upon executing `q()` in R to exit, you will typically be greeted by the following prompt:

`> q()`
```
Save workspace image? [y/n/c]:
```

On face value, this may seem convenient, but using workspace images will render your code less portable. The "Save workspace image?" prompt may be disabled by creating a hidden environment (`.env`), adding a new version of the `q()` function to it in which the default value for the `save` argument has been altered to `"no"`, then attaching the hidden environment. This will mask the `q()` function of R's *base* package, effectively switching off the prompt. To make this change permanent, add the following code to your `.Rprofile` file:

`~/.Rprofile`
```
## Create hidden environment
.env <- new.env()

## Define new q() function
.env$q <- function(save = "no", ...) {

  quit(save = save, ...)

}

## Attach hidden environment
attach(.env, warn.conflicts = FALSE)
```

The above will make `q()` exit R without displaying a prompt, but it will not have an effect on quitting with `Ctrl+D`.

If you never want to see the save workspace prompt, it is more convenient to start R with `--no-save`. Add `alias R="R --no-save"` to e.g. `.bashrc` to make the change persistent.

### Running R from a shell

> **This article or section needs expansion.** **Reason:** Mention `Rscript` as an alternative since it is apparently preferred over the older `R CMD BATCH` [\[1\]](https://support.rstudio.com/hc/en-us/articles/218012917-How-to-run-R-scripts-from-the-command-line). "An Introduction to R" says otherwise [\[2\]](https://cran.r-project.org/doc/manuals/r-release/R-intro.html#Scripting-with-R). It may be better to just link to "An Introduction to R" instead of duplicating information here. (Discuss in [Talk:R](https://wiki.archlinux.org/title/Talk:R))

Run the following command to execute R code from a [command-line shell](Command-line_shell.md):

```
$ R CMD BATCH script.R
```

This command will return a *.Rout* file with results from `script.R`. The *.Rout* file will always contain a `proc.time()` call at the end as a benchmark. `sessionInfo()` can be added to the end of the R code to keep a record of packages and versions.

### Installing V8 package

> **This article or section is out of date.** **Reason:** What about [r-v8](https://aur.archlinux.org/packages/r-v8/) (AUR)?[\[3\]](https://lists.archlinux.org/archives/list/aur-requests@lists.archlinux.org/message/PDQWKTRDPXSQLPN5W2SBKGQOPE22HDNV/) (Discuss in [Talk:R](https://wiki.archlinux.org/title/Talk:R))

To install the [V8](https://cran.r-project.org/web/packages/V8/index.html) R package you need the [V8 engine](https://v8.dev/) installed on your system.

To do so, you can install the [v8](https://aur.archlinux.org/packages/v8/) (AUR) \[[broken link](https://wiki.archlinux.org/title/Help:Procedures#Fix_broken_package_links): package not found\] package (warning: compiled from source, long compilation time).

As compilation of the V8 package is a substantial and resource-intensive undertaking, a means to avoid it was added by the package maintainer(s). Explanation of this is provided in the [package GitHub page](https://github.com/jeroen/V8). To summarise, to force the use of a pre-compiled libv8:

```
Sys.setenv(DOWNLOAD_STATIC_LIBV8 = 1)
install.packages("V8")
```

## Troubleshooting

### Unable to load stringi.so

The following error may be encountered when running R code that depends on the [stringi](https://cran.r-project.org/web/packages/stringi/) CRAN package:

```
unable to load shared object 'R_LIBS_USER/stringi/libs/stringi.so':
libicui18n.so.MAJOR: cannot open shared object file: No such file or directory
```

This often occurs following a soname bump to the library (provided by [icu](https://archlinux.org/packages/?name=icu)). `stringi` will need to be [rebuilt](General_troubleshooting.md#message-error-while-loading-shared-libraries) in R by [installing the package](R.md#with-r) again.

## See also

- [Official website](https://www.r-project.org/)
  - [The R Manuals](https://cran.r-project.org/manuals.html)
- [RSeek](http://www.rseek.org/) A Google Custom Search Engine for R related material.
- [R-bloggers](https://www.r-bloggers.com/) Aggregation site for (English) blogs related to R.
- [/r/rstats on Reddit](https://www.reddit.com/r/rstats/) is the main R-related subreddit. Other subreddits exists but it has been agreed in early 2026 that most of the conversation should be on rstats.
