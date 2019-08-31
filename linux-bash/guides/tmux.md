# Tmux Cheat Sheet
> **For all shortcuts you have to press the PREFIX key combination first (<kbd>Ctrl</kbd>+<kbd>b</kbd> by default)**

Using `tmux` through `ssh` sessions. It makes most sense to use the `tmux` session on the server (where you connect to; **NOT** on the client) since you less likely reboot your server.


## Create a new session


## List sessions
```bash
tmux ls
```

## Detacht/Disconnect session

<kbd>d</kbd>

## Misc
* <kbd>t</kbd>: Big clock until key press
* <kbd>?</kbd>: List shortcuts
* <kbd>:</kbd>: Prompt


## Connect to a preexisting session
```bash
tmux a -t sessionName
```


## Panes
* Adjust size: <kbd>Ctrl</kbd> (hold) + <kbd>arrow</kbd> (de-/increments per press)


## Copy mode
* <kbd>[</kbd> enters copy mode
* <kbd>Ctrl</kbd>+<kbd>W</kbd> exits copy mode
