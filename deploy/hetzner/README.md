# Hetzner Cloud (CX21) Deployment

This guide deploys the AynBeirut AI Agent to a Hetzner Cloud VPS (CX21) at api.aynbeirut.com using:
- Ubuntu 22.04 LTS
- Uvicorn + systemd (no Docker)
- Nginx reverse proxy with free Let's Encrypt TLS
- Environment file for secrets (no secrets in git)

## Prereqs
- Hetzner Cloud server (CX21: 2 vCPU, 4GB RAM, 40GB disk)
- SSH key added when creating the server
- Your domain DNS managed where you can add A records
- GitHub repo URL for this project

## Overview
1) Create server and A record (DNS)
2) SSH to server, install dependencies
3) Pull repo, create venv, install requirements
4) Configure systemd service
5) Configure Nginx reverse proxy + TLS
6) Start and verify

## 1) DNS for api.aynbeirut.com
Create an A record pointing to your server's public IP.
- Type: A
- Name/Host: api
- Value: <YOUR_SERVER_IP>
- TTL: Auto or 300s

Propagation usually takes 5–10 minutes.

## 2) SSH and base setup
On Windows PowerShell:
```powershell
ssh root@YOUR_SERVER_IP
```
Then on the server:
```bash
export DEBIAN_FRONTEND=noninteractive
apt-get update && apt-get upgrade -y
apt-get install -y python3 python3-venv python3-pip git nginx ufw certbot python3-certbot-nginx

# Firewall
ufw allow OpenSSH
ufw allow http
ufw allow https
ufw --force enable

# App user and dirs
useradd -m -s /bin/bash aynbeirut || true
mkdir -p /opt/aynbeirut
chown -R aynbeirut:aynbeirut /opt/aynbeirut
mkdir -p /etc/aynbeirut
chmod 750 /etc/aynbeirut
```

## 3) Pull code and install deps
Still on the server:
```bash
sudo -u aynbeirut bash -lc '\n  set -e\n  cd /opt/aynbeirut\n  git clone YOUR_GITHUB_REPO_URL .\n  python3 -m venv .venv\n  source .venv/bin/activate\n  pip install --upgrade pip wheel\n  pip install -r requirements.txt\n'
```

## 4) Environment variables (secrets)
Create an env file at `/etc/aynbeirut/agent.env`:
```bash
nano /etc/aynbeirut/agent.env
```
Recommended variables (example):
```ini
API_HOST=127.0.0.1
API_PORT=8000
LOG_LEVEL=INFO
AI_PROVIDER=deepseek
DEEPSEEK_MODEL=deepseek-chat
DEEPSEEK_API_KEY=REPLACE_ME
API_KEY=your-secure-api-key-change-this-in-production
ALLOWED_ORIGINS=https://aynbeirut.com,https://www.aynbeirut.com
SUPPORT_EMAIL=support@aynbeirut.com
```
Permissions:
```bash
chown root:root /etc/aynbeirut/agent.env
chmod 640 /etc/aynbeirut/agent.env
```

## 5) systemd service
Copy `deploy/hetzner/aynbeirut.service` to the server as `/etc/systemd/system/aynbeirut.service`:
```bash
cat >/etc/systemd/system/aynbeirut.service <<'SERVICE'
[Unit]
Description=AynBeirut AI Agent (FastAPI via Uvicorn)
After=network.target

[Service]
User=aynbeirut
Group=aynbeirut
WorkingDirectory=/opt/aynbeirut
EnvironmentFile=/etc/aynbeirut/agent.env
ExecStart=/opt/aynbeirut/.venv/bin/uvicorn src.api.server:app --host ${API_HOST} --port ${API_PORT} --workers 2
Restart=always
RestartSec=5
KillSignal=SIGQUIT
TimeoutStopSec=5
SyslogIdentifier=aynbeirut-api

[Install]
WantedBy=multi-user.target
SERVICE

systemctl daemon-reload
systemctl enable aynbeirut
systemctl start aynbeirut
systemctl status --no-pager aynbeirut || true
```

## 6) Nginx reverse proxy
Copy `deploy/hetzner/nginx/aynbeirut-api.conf` to `/etc/nginx/sites-available/aynbeirut-api.conf` and replace YOUR_DOMAIN with `api.aynbeirut.com`:
```bash
cat >/etc/nginx/sites-available/aynbeirut-api.conf <<'NGINX'
server {
    listen 80;
    listen [::]:80;
    server_name YOUR_DOMAIN;

    # Max upload/post size if needed
    client_max_body_size 16m;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_http_version 1.1;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_read_timeout 300;
    }
}
NGINX

ln -sf /etc/nginx/sites-available/aynbeirut-api.conf /etc/nginx/sites-enabled/aynbeirut-api.conf
nginx -t && systemctl reload nginx
```

## 7) TLS (HTTPS)
Run Let's Encrypt (after DNS resolves):
```bash
certbot --nginx -d api.aynbeirut.com --redirect --agree-tos -m you@email.com
```
This installs TLS and sets HTTP→HTTPS redirect.

## 8) Verify
From your PC (PowerShell):
```powershell
# Health
Invoke-WebRequest -Uri https://api.aynbeirut.com/health | Select-Object -ExpandProperty Content

# Widget page
Start-Process https://api.aynbeirut.com/static/chat-widget.html
```

On the server:
```bash
journalctl -u aynbeirut -e --no-pager
```

## 9) Updating the app
On the server:
```bash
sudo -u aynbeirut bash -lc '\n  cd /opt/aynbeirut\n  git pull\n  source .venv/bin/activate\n  pip install -r requirements.txt\n' 
systemctl restart aynbeirut
```

## Notes
- CORS is configured in the API using `ALLOWED_ORIGINS` env.
- Static files are served through the app; Nginx proxies all paths to the app.
- If you need higher throughput, increase `--workers` based on CPU cores.
- For email sending, set your SendGrid key in the env and test with `/chat` using `html_email=true`.