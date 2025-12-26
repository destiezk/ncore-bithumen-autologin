Must be ran under docker. The script logs in automatically to nCore and Bithumen hungarian private torrent trackers, so that you don't get disabled for inactivity.
You can also use crontab to do it every once in a while, so you don't even have to manually run the script.

crontab:
1. crontab -e
2. 0 2 * * 0 cd /root/tracker-autologin && /usr/bin/docker compose up --abort-on-container-exit >> /root/tracker-login.log 2>&1 -> logs in every sunday 2 AM
