## Kernel Parameter Tuning
### `vfs_cache_pressure`
Influences the tendency the system reclaims memory for caching of VFS caches, versus pagecache and swap.

#### Temporary changes (until reboot):

```bash
/proc/sys/vm/vfs_cache_pressure
```

#### Do a permanent change (applied during reboot):
Either add a line to `/etc/sysctl.conf` or (better) create a new file in `/etc/sysctl.d/*.conf`.

If you use the second approach make sure that the filename starts with two digits and a hyphen (like `10-blah.conf`). This is due the defined sequence for start-up.

* `=0`: The Kernel will never reclaim memory
* `=100`: Reclaim at a "fair" rate (= default)

Add a line in the config file:

```bash
vm.vfs_cache_pressure=15
```

Get detail information with [`sudo slabtop`](http://man7.org/linux/man-pages/man1/slabtop.1.html) (`dentry` and `*inode_cache` are what we are looking for).

### Additional ressources
* [sysctl.d](http://man7.org/linux/man-pages/man5/sysctl.d.5.html)
* [sysctl vm parameters](https://www.kernel.org/doc/Documentation/sysctl/vm.txt)

### `.bashrc`
#### `pacman` autocompletion for packages not working
- but for everything else. Probably in this case the package `bash-completion` is already installed. *Comment-out the following line in `.bashrc`*:

```bash
complete -cf sudo
```

Log-off and on again (`source ~/.bashrc` will not work here).

## Performance
### Perf
* [perf cheat sheet](https://jvns.ca/perf-cheat-sheet.pdf)
* [perf in-depth -> BPF Performance Tools](http://www.brendangregg.com/perf.html)
* [Video: Linux Tracing using perf in 15min](http://www.brendangregg.com/blog/2016-12-27/linux-tracing-in-15-minutes.html)

## XFCE
### Disable `Alt + left mouse button` to drag windows
Open `Settings Editor` (or via `xfce4-settings-manager` in terminal) -> `xfwm4` -> Find `easy_click` and empty the string (do **NOT** click on reset).

If you did click reset you can add it again by adding a new entry `/general/easy_click`; type=`Ssring`.