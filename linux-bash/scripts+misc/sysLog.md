# Log system information with `dstat`
Shows/Saves some periodic stats of your system.

## Installation

```bash
sudo apt-get install dstat
```

## Usage
```bash
dstat -t --cpufreq -mds --noheaders --output log.csv -f 1800
```

## Options
* `-t`: time
* `--cpufreq`: CPU in percent per core
* `-m`: memory (used, free, buff, ...)
* `-d`: disk usage
* `-s`: swap
* `--noheaders`: no repeating headers
* `--output <filename>.csv`: output log to .csv
* `-f 1800`: frequency in seconds