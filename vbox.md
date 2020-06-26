# VirtualBox
## Install guest additions

```bash
sudo apt-get install virtualbox-guest-additions-iso
sudo mkdir /mnt/tmp
sudo mount /usr/share/virtualbox/VBoxGuestAdditions.iso /mnt/tmp
cd /mnt/tmp
sudo ./VBoxLinuxAdditions.run
reboot
```

-> for other methods see [here](https://askubuntu.com/questions/22743/how-do-i-install-guest-additions-in-a-virtualbox-vm) (other options do not work (properly) from my experience).

Add user to `vboxsf` group:

```bash
sudo usermod -G vboxsf -a <uname>
```