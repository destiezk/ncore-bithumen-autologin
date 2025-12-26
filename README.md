must be ran under docker. the script logs in automatically to nCore and Bithumen hungarian private torrent trackers, so that you don't get disabled for inactivity.
you can also use crontab to do it every once in a while, so you don't even have to manually run the script.

install:
1. mkdir ~/tracker-autologin && cd ~/tracker-autologin
2. docker compose up --abort-on-container-exit

crontab commands (log in every sunday at 2 am):
1. crontab -e
2. 0 2 * * 0 cd /root/tracker-autologin && /usr/bin/docker compose up --abort-on-container-exit >> /root/tracker-login.log 2>&1

in work:
```
autologin-1  | launching autologin...
autologin-1  | opening: https://ncore.pro/login.php
autologin-1  | login successful: https://ncore.pro/login.php - (Idő: Fri Dec 26 12:28:06 2025)
autologin-1  | opening: https://bithumen.be/login.php
autologin-1  | login successful: https://bithumen.be/login.php - (Idő: Fri Dec 26 12:28:22 2025)
autologin-1  | quitting autologin...
autologin-1 exited with code 0
```
