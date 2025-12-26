must be ran under docker. the script logs in automatically to nCore and Bithumen hungarian private torrent trackers, so that you don't get disabled for inactivity.
you can also use crontab to do it every once in a while, so you don't even have to manually run the script.

install:
1. mkdir ~/tracker-autologin && cd ~/tracker-autologin
2. docker compose up --abort-on-container-exit

commands:
1. crontab -e
2. 0 2 * * 0 cd /root/tracker-autologin && /usr/bin/docker compose up --abort-on-container-exit >> /root/tracker-login.log 2>&1 -> logs in every sunday 2 AM

in work:

<img width="1088" height="189" alt="image" src="https://github.com/user-attachments/assets/de1f61b1-abdb-46f1-a920-4c42ecd47c0f" />
