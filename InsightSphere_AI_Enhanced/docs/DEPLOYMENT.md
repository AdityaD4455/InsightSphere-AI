# 🚀 Deployment Guide - InsightSphere AI

Complete guide for deploying InsightSphere AI to various platforms.

---

## Table of Contents
1. [Streamlit Cloud](#streamlit-cloud)
2. [Docker Deployment](#docker-deployment)
3. [Heroku](#heroku)
4. [AWS](#aws)
5. [Google Cloud](#google-cloud)
6. [Environment Variables](#environment-variables)

---

## 1. Streamlit Cloud (Recommended)

### Advantages
- ✅ Free tier available
- ✅ Easy deployment
- ✅ Automatic HTTPS
- ✅ Built-in secrets management

### Steps

1. **Prepare Repository**
```bash
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/username/insightsphere-ai.git
git push -u origin main
```

2. **Deploy on Streamlit Cloud**
- Go to [share.streamlit.io](https://share.streamlit.io)
- Click "New app"
- Connect GitHub repository
- Select branch: `main`
- Main file: `app.py`
- Click "Deploy"

3. **Configure Secrets**

In Streamlit Cloud dashboard, go to Settings > Secrets:

```toml
# .streamlit/secrets.toml
ANTHROPIC_API_KEY = "your_key_here"
ADMIN_USERNAME = "admiral"
ADMIN_PASSWORD_HASH = "your_hash"

[instagram]
api_token = "your_token"

[linkedin]
api_token = "your_token"
```

4. **Custom Domain (Optional)**
- Settings > General > Custom domain
- Add your domain: `analytics.yourdomain.com`
- Update DNS records as instructed

---

## 2. Docker Deployment

### Dockerfile

Create `Dockerfile`:

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    software-properties-common \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python packages
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY . .

# Expose port
EXPOSE 8501

# Health check
HEALTHCHECK CMD curl --fail http://localhost:8501/_stcore/health || exit 1

# Run application
ENTRYPOINT ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

### docker-compose.yml

```yaml
version: '3.8'

services:
  insightsphere:
    build: .
    ports:
      - "8501:8501"
    environment:
      - ANTHROPIC_API_KEY=${ANTHROPIC_API_KEY}
      - ADMIN_USERNAME=${ADMIN_USERNAME}
      - ADMIN_PASSWORD_HASH=${ADMIN_PASSWORD_HASH}
    volumes:
      - ./data:/app/data
    restart: unless-stopped
```

### Commands

```bash
# Build image
docker build -t insightsphere-ai:latest .

# Run container
docker run -p 8501:8501 \
  -e ANTHROPIC_API_KEY=your_key \
  insightsphere-ai:latest

# Using docker-compose
docker-compose up -d

# View logs
docker-compose logs -f

# Stop
docker-compose down
```

---

## 3. Heroku

### Prerequisites
- Heroku account
- Heroku CLI installed

### Files Needed

**Procfile**
```
web: streamlit run app.py --server.port=$PORT --server.address=0.0.0.0
```

**runtime.txt**
```
python-3.11.0
```

**setup.sh**
```bash
mkdir -p ~/.streamlit/

echo "\
[server]\n\
headless = true\n\
port = $PORT\n\
enableCORS = false\n\
\n\
[theme]\n\
primaryColor = '#00D4FF'\n\
backgroundColor = '#050505'\n\
secondaryBackgroundColor = '#101020'\n\
textColor = '#FFFFFF'\n\
" > ~/.streamlit/config.toml
```

### Deployment Steps

```bash
# Login
heroku login

# Create app
heroku create insightsphere-ai

# Set config vars
heroku config:set ANTHROPIC_API_KEY=your_key
heroku config:set ENABLE_AUTH=false

# Deploy
git push heroku main

# Open app
heroku open

# View logs
heroku logs --tail
```

---

## 4. AWS (EC2)

### Launch EC2 Instance

1. **Choose AMI**: Ubuntu 22.04 LTS
2. **Instance Type**: t3.medium (2 vCPU, 4GB RAM)
3. **Security Group**: 
   - Port 22 (SSH)
   - Port 8501 (Streamlit)
   - Port 443 (HTTPS)

### Setup Script

```bash
#!/bin/bash

# Update system
sudo apt update && sudo apt upgrade -y

# Install Python
sudo apt install -y python3.11 python3-pip

# Clone repository
git clone https://github.com/username/insightsphere-ai.git
cd insightsphere-ai

# Install dependencies
pip3 install -r requirements.txt

# Create environment file
cat > .env << EOL
ANTHROPIC_API_KEY=your_key
ADMIN_USERNAME=admiral
EOL

# Run with systemd
sudo tee /etc/systemd/system/insightsphere.service << EOL
[Unit]
Description=InsightSphere AI
After=network.target

[Service]
Type=simple
User=ubuntu
WorkingDirectory=/home/ubuntu/insightsphere-ai
ExecStart=/usr/bin/streamlit run app.py --server.port=8501
Restart=always

[Install]
WantedBy=multi-user.target
EOL

# Start service
sudo systemctl daemon-reload
sudo systemctl enable insightsphere
sudo systemctl start insightsphere
```

### NGINX Reverse Proxy

```nginx
server {
    listen 80;
    server_name yourdomain.com;

    location / {
        proxy_pass http://localhost:8501;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection 'upgrade';
        proxy_set_header Host $host;
        proxy_cache_bypass $http_upgrade;
    }
}
```

---

## 5. Google Cloud (Cloud Run)

### cloudbuild.yaml

```yaml
steps:
  - name: 'gcr.io/cloud-builders/docker'
    args: ['build', '-t', 'gcr.io/$PROJECT_ID/insightsphere-ai', '.']
  - name: 'gcr.io/cloud-builders/docker'
    args: ['push', 'gcr.io/$PROJECT_ID/insightsphere-ai']
  - name: 'gcr.io/cloud-builders/gcloud'
    args:
      - 'run'
      - 'deploy'
      - 'insightsphere-ai'
      - '--image'
      - 'gcr.io/$PROJECT_ID/insightsphere-ai'
      - '--region'
      - 'us-central1'
      - '--platform'
      - 'managed'
      - '--allow-unauthenticated'
```

### Deploy Commands

```bash
# Set project
gcloud config set project YOUR_PROJECT_ID

# Build and deploy
gcloud builds submit --config cloudbuild.yaml

# Set environment variables
gcloud run services update insightsphere-ai \
  --set-env-vars ANTHROPIC_API_KEY=your_key
```

---

## 6. Environment Variables

### Required Variables

```bash
# AI Integration
ANTHROPIC_API_KEY=sk-ant-api03-...

# Authentication
ADMIN_USERNAME=admiral
ADMIN_PASSWORD_HASH=hashed_password

# Feature Flags
ENABLE_AUTH=false
ENABLE_REAL_AI=true
ENABLE_DEMO_MODE=true
```

### Optional Variables

```bash
# Social Media APIs
INSTAGRAM_API_TOKEN=...
LINKEDIN_API_TOKEN=...
TWITTER_API_KEY=...
FACEBOOK_API_TOKEN=...

# Analytics
GA_TRACKING_ID=UA-...

# Environment
ENVIRONMENT=production
DEBUG=false
```

---

## Security Checklist

- [ ] Change default admin credentials
- [ ] Use HTTPS in production
- [ ] Set secure session keys
- [ ] Enable rate limiting
- [ ] Configure firewall rules
- [ ] Regular security updates
- [ ] Backup data regularly
- [ ] Monitor logs
- [ ] Use secrets management
- [ ] Implement CORS properly

---

## Performance Optimization

### 1. Caching
```python
@st.cache_data(ttl=600)  # Cache for 10 minutes
def expensive_function():
    pass
```

### 2. Database Connection Pooling
```python
# Use connection pooling for APIs
session = requests.Session()
```

### 3. CDN for Static Assets
```bash
# Use CloudFlare or AWS CloudFront
```

### 4. Load Balancing
```nginx
upstream streamlit {
    server 127.0.0.1:8501;
    server 127.0.0.1:8502;
    server 127.0.0.1:8503;
}
```

---

## Monitoring

### 1. Application Monitoring
```python
# Add logging
import logging
logging.basicConfig(level=logging.INFO)
```

### 2. Health Checks
```python
# /healthz endpoint
@app.route('/healthz')
def health():
    return {'status': 'healthy'}
```

### 3. Error Tracking
- Sentry integration
- CloudWatch logs
- Google Cloud Logging

---

## Backup Strategy

```bash
# Backup script
#!/bin/bash
DATE=$(date +%Y%m%d)
tar -czf backup-$DATE.tar.gz data/ .env
aws s3 cp backup-$DATE.tar.gz s3://your-bucket/backups/
```

---

## Troubleshooting

### Port Already in Use
```bash
# Find process
lsof -i :8501
# Kill process
kill -9 <PID>
```

### Memory Issues
```bash
# Increase memory limit
docker run -m 2g insightsphere-ai
```

### SSL Certificate
```bash
# Let's Encrypt
sudo certbot --nginx -d yourdomain.com
```

---

## Support

For deployment issues:
- Check logs: `streamlit run app.py --logger.level=debug`
- GitHub Issues: [Report Issue](https://github.com/username/insightsphere-ai/issues)
- Email: devops@insightsphere-ai.com
