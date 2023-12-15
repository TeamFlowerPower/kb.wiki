# Mac Software Recommendations
## General/System
* [Easy Move+Resize](https://github.com/dmarcotte/easy-move-resize) -> XFCE-like window resize and move (click and draw (anywhere on the window))
* [Finicky](https://github.com/johnste/finicky) -> Choose a browser based on an URL naming pattern (regex)
* [Maccy](https://github.com/p0deje/Maccy) -> Clipboard history (free if installed via `brew`)
* [Linear Mouse](https://github.com/linearmouse/linearmouse) -> Configure (each) mouse (individually) => best thing: when using a normal mouse you can disable the the mouse acceleration while scrolling (a big relief 🙌)

# Misc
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


## Apps move to different screens after reconnecting displays
If you reconnect your displays and applications are not in were they supposed to be but switched to another display. Move the devault display bar in **arrange displays** so that they fit again (somehow for me it worked best to circle it).

> https://superuser.com/a/1220526/591879
> 
> ![](https://i.stack.imgur.com/LLQOl.gif)
