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