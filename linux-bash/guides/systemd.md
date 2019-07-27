# Contents
1. [Contents](#contents)
2. [Systemd general](#systemd-general)
   1. [Editing services/timers/...](#editing-servicestimers)
3. [Systemd services](#systemd-services)
   1. [Example `.service` file](#example-service-file)
4. [Systemd timers (cron alternative)](#systemd-timers-cron-alternative)
   1. [`.timer` example](#timer-example)
   2. [Enable & Start service+timer](#enable--start-servicetimer)
   3. [Additional information](#additional-information)
5. [Automount](#automount)
      1. [`mnt-data.mount`](#mnt-datamount)
      2. [`mnt-data.automount`](#mnt-dataautomount)
   1. [Using `fstab`](#using-fstab)
      1. [Device](#device)
      2. [Options](#options)
      3. [Dump](#dump)
      4. [Fsck - File System Check](#fsck---file-system-check)
      5. [Misc](#misc)
------------------------


# Systemd general
## Editing services/timers/...
Use the `systemd` functions (I personally don't like this method because you do not see what you edit):

    sudo systemctl edit zpa-news.timer

Or just edit the whole file:

    sudo systemctl edit --full zpa-news.timer

# Systemd services
* `/lib/systemd/system`: `.service` files installed by system
* `/etc/systemd/system`: `.service` files added/edited by user (need root privileges)

## Example `.service` file

```ini
[Unit]
Description=ZPA news emailer

[Service]
Type=simple
User=marcel
ExecStart=/usr/bin/python3 /home/marcel/PycharmProjects/zpa-news/zpa-news.py

# Working directory defaults to the execution point (=root directory); we need to change our working directory in order to use relative path to the script $
WorkingDirectory=/home/marcel/PycharmProjects/news-emailer/


[Install]
WantedBy=multi-user.target
```

# Systemd timers (cron alternative)
Management through `.timer`-files (aka *Timer-Unit-Files*). Its structure is similar to `.ini` files. First you need a service to time it.

* List all active timers: `systemctl list-timers`
* `/etc/systemd/system` : `.timer` files added/edited by user (need root privileges)

## `.timer` example

```ini
[Unit]
Description=ZPA news emailer timer

[Timer]
OnCalendar=*-*-* 19:54:00
Unit=zpa-news.service

[Install]
WantedBy=multi-user.target
```

## Enable & Start service+timer

    systemctl enable serviceName.service timerName.timer
    systemctl start serviceName.service timerName.timer

## Additional information
* https://wiki.ubuntuusers.de/systemd/Timer_Units/
* https://wiki.ubuntuusers.de/systemd/Service_Units/



# Automount
Let systemd automatically mount your drives (-> hot-plug and mount).

To be sure to mount the correct disk we use [UUIDs](https://jlk.fjfi.cvut.cz/arch/manpages/man/mount.8.en#Indicating_the_device_and_filesystem) (a UUID is created during formatting). To get the UUIDs of all drives type:

* `sudo blkid` (only mounted drives)
* `lsblk -o name,mountpoint,label,size,uuid` or `lsblk -f`

Manually you would `mount` via UUID like this: `sudo mount UUID=1CD0AF0C0975E9BA /mnt/data/`.


In `/etc/systemd/system` we have to create two files:

1. One that setups the mount (-> `mnt-data.mount`),
2. a second that performs the automount (-> `mnt-data.automount`).

The naming is a bit particular. You have to name the file after the directory *path* it is mounted later (replace slashes with dashes (see [here](https://www.freedesktop.org/software/systemd/man/systemd.unit.html#String%20Escaping%20for%20Inclusion%20in%20Unit%20Names) for more details about naming))

In our case the files would look like:

### `mnt-data.mount`

```ini
[Unit]
Description=Data mount

[Mount]
What=/dev/disk/by-uuid/1CD0AF0C0975E9BA
Where=/mnt/data
Type=ntfs-3g

[Install]
WantedBy=multi-user.target
```

* NFS
  * `Type=nfs`
  * `What=nfs.yourNfsURL.com:/data/
* Auto-deduce type
  * `Type=auto`

Type `cat /proc/filesystems` to the the available file system types.


### `mnt-data.automount`

```ini
[Unit]
Description=Automount data

[Automount]
Where=/mnt/data

[Install]
WantedBy=multi-user.target
```

Reload the deamon to notify about new files via: `systemctl daemon-reload`

Finally `start` and `enable` the `*.automount` file: `systemctl enable mnt-data.automount` (`*.mount` can stay disabled)).

If it was successfull `systemctl status mnt-data.mount` should show you a message like this:

```bash
# TODO
```

> This does not work if systemd gets confused like `umount`ing a device manually; there is a [bug report](https://github.com/systemd/systemd/issues/1741) which will hopefully resolve this issue in the near future

------------------------


## Using `fstab`

**As an alternative you could use the good old way via `fstab`:**

Inspect `/etc/fstab`:

```bash
cat /etc/fstab
# Format
# <device>      <mountPoint> <type> <options>                           <dump> <fsck>
  /dev/sda1     /mnt/data    ext4   defaults,relatime,data=ordered      0      2
# ...
```

### Device
You have several options to add a device to `fstab`:

| Example in `fstab`                        | Description                                                                    | Useful commands                               |
| ----------------------------------------- | ------------------------------------------------------------------------------ | --------------------------------------------- |
| /dev/sda1                                 | Kernel name descriptors                                                        | `lsblk`                                       |
| LABEL=DATA                                | FS Labels                                                                      | `lsblk -f` (`-f` prints additional fs info)   |
| UUID=c0a8d6e6-2c39-4a6c-80e8-0c94f7e77545 | UUID                                                                           | `lsblk -f`, `sudo blkid`                      |
| PARTLABEL=DATA                            | GPT partition LABEL                                                            | `ls -l /dev/disk/by-partlabel`,  `sudo blkid` |
| PARTUUID=31daffc5-01                      | GPT partition UUID; if in format `SSSSSSSS-PP` it is a pseudo PARTUUID for MBR | `ls -l /dev/disk/by-partuuid`, `sudo blkid`   |


### Options
* The order of options matters
* `user`/`users` imply `noexec`, `nosuid`, `nodev` unless overwritten by *subsequent* options


| Option                           | Description                                                            |
| -------------------------------- | ---------------------------------------------------------------------- |
| `defaults`                       | = rw, suid, dev, exec, auto, nouser, async ,relatime                   |
| `auto`                           | Mount on boot                                                          |
| `nofail`                         | Skip if disk not available; might prevent boot hangs                   |
| `user`                           | Any user can mount; umount only by mounter                             |
| `users`                          | Any user can (u)mount                                                  |
| `ro`/`rw`                        | read-only / read-write                                                 |
| `loop`                           | Mount as loop/block device                                             |
| `x-gvfs-show`                    | Show drive in the filemanagers sidebar                                 |
| `sync`                           | sync (empty buffer and write to disk) after each write                 |
| `async`                          | Puffer writes (can lead to data loss if drive is removed before write) |
| `nouser`                         | `root` can (u)mount only                                               |
| `noauto`                         | Do NOT mount on boot                                                   |
| `noexec`/`exec`                  | (Do not) Permit execution of binary files                              |
| `remount`                        | Remount (e.g. revoke write permissions: `remount,ro`)                  |
| `sw`                             | As swap                                                                |
| `x-systemd.automount`            | Mount (by `systemd`) on first access/usage                             |
| ` x-systemd.idle-timeout=ss`     | If idle for `ss` seconds unmount (by `systemd`) partition              |

For `ext4`-specific options refer to the [Ext4 Filesystem documentation](https://www.kernel.org/doc/Documentation/filesystems/ext4.txt).


### Dump
Whether it should be checked by the `dump` utility (`1`=True; `0`=False/Disabled).

Dump is a back-up command for ext file systems. Normally there is no need to enable this (see [here](http://dump.sourceforge.net/isdumpdeprecated.html) why).


### [Fsck](https://jlk.fjfi.cvut.cz/arch/manpages/man/fsck.8) - File System Check
Sets the order for file system checks during boot time.

| Value | Usage                                                         |
| ----- | ------------------------------------------------------------- |
| 0     | Check disabled (e.g. swap)                                    |
| 1     | Root device                                                   |
| 2     | Other partitions                                              |
| ...   | Higher numbers in order to avoid parallel check (e.g. paging) |

Setting multiple partitions **to the same value** (like `2`) allows `fsck` to potentially parallelise filesystem checks.


### Misc
* If a device was not mounted (for whatsoever reason) you can mount all unmouted drives (stated in `fstab`) with `mount -a`.
* Escape whitespaces with `\040` in `/etc/fstab`
* Don't forget to create the mount point directories before using in `fstab`
* In-memory (RAM/Swap) *temporary* directories with [tempfs](https://wiki.archlinux.org/index.php/Tmpfs) (useful for caching, ...)
  * See [here](https://linuxhint.com/wp-content/uploads/2018/08/r13.png) how to sync your tmpfs (link to full [article](https://linuxhint.com/ramdisk_ubuntu_1804/)) to a persistant storage using a `systemd` service
* Mounting a folder into a folder using `fstab` (see [here](https://askubuntu.com/questions/550348/how-to-make-mount-bind-permanent))
