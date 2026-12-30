# nCore & Bithumen Auto-Login

![Python](https://img.shields.io/badge/Python-3.9-3776AB?logo=python&logoColor=white)
![Docker Compose](https://img.shields.io/badge/Docker%20Compose-Ready-2496ED?logo=docker&logoColor=white)
![Selenium](https://img.shields.io/badge/Selenium-Headless%20Chrome-43B02A?logo=selenium&logoColor=white)
![Trackers](https://img.shields.io/badge/Trackers-nCore%20%C2%B7%20Bithumen-18181B)

Lightweight, Dockerized Python + Selenium script that automatically signs in to the **nCore** and **Bithumen** Hungarian private torrent trackers on a schedule so your accounts stay active and never get disabled for inactivity.

---

## How It Works

```text
┌───────────────────┐     ┌───────────────────────────┐     ┌───────────────────────────┐
│ Manual Run / Cron │ ──► │    autologin container    │ ──► │    selenium container     │
│  docker compose   │     │ python:3.9-slim+script.py │     │ standalone-chrome headless│
└───────────────────┘     └───────────────────────────┘     └──────┬─────────────┬──────┘
                                                                   │             │
                                                   POST login form │             │ POST login form
                                                                   ▼             ▼
                                                          ┌────────────────┐ ┌──────────────────┐
                                                          │     nCore      │ │     Bithumen     │
                                                          │ ncore.pro/login│ │ bithumen.be/login│
                                                          └────────┬───────┘ └────────┬─────────┘
                                                                   └────────┬─────────┘
                                                                            ▼
                                                              Verify logout keyword & exit 0
```

- **Zero host dependencies:** Runs completely inside Docker (`selenium/standalone-chrome` + `python:3.9-slim`).
- **Startup-resilient:** Retries connecting to the Selenium container up to 10 times (every 3 seconds) while headless Chrome initializes.
- **Login verification:** Confirms each sign-in by scanning the loaded page for logout keywords (`kilépés`, `logout`, `kijelentkezés`, `exit`, `búcsú`) and logs a timestamped result.
- **Easy to extend:** Uses a reusable `login(url, user_id_field, pass_id_field, u_name, u_pass)` helper so you can disable a tracker or add others in one line.

---

## Prerequisites

- [Docker](https://docs.docker.com/get-docker/)
- [Docker Compose](https://docs.docker.com/compose/install/) (`docker compose` plugin)

---

## Quick Start

### 1. Clone the repository

```bash
git clone https://github.com/destiezk/ncore-bithumen-autologin.git ~/tracker-autologin
cd ~/tracker-autologin
```

### 2. Add your tracker credentials

Open [`script.py`](script.py) and replace the placeholder credentials in the `__main__` block at the bottom of the file:

```python
if __name__ == "__main__":
    print("launching autologin...")

    login("https://ncore.pro/login.php", "nev", "pass", "your_ncore_user", "your_ncore_password")

    login("https://bithumen.be/login.php", "username", "password", "your_bithumen_user", "your_bithumen_password")

    print("quitting autologin...")
```

Restrict file permissions on shared machines so other local users cannot read your passwords:

```bash
chmod 600 script.py
```

> [!CAUTION]
> Never commit or push `script.py` after inserting your real usernames and passwords.

### 3. Run it

```bash
docker compose up --abort-on-container-exit
```

Using `--abort-on-container-exit` automatically stops the `selenium` container once `autologin` finishes. To also remove the stopped containers afterward:

```bash
docker compose down
```

---

## Example Output

```text
autologin-1  | launching autologin...
autologin-1  | opening: https://ncore.pro/login.php
autologin-1  | login successful: https://ncore.pro/login.php - (date: Fri Dec 26 12:28:06 2025)
autologin-1  | opening: https://bithumen.be/login.php
autologin-1  | login successful: https://bithumen.be/login.php - (date: Fri Dec 26 12:28:22 2025)
autologin-1  | quitting autologin...
autologin-1 exited with code 0
```

---

## Scheduling with Cron

To keep your sessions active automatically without manual intervention, add a cron job.

Open your crontab:

```bash
crontab -e
```

Add an entry to run every **Sunday at 02:00 AM** and log the output (adjust the path if you cloned into a different directory):

```cron
0 2 * * 0 cd /root/tracker-autologin && /usr/bin/docker compose up --abort-on-container-exit >> /root/tracker-login.log 2>&1
```

### Common Cron Schedules

| Schedule | Cron Expression |
|---|---|
| Every Sunday at 02:00 | `0 2 * * 0` |
| Twice a week (Sun & Wed at 03:00) | `0 3 * * 0,3` |
| Every 1st & 15th of the month at 04:00 | `0 4 1,15 * *` |

Check recent run logs anytime:

```bash
tail -n 30 /root/tracker-login.log
```

---

## Supported Trackers & Customization

| Tracker | Login URL | Username Field (`name`) | Password Field (`name`) |
|---|---|---|---|
| **nCore** | `https://ncore.pro/login.php` | `nev` | `pass` |
| **Bithumen** | `https://bithumen.be/login.php` | `username` | `password` |

- **Use only one tracker:** Comment out the `login(...)` line you don't need in [`script.py`](script.py).
- **Add another tracker:** Inspect the login form's HTML `<input name="...">` attributes and add another `login(url, user_field, pass_field, username, password)` call.

---

## Project Structure

| File | Description |
|---|---|
| [`docker-compose.yml`](docker-compose.yml) | Runs `selenium/standalone-chrome` (with `2gb` shared memory on port `4444`) alongside the `python:3.9-slim` worker |
| [`script.py`](script.py) | Connects to remote headless Chrome, submits tracker login forms, and verifies login status |
| [`README.md`](README.md) | Setup, scheduling, and troubleshooting documentation |

---

## Troubleshooting

| Symptom | Likely Cause | Fix |
|---|---|---|
| `can't connect to selenium` | Selenium container took longer than 30s to boot (e.g., first image pull or low-power host) | Run `docker compose pull` first, or increase the retry loop count / `time.sleep` in [`script.py`](script.py) |
| `login failed: ... - logout button not found` | Wrong credentials, 2FA/CAPTCHA enabled on the account, or tracker HTML changed | Verify credentials manually in a browser; note that accounts with 2FA or CAPTCHA challenges cannot log in headlessly |
| `Bind for 0.0.0.0:4444 failed: port is already allocated` | Another container or leftover Selenium instance is using port `4444` | Run `docker compose down` or change/remove the host port mapping in [`docker-compose.yml`](docker-compose.yml) |
| Chrome crashes mid-run | Insufficient `/dev/shm` memory | Keep `shm_size: 2gb` in [`docker-compose.yml`](docker-compose.yml) (or lower to `1gb` on memory-constrained hosts) |

---

## Disclaimer

This project is provided for personal convenience to keep your own accounts active. Use it responsibly and in accordance with each tracker's terms of service. All credentials remain strictly local on your machine.
