# Log system information with `dstat`
Shows/Saves some periodic stats of your system.

## Installation

```bash
sudo apt-get install dstat
```

## Usage
```bash
dstat -t -l --cpufreq -mds --noheaders --output log.csv -f 1800
```

## Options
* `-t`: enable date/time output
* `-l`: load averages (1min, 5min, 15min)
* `--cpufreq`: CPU in percent per core
* `-m`: memory (used, free, buff, ...)
* `-d`: disk usage
* `-s`: swap
* `--noheaders`: no repeating headers
* `--output <filename>.csv`: output log to .csv
* `-f 1800`: frequency in seconds