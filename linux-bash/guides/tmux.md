# Tmux Cheat Sheet
> **For all shortcuts you have to press the PREFIX key combination first (<kbd>Ctrl</kbd>+<kbd>b</kbd> by default)**

Using `tmux` through `ssh` sessions. It makes most sense to use the `tmux` session on the server (where you connect to; **NOT** on the client) since you less likely reboot your server.


## Create a new session
```bash
tmux new -s sessionName
```

## List sessions
```bash
tmux ls
```

## Detach/Disconnect session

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
* <kbd>Ctrl</kbd> (hold) + <kbd>arrow</kbd> (de-/increments per press): Adjust size
* <kbd>&larr;</kbd>, <kbd>&uarr;</kbd>, <kbd>&rarr;</kbd>, <kbd>&darr;</kbd>: Switch to pane 


## Copy mode
* <kbd>[</kbd> enters copy mode
* <kbd>Ctrl</kbd>+<kbd>W</kbd> exits copy mode

## Further reading
* [`screen` + `tmux` cheat sheet - very extensive](http://hyperpolyglot.org/multiplexers)