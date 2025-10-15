# deploy.sh - Deployment script for VPS
#!/bin/bash

# Update system
sudo apt update && sudo apt upgrade -y

# Install Python and pip
sudo apt install python3 python3-pip -y

# Install nginx (reverse proxy)
sudo apt install nginx -y

# Install supervisor (process manager)
sudo apt install supervisor -y

# Create app directory
sudo mkdir -p /var/www/disease-predictor
sudo chown $USER:$USER /var/www/disease-predictor

# Copy your app files to /var/www/disease-predictor/

# Install Python dependencies
pip3 install -r requirements.txt

# Create supervisor config
sudo tee /etc/supervisor/conf.d/disease-predictor.conf > /dev/null <<EOF
[program:disease-predictor]
command=uvicorn backend.main:app --host 0.0.0.0 --port 8000
directory=/var/www/disease-predictor
user=$USER
autostart=true
autorestart=true
stderr_logfile=/var/log/disease-predictor.err.log
stdout_logfile=/var/log/disease-predictor.out.log
EOF

# Create nginx config
sudo tee /etc/nginx/sites-available/disease-predictor > /dev/null <<EOF
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host \$host;
        proxy_set_header X-Real-IP \$remote_addr;
        proxy_set_header X-Forwarded-For \$proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto \$scheme;
    }
}
EOF

# Enable site
sudo ln -s /etc/nginx/sites-available/disease-predictor /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl reload nginx

# Start services
sudo supervisorctl reread
sudo supervisorctl update
sudo supervisorctl start disease-predictor

echo "Deployment complete! Your API should be available at http://your-domain.com"
