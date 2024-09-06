# Mac OS
## General
### Terminal
* Jump to beginning of line: <kbd>control</kbd> + <kbd>a</kbd>
* Jump to end of line: <kbd>control</kbd> + <kbd>e</kbd>
* [Backward delete word](https://stackoverflow.com/a/327676/4773274)

## Fix error: `can't be opened because Apple cannot check it for malicious software.`
```bash
xattr -d com.apple.quarantine /Applications/<appName>.app
```

## Stop Mac from stopping me opening files
```
# Check status with
sudo spctl --status

sudo spctl --master-disable

# Check status with
sudo spctl --status
```

## Stop creating `DS_STORE` files
```
defaults write com.apple.desktopservices DSDontWriteNetworkStores true
```
-> Reboot afterwards


## Always show hidden files in Finder
```bash
defaults write com.apple.finder AppleShowAllFiles TRUE
```


## Repeat key while holding it down
```bash
defaults write -g ApplePressAndHoldEnabled -bool false
```
-> A bit counter-intuitive but `false` = repeat while holding down


## Modify banner display time
```bash
defaults write com.apple.notificationcenterui bannerTime 2               # Time in seconds
```


## Windows/ISO keyboard
If you want to have the same keys assigned as for the Mac keyboard go to `System Settings` -> `Keyboard` -> `Keyboard Shortcuts...` -> On the left side select `Modifier Keys` -> In `Select keyboard` select the right keyboard (e.g. USB keybaord) and assign: `Option key` to `Command` and `Command key` to `Option`.


## Apps move to different screens after reconnecting displays
If you reconnect your displays and applications are not in were they supposed to be but switched to another display. Move the devault display bar in **arrange displays** so that they fit again (somehow for me it worked best to circle it).

> https://superuser.com/a/1220526/591879
> 
> ![](https://i.stack.imgur.com/LLQOl.gif)

## Enbale terminal auto-complete
Add these lines to `~/.inputrc`:

```bash
set completion-ignore-case on
set show-all-if-ambiguous on
TAB: menu-complete
```


## Python
### [pip apps auto-completion](https://pip.pypa.io/en/stable/user_guide/#command-completion)
To enable run:
```bash
# bash
python -m pip completion --bash >> ~/.zprofile
# zsh
python -m pip completion --zsh >> ~/.zprofile
```
Usually `~/.zprofile` is empty.
