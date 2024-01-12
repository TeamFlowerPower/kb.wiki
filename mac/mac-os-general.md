# Mac OS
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
