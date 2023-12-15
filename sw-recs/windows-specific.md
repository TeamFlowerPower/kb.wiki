# XFCE-like `Alt` + `Right click` window resizing
~~[AltDrag](https://stefansundin.github.io/altdrag/) is a Windows implementation for this (https://github.com/stefansundin/altdrag)~~ This is a solution but was causing more problems than it solved


# Path Copy
[PathCopyCopy](https://github.com/clechasseur/pathcopycopy/releases/)


# Screenshots
[LightShot](https://app.prntscr.com/en/index.html)


# Caffeine / keep screen on
## Microsoft store available
https://www.microsoft.com/en-us/p/windows-caffeinated/9pbvhhsn78bl?activetab=pivot:overviewtab

-> Only available via Windows store


## **No** Microsoft store available
http://desmondbrand.com/caffeinated/

Very minimalistic and just what you need. No install.


# CD/DVD/BD burning
[cdrtfe](https://cdrtfe.sourceforge.io/) -> Windows "frontend for the [cdrtools](https://sourceforge.net/projects/cdrtools/) (cdrecord, mkisofs, readcd, cdda2wav), Mode2CDMaker, VCDImager and other well-known tools."


# Disk cloning
https://www.elby.ch/en/download.html

# Performance measurement and stress tests
## Temperature Monitoring
* [MSI Afterburner](https://www.msi.com/Landing/afterburner/graphics-cards) - mainly GPU but can check also other temperatures and fan speeds
* [LibreHardwareMonitor](https://github.com/LibreHardwareMonitor/LibreHardwareMonitor) - shows all kind of system information (open source!)
* [CristalDiskInfo](https://crystalmark.info/en/software/crystaldiskinfo/) -> Shows disk info (e.g. errors, temperature, power on count/hours, features (SMART, TRIM, ...),  ...); also available via [portable apps](https://portableapps.com/apps/utilities/crystaldiskinfo_portable) (open source!)

## Stress
* GPU
    * [Furmark](https://geeks3d.com/furmark/) -> High intense GPU stressor
* CPU
    * [CineBench](https://www.maxon.net/en/cinebench) - CPU single core and multicore
    * [`stress-ng`](https://wiki.ubuntu.com/Kernel/Reference/stress-ng) -> partially stress CPU
        * `stress-ng -c 0 -l 40`: Spawn number of processes as per CPU core count (`-c 0`), produce approx. 40 % load (`-l 40`) -> use in WSL
    * [Prime95/`mprime`](https://www.mersenne.org/) -> Super hardcore stressor; Windows and Linux
* Disk
    * [CrystalDiskMark](https://crystalmark.info/en/software/crystaldiskmark/) -> Stress/measure disk R/W speed (open source!)
