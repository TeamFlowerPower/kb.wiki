# Compression & Archiving Files
Difference between compression and archiving:

| Kind                         | Behaviour                                       |
| ---------------------------- | ----------------------------------------------- |
| Archiving only               | Multiple files => one file (**no** compression) |
| Compression only             | Multiple files => multiple compressed files     |
| Archiving **&** Compression  | Multiple files => one compressed file           |

## tar + companion programs (xz, bzip2, ...)


### See also
* [man `tar`](https://linux.die.net/man/1/tar)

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
