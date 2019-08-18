# 7zip (`sudo pacman -S p7zip`)
## Usage
### Add files to new archive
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

### List archive contents
```bash
7z l ./backups.7z
```


## Compression methods
* LZMA
* LZMA2
* PPMd
* BZip2
* Deflate
* Delta
* BCJ
* BCJ2
* Copy

## Compression levels (`.7z`)

| Level | Meaning | Dict size |
| ----- | ------- | --------- |
| 0     | Copy    | --        |
| 1     | Fastest | 64 Kb     |
| 3     | Fast    | 1 MB      |
| 5     | Normal  | 16 MB     |
| 7     | Maximum | 32 MB     |
| 9     | Ultra   | 64 MB     |


## See also
* https://linux.die.net/man/1/7z
* https://sevenzip.osdn.jp/chm/cmdline/switches/method.htm