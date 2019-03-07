# SSH Guide

Following scenario: you have one pc (office-pc aka host, now called `earth`) and another mobile pc aka guest (called `spaceship`), you want to access your office pc from
your mobile pc via `ssh`.

-----------------------------------------------------------------------------------------------------------

## Short version
### Server (to be accessed)
1. Install ssh-server: `sudo apt-get install openssh-server` or `sudo pacman -S openssh`
2. Check ssh-deamon status: `sudo service sshd status` or `systemctl status sshd`

### Client (accesser)
1. DEBIAN-base Systems only: Install ssh-client `sudo apt-get install openssh-client`

-----------------------------------------------------------------------------------------------------------

## Initital Setup

First you need ssh-server installed on `earth` via:

```bash
# For Debian-based systems
sudo apt-get install openssh-server

# For Arch-based systems
sudo pacman -S openssh
```

Check status of ssh-daemon with:

```bash
sudo service sshd status
# should print something with 'Active: active (running)'

# If you use systemd
systemctl status sshd

# Start service via systemd
systemctrl start sshd
```

On your mobile pc, you should have at least installed a ssh-client using:

```bash
sudo apt-get install openssh-client
```

## Preparation `spaceship`


On `spaceship` you can now connet to `earth` via ssh:

```bash
ssh user@earthUrl
```

, where `user` is a valid username on `earth` and `earthUrl` is the public url for your earth pc.

While testing this command you need to type your password and you will get a ssh-terminal to the `earth` pc.

If you follow the guide you should exit this ssh session using CTRL+d or typing `exit` as command.

## Password-less login

It is annoying to enter all the time your password, ssh has a public key authentification process.
First you need to generate a public and private key on `spaceship`:

```bash
ssh-keygen
```

Your keys are stored in `~/.ssh/`, you were ask to enter a password for your key, it is only needed (for security reasons) if you, e.g. are on a shared pc, but on `spaceship` (your own personal pc) no password should be ok.

After you created the key-pairs, you need to add your public key to `earth`:

```bash
ssh-copy-id user@earthUrl
```

If everything was succesfully you are now able to ssh without a password to `earth`, just test it:

```bash
ssh user@earthUrl
```

The file `~/.ssh/authorized_keys` should appear on the host system (`earth`) which contains one line per key followed by `username@computerName`.


----------------------------------------------


## Other nice things
* ssh x-forwarding (but it is slow)
    * edit `/etc/ssh/sshd_config` and uncomment `X11Forwarding yes` (possibly you have to change `no` to `yes`)
    * restart the ssh service: `systemctl restart `sshd.service`
    * Now try to start your application: `ssh -X <user>@<hostnameOrIP> thunar`
* sshfs (install it via: `sudo apt-get install sshfs`):

    you can mount folders (via `fullPath`) from `earth` as `localFolder` (must exist) on `spaceship` using:
    ```
    sshfs user@earthUrl:/fullPath localFolder
    ```
    
## 2fa ssh
Assumes that you have google authenticator installed on a mobile device

1. Installation: `yaourt libpam-google-authenticator`
2. Edit `sudo nano /etc/pam.d/sshd`
    * Add here `auth      required  pam_google_authenticator.so` at the top
3. Edit `/etc/ssh/sshd_confg`
    * Set `ChallengeResponseAuthentication yes`
4. Reload sshd service (`systemctl reload sshd.service`)
5. Generate a key: `google-authenticator` and follow the instructions
6. Generate a qrcode (or just type in your secret)
    1. Install `qrencode`
    2. `qrencode -o- -d 300 -s 10 "otpauth://totp/YOUR_IDENTIFICATION?secret=YOUR_SECRET" | display`

### Additonal Resources
* https://wiki.archlinux.org/index.php/Google_Authenticator
* https://stackoverflow.com/a/38918351/4773274