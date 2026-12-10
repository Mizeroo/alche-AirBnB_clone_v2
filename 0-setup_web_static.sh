#!/usr/bin/env bash
# Set up Nginx and the directories used to serve the static website.

# Install Nginx only when it is not already installed.
if ! command -v nginx >/dev/null 2>&1; then
    apt-get update -y
    apt-get install -y nginx
fi

# Create the directory structure required for deployment.
mkdir -p /data/web_static/releases/test
mkdir -p /data/web_static/releases
mkdir -p /data/web_static/shared

# Create a simple page to test the Nginx configuration.
cat > /data/web_static/releases/test/index.html <<'EOF'
<!DOCTYPE html>
<html>
  <head>
    <title>Web Static</title>
  </head>
  <body>
    <h1>Holberton School</h1>
  </body>
</html>
EOF

# Recreate the current symbolic link on every run.
rm -f /data/web_static/current
ln -s /data/web_static/releases/test /data/web_static/current

# Give the ubuntu user and group ownership of the deployment directory.
chown -R ubuntu:ubuntu /data

# Configure Nginx to serve the deployed website through /hbnb_static/.
cat > /etc/nginx/sites-available/default <<'EOF'
server {
    listen 80 default_server;
    listen [::]:80 default_server;

    server_name _;

    location /hbnb_static/ {
        alias /data/web_static/current/;
        index index.html;
    }
}
EOF

# Restart Nginx after checking its configuration.
nginx -t && service nginx restart

# The setup script should exit successfully.
exit 0
