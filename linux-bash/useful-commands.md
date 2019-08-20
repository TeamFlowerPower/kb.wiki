# Content
1. [Content](#content)
2. [Compressing & Archiving Files](#compressing--archiving-files)
   1. [tar + companion programs (xz, bzip2, ...)](#tar--companion-programs-xz-bzip2)
      1. [Compress](#compress)
         1. [Useful `xz` options](#useful-xz-options)
      2. [Decompress](#decompress)
      3. [List metadata](#list-metadata)
      4. [Notes](#notes)
      5. [See also](#see-also)
   2. [7zip (`sudo pacman -S p7zip`)](#7zip-sudo-pacman--s-p7zip)
      1. [Usage](#usage)
         1. [Add files to new archive](#add-files-to-new-archive)
         2. [List archive contents](#list-archive-contents)
      2. [(De-)compression ratio/speed, ...](#de-compression-ratiospeed)
      3. [Compression methods](#compression-methods)
      4. [Compression levels (`.7z`)](#compression-levels-7z)
      5. [See also](#see-also-1)
   3. [Compability](#compability)
3. [ddrescue](#ddrescue)
4. [Print files with prefixed line numbers with `grep`](#print-files-with-prefixed-line-numbers-with-grep)
5. [Full-text search](#full-text-search)
6. [Easy table generation for markdown](#easy-table-generation-for-markdown)
7. [Explore disk usage](#explore-disk-usage)

------------------------

# Compressing & Archiving Files
Difference between compression and archiving:

| Kind                         | Behaviour                                       |
| ---------------------------- | ----------------------------------------------- |
| Archiving only               | Multiple files => one file (**no** compression) |
| Compression only             | Multiple files => multiple compressed files     |
| Archiving **&** Compression  | Multiple files => one compressed file           |

=> Most widespread tools can be found on the [Arch Linux Wiki](https://wiki.archlinux.org/index.php/Archiving_and_compression)

## tar + companion programs (xz, bzip2, ...)
### Compress
```bash
#            vv-- globbing
tar cf - file0* | xz -T 0 -4 -v - > test-new.tar.xz
#      ^--- no file specified due to pip (see also: https://unix.stackexchange.com/a/41829/116710)

# Is equivalent to:
#                         v-- use xz (J: xz, j: bzip2)
XZ_OPT="-T 0 -4 -v" tar cfJ text-new.tar.xz file0*
# ^^^^       ^^--- compression preset/level
# ||||
# xz argument env var (for simple args you can write: XZ_OPT=-e9)
```

#### Useful `xz` options
* `-T`: Number of CPU cores (0: use all available)
* `-[0...9]`: compression preset/level (`0`: fastest; `9`: slowest, best compression; `xz` auto-adjust this setting if you would run out of RAM)
* `-v`: Verbose (shows (un-)compressed sizes, compression ratio)
* `-e`: Exteme (trade CPU time for better compression ratio; memory does not increase)
* `-M`/`--memory`: Limit memory to a certain limit (`-M 0` = `-M 40%` = default) => e.g. `-M 70%`, `-M 800MiB`, ...

### Decompress
```bash
# Auto-detect compression
tar xf test.tar.xz
# Explicitly state xz archive
tar xfJ test.tar.xz
# Decompress into PREEXISTING folder
tar xf test.tar.xz -C test-decomp
```

### List metadata
```bash
xz -l test.tar.xz
Strms  Blocks   Compressed Uncompressed  Ratio  Check   Filename
    1       1    690.9 KiB    940.0 KiB  0.735  CRC64   test.tar.xz
```

### Notes
* `xz` dict size and compression levels/presets are the same as lzma2 (see below)
* `xz` uses lsma(2)
* `tar`: if you state arguments via the dash syntax make sure `f` is the last option (`-cfJ` does not work, `cfJ`/`-cJf` works)

### See also
* [man `tar`](https://linux.die.net/man/1/tar)
* [man `xz`](https://linux.die.net/man/1/xz)

## 7zip (`sudo pacman -S p7zip`)
### Usage
#### Add files to new archive
```bash
# Add files to archive
#                                files to compress (globbing is allowed)
#                                vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
7z a -m0=lzma2 -mx=7 backups.7z file1.txt aFolder file1.csv blahFiles*
#  ^   ^^^^^^     ^--------- compression
#  |   compression      ^^   level
#  |   method           ||
# add                  archive name
```

#### List archive contents
```bash
7z l ./backups.7z
```

### (De-)compression ratio/speed, ...
https://quixdb.github.io/squash-benchmark/#results-table

### Compression methods
* LZMA
* LZMA2
* PPMd
* BZip2
* Deflate
* Delta
* BCJ
* BCJ2
* Copy

### Compression levels (`.7z`)

| Level | Meaning | Dict size |
| ----- | ------- | --------- |
| 0     | Copy    | --        |
| 1     | Fastest | 64 Kb     |
| 3     | Fast    | 1 MB      |
| 5     | Normal  | 16 MB     |
| 7     | Maximum | 32 MB     |
| 9     | Ultra   | 64 MB     |


### See also
* https://linux.die.net/man/1/7z
* https://sevenzip.osdn.jp/chm/cmdline/switches/method.htm


## Compability

| Format  | 7z / 7zip | xz    | OS                            |
| ------- | --------- | ----- | ----------------------------- |
| .tar.xz | r/-/m     | r/w/m | Windows / Linux               |
| .7z     | r/w/-     | r/-/- | Windows / Linux (no metadata) |

=> `r/w/m`: read/write/modify


# ddrescue
Recover hard disks, scratched CDs, DVDs, ...

```bash
ddrescue -d -r 3 -b 2048 /dev/sr1 /media/sdd1/mystuff.iso /media/sdd1/mystuff.log
          ^    ^    ^^^^^^   ^      ^^^^^^^^^^^^^^^^^^^^^^  ^^^^^^^^^^^^^^^^^^^^^^^
          |    |       |     |       rescue file = output   log file (kind of index
    try 3 times before |  device                            of what is recovered)
    giving up          |  CD/DVD/..
          |            |
          |      Set block size 
          |      2048 = standard 
          |      for CD/DVD
          |  
          |
          |
-d: direct access to the drive without any caching
```


For more info: https://html5.litten.com/how-to-fix-recover-data-from-a-scratched-or-damaged-cd-or-dvd/


# Print files with prefixed line numbers with `grep`
```bash
# Print files with prefixed line numbers
grep -n "." ./myFile.json
```

# Full-text search
Performs a full text search recursivly in current folder 

```bash
# Performs a full text search recursivly in current folder 
grep --color=auto -rnw '.' -e "$@"
```


# Easy table generation for markdown
Install [`csv2md`](https://github.com/mplewis/csvtomd): `pip3 install csv2md`.


1. Create your table via LibreOffice Calc or MS Excel, ...
2. Save it as `.csv`
3. Run `csv2md -d ';' filename` (`-d`: use `;` as delimiter)


# Explore disk usage
ncdu is a command line tool to explore the current disk usage:

```
ncdu -x .
#    ^^ ^---------- path
#    ||
#  Handle only local filesystem

```
