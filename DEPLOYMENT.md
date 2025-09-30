# Currency Chest MIS - Deployment Guide

## Production Deployment

### 🚀 Prerequisites

#### System Requirements
- **Operating System**: Windows Server 2016+ or Linux (Ubuntu 18.04+)
- **Python**: Version 3.8 or higher
- **RAM**: Minimum 4GB, Recommended 8GB
- **Storage**: Minimum 10GB free space
- **Network**: Stable internet connection for updates

#### Software Dependencies
- Python 3.8+
- pip package manager
- Web server (IIS, Apache, or Nginx)
- Database server (PostgreSQL recommended for production)

### 📦 Installation Steps

#### 1. Environment Setup
```bash
# Create virtual environment
python -m venv currency_chest_env

# Activate virtual environment
# Windows:
currency_chest_env\Scripts\activate
# Linux/Mac:
source currency_chest_env/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### 2. Database Configuration

**For SQLite (Development/Small Scale):**
- No additional setup required
- Database file created automatically

**For PostgreSQL (Production Recommended):**
```bash
# Install PostgreSQL
# Update app.py database URI:
app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://username:password@localhost/currency_chest_db'

# Install PostgreSQL adapter
pip install psycopg2-binary
```

#### 3. Security Configuration

**Update Secret Key:**
```python
# In app.py, replace:
app.config['SECRET_KEY'] = 'your-secret-key-here'
# With a secure random key:
app.config['SECRET_KEY'] = 'your-secure-random-key-32-characters-long'
```

**Environment Variables:**
```bash
# Create .env file
SECRET_KEY=your-secure-secret-key
DATABASE_URL=your-database-connection-string
FLASK_ENV=production
```

### 🌐 Web Server Configuration

#### Option 1: Using Gunicorn (Linux)
```bash
# Install Gunicorn
pip install gunicorn

# Run application
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

#### Option 2: Using IIS (Windows)
1. Install IIS with CGI support
2. Install Python for IIS
3. Configure web.config for Flask application
4. Set up application pool

#### Option 3: Using Apache with mod_wsgi
```bash
# Install mod_wsgi
pip install mod_wsgi

# Configure Apache virtual host
# Add WSGI configuration
```

### 🔒 Security Hardening

#### 1. SSL/HTTPS Configuration
```bash
# Generate SSL certificate
# Configure web server for HTTPS
# Redirect HTTP to HTTPS
```

#### 2. Firewall Configuration
```bash
# Allow only necessary ports
# Block direct database access
# Enable fail2ban for brute force protection
```

#### 3. User Access Control
- Create dedicated service account
- Limit file permissions
- Configure database user with minimal privileges

### 📊 Monitoring and Logging

#### 1. Application Logging
```python
# Add to app.py
import logging
from logging.handlers import RotatingFileHandler

if not app.debug:
    file_handler = RotatingFileHandler('logs/currency_chest.log', maxBytes=10240, backupCount=10)
    file_handler.setFormatter(logging.Formatter(
        '%(asctime)s %(levelname)s: %(message)s [in %(pathname)s:%(lineno)d]'
    ))
    file_handler.setLevel(logging.INFO)
    app.logger.addHandler(file_handler)
    app.logger.setLevel(logging.INFO)
```

#### 2. System Monitoring
- Monitor CPU and memory usage
- Track database performance
- Set up alerts for system issues
- Monitor disk space usage

### 🔄 Backup Strategy

#### 1. Database Backup
```bash
# PostgreSQL backup
pg_dump currency_chest_db > backup_$(date +%Y%m%d).sql

# SQLite backup
cp currency_chest.db backup_currency_chest_$(date +%Y%m%d).db
```

#### 2. Application Backup
```bash
# Create full application backup
tar -czf currency_chest_backup_$(date +%Y%m%d).tar.gz /path/to/application/
```

#### 3. Automated Backup Script
```bash
#!/bin/bash
# backup.sh
DATE=$(date +%Y%m%d_%H%M%S)
BACKUP_DIR="/backups/currency_chest"

# Create backup directory
mkdir -p $BACKUP_DIR

# Database backup
pg_dump currency_chest_db > $BACKUP_DIR/db_backup_$DATE.sql

# Application backup
tar -czf $BACKUP_DIR/app_backup_$DATE.tar.gz /path/to/app/

# Keep only last 30 days of backups
find $BACKUP_DIR -name "*.sql" -mtime +30 -delete
find $BACKUP_DIR -name "*.tar.gz" -mtime +30 -delete
```

### 🔧 Performance Optimization

#### 1. Database Optimization
```sql
-- Create indexes for better performance
CREATE INDEX idx_cash_request_date ON cash_request(request_date);
CREATE INDEX idx_cash_request_status ON cash_request(status);
CREATE INDEX idx_branch_route ON branch(route_id);
CREATE INDEX idx_vehicle_movement_date ON vehicle_movement(movement_date);
```

#### 2. Application Optimization
- Enable gzip compression
- Configure static file caching
- Use CDN for static assets
- Implement database connection pooling

#### 3. Caching Strategy
```python
# Install Flask-Caching
pip install Flask-Caching

# Add to app.py
from flask_caching import Cache
cache = Cache(app, config={'CACHE_TYPE': 'simple'})

# Cache expensive queries
@cache.memoize(timeout=300)
def get_branch_statistics():
    # Expensive database query
    pass
```

### 📱 Mobile Optimization

#### 1. Progressive Web App (PWA)
- Add service worker for offline functionality
- Configure app manifest
- Enable push notifications

#### 2. Responsive Design
- Already implemented with Bootstrap 5
- Test on various screen sizes
- Optimize touch interactions

### 🚨 Disaster Recovery

#### 1. Recovery Plan
1. **Identify Issue**: Monitor alerts and logs
2. **Assess Impact**: Determine scope of problem
3. **Restore Service**: Use backup systems
4. **Restore Data**: From latest backup
5. **Verify System**: Test all functionality
6. **Document Incident**: For future prevention

#### 2. High Availability Setup
- Load balancer configuration
- Multiple application servers
- Database replication
- Failover procedures

### 📋 Maintenance Checklist

#### Daily Tasks
- [ ] Check system logs for errors
- [ ] Verify backup completion
- [ ] Monitor system performance
- [ ] Review security alerts

#### Weekly Tasks
- [ ] Update system packages
- [ ] Review database performance
- [ ] Check disk space usage
- [ ] Test backup restoration

#### Monthly Tasks
- [ ] Security audit
- [ ] Performance review
- [ ] Update documentation
- [ ] Review user access

### 🔍 Troubleshooting

#### Common Issues

**Application Won't Start:**
```bash
# Check Python version
python --version

# Check dependencies
pip list

# Check logs
tail -f logs/currency_chest.log
```

**Database Connection Issues:**
```bash
# Test database connection
python -c "from app import db; db.create_all(); print('Database OK')"

# Check database server status
systemctl status postgresql
```

**Performance Issues:**
```bash
# Check system resources
top
df -h
free -m

# Check database queries
# Enable query logging in PostgreSQL
```

### 📞 Support and Maintenance

#### Contact Information
- **System Administrator**: [Your IT Team]
- **Database Administrator**: [Your DBA Team]
- **Application Support**: [Your Support Team]

#### Documentation Updates
- Keep deployment guide updated
- Document configuration changes
- Maintain troubleshooting knowledge base

---

**This deployment guide ensures your Currency Chest MIS system runs reliably in production with proper security, monitoring, and backup procedures.**
